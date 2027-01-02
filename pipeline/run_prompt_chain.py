#!/usr/bin/env python3
"""
BALLAST — Resumable 20-Step Prompt Chain Runner (`pipeline/run_prompt_chain.py`).

Drives the closed-ended prompt chain in `prompt_chain/` one step at a time, so that
when one prompt is done the next one loads automatically:

  1. `status` — show all 20 steps and which are complete.
  2. `next`   — print the full copy-paste prompt for the next pending step
                (plus its read-first files, files to touch, verification command,
                and done gate).
  3. Do the coding work for that step in the repo.
  4. `done`   — runs the step's Mandatory Verification Command; ONLY if it exits 0:
                - marks the step complete in `prompt_chain/.chain_state.json`,
                - stages the step's `files_to_touch` paths and creates a LOCAL git
                  commit on the current branch (never pushes),
                - automatically prints the NEXT step's prompt so the chain
                  continues immediately.

Progress is fully resumable: `next` / `done` always resume from the first
incomplete step. If verification fails, the state is left unchanged so you can
fix the errors and re-run `done`.

Usage:
  python3 pipeline/run_prompt_chain.py status
  python3 pipeline/run_prompt_chain.py next
  python3 pipeline/run_prompt_chain.py next --step 7
  python3 pipeline/run_prompt_chain.py verify
  python3 pipeline/run_prompt_chain.py done
  python3 pipeline/run_prompt_chain.py done --no-verify --no-commit
  python3 pipeline/run_prompt_chain.py done --all
  python3 pipeline/run_prompt_chain.py reset --force
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

REPO = Path(__file__).resolve().parents[1]
PROMPT_FENCE_RE = re.compile(r"````markdown\s*\n(.*?)\n````", re.DOTALL)


def load_manifest(repo: Path) -> dict:
    path = repo / "prompt_chain" / "chain_manifest.json"
    if not path.exists():
        raise SystemExit(f"Manifest not found: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def load_state(path: Path) -> dict:
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {"version": 1, "completed": [], "history": {}}


def save_state(path: Path, state: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def completed_steps(state: dict) -> set:
    return {int(s) for s in state.get("completed", [])}


def total_steps(manifest: dict) -> int:
    return int(manifest.get("total_prompts", len(manifest["prompts"])))


def next_pending_step(manifest: dict, state: dict) -> Optional[int]:
    done = completed_steps(state)
    for entry in manifest["prompts"]:
        if int(entry["step"]) not in done:
            return int(entry["step"])
    return None


def get_step(manifest: dict, step: int) -> dict:
    for entry in manifest["prompts"]:
        if int(entry["step"]) == step:
            return entry
    raise SystemExit(f"Step {step} not found in chain manifest.")


def step_slug(entry: dict) -> str:
    stem = Path(entry["file"]).stem
    return re.sub(r"^\d+_", "", stem).replace("_", " ")


def extract_prompt(repo: Path, entry: dict) -> str:
    path = repo / entry["file"]
    text = path.read_text(encoding="utf-8")
    match = PROMPT_FENCE_RE.search(text)
    if not match:
        raise SystemExit(f"Could not find the ````markdown prompt fence in {path}")
    return match.group(1).strip()


def show_step(repo: Path, manifest: dict, state: dict, step: int) -> None:
    entry = get_step(manifest, step)
    done = completed_steps(state)
    status = "COMPLETE" if step in done else "PENDING"
    print("=" * 78)
    print(f"STEP {step:02d}/{total_steps(manifest)} — {status}")
    print(f"Phase:   {entry['phase']}")
    print(f"Title:   {entry['title']}")
    print(f"Focus:   {entry['chapter_focus']}")
    print(f"Accent:  {entry['accent']}")
    print("-" * 78)
    print("Read first:")
    for item in entry.get("read_first", []):
        print(f"  - {item}")
    print("Files to touch:")
    for item in entry.get("files_to_touch", []):
        print(f"  - {item}")
    print(f"Verification: {entry['verification_command']}")
    print(f"Done gate: {entry['done_gate']}")
    print("=" * 78)
    print("FULL PROMPT (execute this step, then run `done`):")
    print("-" * 78)
    print(extract_prompt(repo, entry))
    print("-" * 78)


def run_verification(repo: Path, entry: dict) -> int:
    cmd = entry["verification_command"]
    print(f"[verify] step {int(entry['step']):02d}: {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=repo)
    return result.returncode


def ensure_clean_index(repo: Path) -> None:
    result = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo)
    if result.returncode == 0:
        return
    if result.returncode == 1:
        raise SystemExit(
            "[commit] Refusing to run with already-staged changes. "
            "Commit or unstage them first so `done` cannot include unrelated files."
        )
    raise SystemExit("[commit] Could not inspect the git index.")


def stage_step_files(repo: Path, entry: dict, include_all: bool) -> list:
    if include_all:
        subprocess.run(["git", "add", "-A"], cwd=repo, check=True)
        return ["<all>"]
    staged = []
    for raw in entry.get("files_to_touch", []):
        pathspec = raw.partition(" (")[0].strip()
        if any(ch in pathspec for ch in "*?["):
            matches = list(repo.glob(pathspec))
        else:
            candidate = repo / pathspec
            matches = [candidate] if candidate.exists() else []
        for match in matches:
            rel = str(match.relative_to(repo))
            if rel not in staged:
                staged.append(rel)
    if staged:
        subprocess.run(["git", "add", "--", *staged], cwd=repo, check=True)
    return staged


def commit_step(repo: Path, manifest: dict, entry: dict, staged: list) -> Optional[str]:
    if not staged:
        print("[commit] No step files to stage; skipping commit.")
        return None
    cached = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=repo)
    if cached.returncode == 0:
        print("[commit] Staged step files have no changes; skipping commit.")
        return None
    step = int(entry["step"])
    msg = f"Prompt chain step {step:02d}/{total_steps(manifest)}: {step_slug(entry)}"
    subprocess.run(["git", "commit", "-m", msg], cwd=repo, check=True)
    sha = subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    print(f"[commit] Local commit {sha}: {msg}")
    leftovers = subprocess.run(
        ["git", "status", "--porcelain"],
        cwd=repo,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    if leftovers:
        print("[commit] Left uncommitted (not in this step's files_to_touch):")
        print(leftovers)
        print("         Commit these yourself, or use `done --all` to stage everything.")
    return sha


def resolve_step(manifest: dict, state: dict, step_arg: Optional[int]) -> Optional[int]:
    if step_arg is not None:
        get_step(manifest, step_arg)
        return step_arg
    return next_pending_step(manifest, state)


def cmd_status(manifest: dict, state: dict, state_path: Path) -> int:
    done = completed_steps(state)
    nxt = next_pending_step(manifest, state)
    print(f"BALLAST prompt chain — {len(done)}/{total_steps(manifest)} steps complete")
    print(f"State file: {state_path}")
    for entry in manifest["prompts"]:
        step = int(entry["step"])
        if step in done:
            mark = "[x]"
        elif step == nxt:
            mark = "[>]"
        else:
            mark = "[ ]"
        print(f"  {mark} {step:02d}  {step_slug(entry)}")
    if nxt is None:
        print("\nAll steps complete.")
    else:
        print(f"\nNext: step {nxt:02d}. Run `python3 pipeline/run_prompt_chain.py next` to load it.")
    return 0


def cmd_next(repo: Path, manifest: dict, state: dict, step_arg: Optional[int]) -> int:
    step = resolve_step(manifest, state, step_arg)
    if step is None:
        print("All steps complete — chain finished!")
        return 0
    show_step(repo, manifest, state, step)
    return 0


def cmd_verify(repo: Path, manifest: dict, state: dict, step_arg: Optional[int]) -> int:
    step = resolve_step(manifest, state, step_arg)
    if step is None:
        print("All steps complete; nothing to verify.")
        return 0
    entry = get_step(manifest, step)
    code = run_verification(repo, entry)
    if code == 0:
        print(f"[verify] Step {step:02d} verification PASSED.")
    else:
        print(f"[verify] Step {step:02d} verification FAILED (exit {code}).")
    return code


def cmd_done(
    repo: Path,
    manifest: dict,
    state: dict,
    state_path: Path,
    args: argparse.Namespace,
) -> int:
    step = resolve_step(manifest, state, args.step)
    if step is None:
        print("All steps are already complete. Nothing to do.")
        return 0
    if step in completed_steps(state):
        print(f"Step {step:02d} is already marked complete. Review it with `next --step {step}`.")
        return 1
    entry = get_step(manifest, step)

    if not args.no_commit and not args.all:
        ensure_clean_index(repo)

    if args.no_verify:
        print("[done] Skipping verification (--no-verify).")
    else:
        code = run_verification(repo, entry)
        if code != 0:
            print(
                f"[done] Verification FAILED (exit {code}) for step {step:02d}. "
                "Fix the errors and re-run `done`. State unchanged."
            )
            return code

    state["completed"] = sorted(completed_steps(state) | {step})
    record = {
        "completed_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "verification": "skipped" if args.no_verify else "passed",
    }
    if not args.no_commit:
        staged = stage_step_files(repo, entry, args.all)
        sha = commit_step(repo, manifest, entry, staged)
        if sha:
            record["commit"] = sha
    state.setdefault("history", {})[str(step)] = record
    save_state(state_path, state)
    print(f"[done] Step {step:02d} marked COMPLETE in {state_path}")

    if args.no_advance:
        return 0
    nxt = next_pending_step(manifest, state)
    if nxt is None:
        print("\nChain complete — all steps done!")
        return 0
    print(f"\n[done] Advancing automatically to step {nxt:02d}...\n")
    show_step(repo, manifest, state, nxt)
    return 0


def cmd_reset(state_path: Path, force: bool) -> int:
    if not force:
        print("Refusing to reset progress without --force.")
        return 1
    if state_path.exists():
        state_path.unlink()
        print(f"Deleted {state_path}")
    else:
        print("No state file to reset.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("--repo", default=str(REPO), help="Repo root (default: derived from script location)")
    parser.add_argument("--state-file", default=None, help="Override the progress state file path")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("status", help="Show all steps and progress")

    p_next = sub.add_parser("next", help="Print the full prompt for the next pending step")
    p_next.add_argument("--step", type=int, default=None)

    p_verify = sub.add_parser("verify", help="Run the current step's verification command")
    p_verify.add_argument("--step", type=int, default=None)

    p_done = sub.add_parser("done", help="Verify, mark complete, commit locally, auto-advance")
    p_done.add_argument("--step", type=int, default=None)
    p_done.add_argument("--no-verify", action="store_true", help="Skip the verification command")
    p_done.add_argument("--no-commit", action="store_true", help="Do not create a git commit")
    p_done.add_argument("--no-advance", action="store_true", help="Do not print the next step's prompt")
    p_done.add_argument("--all", action="store_true", help="Stage every change, not just the step's files_to_touch")

    p_reset = sub.add_parser("reset", help="Delete progress state (requires --force)")
    p_reset.add_argument("--force", action="store_true")

    args = parser.parse_args()
    repo = Path(args.repo).resolve()
    state_path = (
        Path(args.state_file).resolve()
        if args.state_file
        else repo / "prompt_chain" / ".chain_state.json"
    )
    manifest = load_manifest(repo)
    state = load_state(state_path)

    if args.command == "status":
        code = cmd_status(manifest, state, state_path)
    elif args.command == "next":
        code = cmd_next(repo, manifest, state, args.step)
    elif args.command == "verify":
        code = cmd_verify(repo, manifest, state, args.step)
    elif args.command == "done":
        code = cmd_done(repo, manifest, state, state_path, args)
    elif args.command == "reset":
        code = cmd_reset(state_path, args.force)
    else:
        parser.error(f"Unknown command: {args.command}")
    sys.exit(code)


if __name__ == "__main__":
    main()
