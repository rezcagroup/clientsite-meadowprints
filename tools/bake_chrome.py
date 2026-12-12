"""Bake the shared header and footer into every page's HTML.

The header/footer are still defined once in js/main.js (buildHeader / buildFooter).
This script runs those two functions in Node and writes their output into
<div id="site-header"> and <div id="site-footer"> on every page, so:
  - the page doesn't jump when JS draws the header (fixes Cumulative Layout Shift)
  - Google sees every nav and footer link in the raw HTML

main.js skips re-drawing when the header/footer are already baked in.
Re-run after editing NAV_LINKS, buildHeader or buildFooter:  python3 tools/bake_chrome.py
"""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAIN = (ROOT / "js" / "main.js").read_text()

# Everything from the top of main.js through the end of buildFooter() is pure string-building.
end = re.search(r"^function buildFooter\(\) \{.*?^\}", MAIN, re.S | re.M).end()
js = MAIN[:end] + "\nprocess.stdout.write(JSON.stringify({h: buildHeader(), f: buildFooter()}));"
out = json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)

HEAD_RE = re.compile(r'<div id="site-header">.*?<!-- /site-header --></div>|<div id="site-header"></div>', re.S)
FOOT_RE = re.compile(r'<div id="site-footer">.*?<!-- /site-footer --></div>|<div id="site-footer"></div>', re.S)
head = '<div id="site-header">' + out["h"].strip() + '<!-- /site-header --></div>'
foot = '<div id="site-footer">' + out["f"].strip() + '<!-- /site-footer --></div>'

n = 0
for p in ROOT.rglob("*.html"):
    if ".git" in p.parts:
        continue
    s = p.read_text()
    t = HEAD_RE.sub(lambda _: head, s, count=1)
    t = FOOT_RE.sub(lambda _: foot, t, count=1)
    if t != s:
        p.write_text(t)
        n += 1
print(f"baked header/footer into {n} pages")
