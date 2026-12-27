#!/usr/bin/env python3
"""Check that audit_page.py finds known defects and stays quiet on a sound page."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXPECTED = {
    "error": {"lang", "zoom", "contrast", "invisible", "alt", "broken-image", "label", "dead-link", "dead-anchor",
              "placeholder", "overflow", "focus", "reduced-motion"},
    "warning": {"landmark", "description", "target", "vague-action", "form-destination", "autocomplete", "image-size", "heading-skip"},
    "signal": {"purple-gradient", "gradient-text", "eyebrows", "three-columns", "default-face", "stock-phrase"},
    "claim": {"source"},
}


def run(name):
    r = subprocess.run([sys.executable, str(ROOT / "scripts/audit_page.py"), str(ROOT / "evals/fixtures" / name), "--json"],
                       capture_output=True, text=True)
    if r.returncode == 2:
        sys.exit("Audit could not run: " + r.stderr)
    return r.returncode, json.loads(r.stdout)["findings"]


failed = False
code, found = run("defects.html")
for level, ids in EXPECTED.items():
    missing = ids - {f["id"] for f in found if f["level"] == level}
    if missing:
        failed = True
        print(f"defects.html: missed {level}: {', '.join(sorted(missing))}")
if code != 1:
    failed = True
    print("defects.html: expected exit code 1")
code, found = run("sound.html")
if found or code:
    failed = True
    print("sound.html: unexpected findings:")
    for f in found:
        print("  ", f)
print("FAILED" if failed else "Audit test passed")
sys.exit(failed)
