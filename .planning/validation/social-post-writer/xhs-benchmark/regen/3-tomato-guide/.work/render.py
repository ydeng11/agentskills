#!/usr/bin/env python3
"""Build, check geometry (normal and +25% text), extract rendered text, export PNGs and a preview."""
import json, re, subprocess, sys
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"
CHROME = str(Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell")
BASE = ["--hide-scrollbars", "--force-device-scale-factor=1", "--virtual-time-budget=3000", "--no-sandbox"]

def chrome(*args):
    return subprocess.run([CHROME, *BASE, *args], capture_output=True, text=True, timeout=120)

def report(query):
    dom = chrome("--window-size=1080,1440", "--dump-dom", f"{(ROOT/'cards.html').as_uri()}?{query}").stdout
    m = re.search(r'<script type="application/json" id="report">(.*?)</script>', dom, re.S)
    return json.loads(m.group(1))

subprocess.run([sys.executable, str(WORK / "build.py")], check=True)
ok = True
for name, query in (("normal", "report=1"), ("stress+25%", "report=1&stress=1")):
    r = report(query)
    for c in r["cards"]:
        print(f"[{name}] card {c['card']} fs={c['fs']} empty={c['emptyPct']}% {'; '.join(c['problems']) or 'ok'}")
        ok &= not c["problems"]
    if name == "normal":
        (WORK / "rendered-segments.json").write_text(json.dumps(r["rendered"], ensure_ascii=False, indent=1), encoding="utf-8")
        cards = [c["card"] for c in r["cards"]]

out = ROOT / "cards"
for old in out.glob("*.png"): old.unlink()
for n in cards:
    chrome("--window-size=1080,1440", f"--screenshot={out / (n + '.png')}", f"{(ROOT/'cards.html').as_uri()}?card={n}")
pngs = sorted(out.glob("*.png"))
for p in pngs:
    size = Image.open(p).size
    print(p.name, size)
    ok &= size == (1080, 1440)
ok &= [p.stem for p in pngs] == cards

# contact sheet: 5 per row, each 324x432 (phone-ish size)
w, h, cols, gap = 324, 432, 5, 16
rows = -(-len(pngs) // cols)
sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), (233, 228, 220))
for i, p in enumerate(pngs):
    sheet.paste(Image.open(p).convert("RGB").resize((w, h), Image.LANCZOS), (gap + (i % cols) * (w + gap), gap + (i // cols) * (h + gap)))
sheet.save(ROOT / "preview.png")
print("preview", sheet.size, "ALL OK" if ok else "PROBLEMS")
