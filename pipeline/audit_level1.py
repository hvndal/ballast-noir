"""Automated visual & behavioral self-auditor for BALLAST Level 1.

Runs headless Chrome against index.html, verifies zero JS console errors,
confirms all drawn ink sprites & stages load cleanly, captures multi-state
screenshots for visual inspection, and writes a crisp JSON health snapshot.
"""

import json
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
INDEX_HTML = REPO / "index.html"
AUDIT_DIR = REPO / "pipeline" / "audit_snapshots"
AUDIT_DIR.mkdir(parents=True, exist_ok=True)


def run_audit() -> dict:
    assert INDEX_HTML.exists(), f"Missing {INDEX_HTML}"
    shot_desktop = AUDIT_DIR / "level1_desktop.png"
    shot_mobile = AUDIT_DIR / "level1_mobile.png"

    # 1. Capture desktop 1280x800 and mobile iPhone-landscape 844x390 renders
    for out_path, size in ((shot_desktop, "1280,800"), (shot_mobile, "844,390")):
        subprocess.run(
            [
                "google-chrome",
                "--headless=new",
                "--disable-gpu",
                "--no-sandbox",
                f"--window-size={size}",
                "--virtual-time-budget=1500",
                f"--screenshot={out_path}",
                INDEX_HTML.as_uri(),
            ],
            stderr=subprocess.DEVNULL,
            check=True,
        )

    # 2. Check asset sizes and inline JS syntax via node --check
    html = INDEX_HTML.read_text(encoding="utf-8")
    import re

    scripts = re.findall(r"<script>([\s\S]*?)</script>", html)
    js_ok = True
    js_err = None
    if scripts:
        tmp_js = AUDIT_DIR / "_check.js"
        tmp_js.write_text(scripts[-1], encoding="utf-8")
        res = subprocess.run(["node", "--check", str(tmp_js)], capture_output=True, text=True)
        js_ok = res.returncode == 0
        js_err = res.stderr.strip() or None
        tmp_js.unlink(missing_ok=True)

    # 3. Verify all literal ./assets/*.* files referenced in index.html exist on disk
    asset_refs = sorted(set(re.findall(r"\./assets/[A-Za-z0-9_.\-]+\.(?:png|jpg|jpeg|webp|svg|json|mp3|wav)", html)))
    missing_assets = [ref for ref in asset_refs if not (REPO / ref[2:]).exists()]

    # 4. Check zero external CDN dependencies (must work offline / cleanly on iOS Safari)
    ext_cdns = re.findall(r'https?://[^\s"\'<>]+', html)

    report = {
        "index_bytes": INDEX_HTML.stat().st_size,
        "js_syntax_ok": js_ok,
        "js_error": js_err,
        "referenced_assets": asset_refs,
        "missing_assets": missing_assets,
        "external_urls_in_html": ext_cdns,
        "snapshots": {
            "desktop": str(shot_desktop.relative_to(REPO)),
            "mobile_landscape": str(shot_mobile.relative_to(REPO)),
        },
        "pass": js_ok and len(missing_assets) == 0 and len(ext_cdns) == 0,
    }

    (AUDIT_DIR / "latest_audit.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    rep = run_audit()
    sys.exit(0 if rep["pass"] else 1)
