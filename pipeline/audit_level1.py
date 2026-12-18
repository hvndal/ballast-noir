"""Automated multi-zone visual & runtime self-auditor for BALLAST Level 1.

Captures 4 real game states via headless Chrome:
  1. Prologue Desktop (1280x800)
  2. Prologue Mobile Landscape (844x390)
  3. Room 4A Gameplay (1280x800)
  4. Zone 3 Vestibule Headlight Stealth Sweep (1280x800)
Validates JS syntax, asset existence, and zero external CDN links.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INDEX_HTML = REPO / "index.html"
AUDIT_DIR = REPO / "pipeline" / "audit_snapshots"
AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def snap(url: str, out_path: Path, size: str) -> None:
    subprocess.run(
        [
            "google-chrome",
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            f"--window-size={size}",
            "--virtual-time-budget=1500",
            f"--screenshot={out_path}",
            url,
        ],
        stderr=subprocess.DEVNULL,
        check=True,
    )


def run_audit() -> dict:
    assert INDEX_HTML.exists(), f"Missing {INDEX_HTML}"
    base_uri = INDEX_HTML.as_uri()

    shots = {
        "prologue_desktop": (base_uri, AUDIT_DIR / "level1_desktop.png", "1280,800"),
        "prologue_mobile": (base_uri, AUDIT_DIR / "level1_mobile.png", "844,390"),
        "room_4a": (f"{base_uri}?skip=1&x=420", AUDIT_DIR / "zone1_room4a.png", "1280,800"),
        "landing_phone": (f"{base_uri}?skip=1&x=1070&ring=1", AUDIT_DIR / "zone2_landing.png", "1280,800"),
        "vestibule_stealth": (f"{base_uri}?skip=1&x=2110&sweep=1", AUDIT_DIR / "zone3_stealth.png", "1280,800"),
        "mobile_drawer": (f"{base_uri}?skip=1&x=675&open=drawer", AUDIT_DIR / "mobile_drawer.png", "844,390"),
        "dialogue_silence": (f"{base_uri}?skip=1&x=2540&open=nadia&deduced=1", AUDIT_DIR / "dialogue_silence.png", "1280,800"),
        "curb_living": (f"{base_uri}?skip=1&x=2690&foghorn=1&linkable=1", AUDIT_DIR / "curb_living.png", "1280,800"),
        "mobile_portrait": (f"{base_uri}?skip=1&x=250", AUDIT_DIR / "mobile_portrait.png", "390,844"),
        "mobile_dialogue": (f"{base_uri}?skip=1&x=790&open=kowal", AUDIT_DIR / "mobile_dialogue.png", "844,390"),
        "mid_stride_walk": (f"{base_uri}?skip=1&x=520&walk=1", AUDIT_DIR / "mid_stride_walk.png", "1280,800"),
        "ledger_confirmed": (f"{base_uri}?skip=1&x=675&open=ledger&deduced=1", AUDIT_DIR / "ledger_confirmed.png", "1280,800"),
    }
    for _, (u, p, sz) in shots.items():
        snap(u, p, sz)

    html = INDEX_HTML.read_text(encoding="utf-8")
    scripts = re.findall(r"<script>([\s\S]*?)</script>", html)
    js_ok, js_err = True, None
    if scripts:
        tmp_js = AUDIT_DIR / "_check.js"
        tmp_js.write_text(scripts[-1], encoding="utf-8")
        res = subprocess.run(["node", "--check", str(tmp_js)], capture_output=True, text=True)
        js_ok = res.returncode == 0
        js_err = res.stderr.strip() or None
        tmp_js.unlink(missing_ok=True)

    asset_refs = sorted(set(re.findall(r"\./assets/[A-Za-z0-9_.\-]+\.(?:png|jpg|jpeg|webp|svg|json|mp3|wav)", html)))
    missing_assets = [ref for ref in asset_refs if not (REPO / ref[2:]).exists()]
    ext_cdns = re.findall(r'https?://[^\s"\'<>]+', html)

    report = {
        "index_bytes": INDEX_HTML.stat().st_size,
        "js_syntax_ok": js_ok,
        "js_error": js_err,
        "referenced_assets": asset_refs,
        "missing_assets": missing_assets,
        "external_urls_in_html": ext_cdns,
        "snapshots": {k: str(p.relative_to(REPO)) for k, (_, p, _) in shots.items()},
        "pass": js_ok and len(missing_assets) == 0 and len(ext_cdns) == 0,
    }
    (AUDIT_DIR / "latest_audit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    rep = run_audit()
    sys.exit(0 if rep["pass"] else 1)
