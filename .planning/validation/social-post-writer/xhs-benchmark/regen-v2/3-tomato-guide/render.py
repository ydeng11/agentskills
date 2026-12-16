"""Check layout, export PNGs, build preview. Usage: python3 render.py [--stress]"""
import html, json, pathlib, re, struct, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-mac-arm64/chrome-headless-shell"
STRESS = "--stress" in sys.argv
HTML = ROOT / ("work/stress" if STRESS else "html")
BASE = [str(CHROME), "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1"]


def chrome(*args):
    return subprocess.run(BASE + list(args), capture_output=True, text=True, timeout=120).stdout


def png_size(p):
    with open(p, "rb") as f:
        head = f.read(24)
    return struct.unpack(">II", head[16:24])


dom = chrome("--virtual-time-budget=8000", "--window-size=1080,1440", "--dump-dom", (HTML / "all.html").as_uri())
m = re.search(r'<pre id="report">(.*?)</pre>', dom, re.S)
if not m:
    sys.exit("no layout report")
report = json.loads(html.unescape(m.group(1)))
(ROOT / ("work/layout-stress.json" if STRESS else "work/layout.json")).write_text(json.dumps(report, ensure_ascii=False, indent=1))
bad = False
for c in report["cards"]:
    flag = c["problems"] or c["empty"] > 0.15
    bad |= bool(flag)
    print(f"card {c['card']:02d} {c['w']:.0f}x{c['h']:.0f} fs={c['fs']} empty={c['empty']:.1%} listSlack={c['listSlack']} problems={c['problems'][:6]}")
print("stray text:", report["stray"])
bad |= bool(report["stray"])
if STRESS:
    sys.exit(1 if bad else 0)

(ROOT / "work/rendered-segments.json").write_text(json.dumps(report["rendered"], ensure_ascii=False, indent=0), encoding="utf-8")

pages = sorted(p for p in HTML.glob("[0-9][0-9].html"))
cards = ROOT / "cards"
for old in cards.glob("*.png"):
    old.unlink()
for p in pages:
    out = cards / (p.stem + ".png")
    chrome("--window-size=1080,1440", f"--screenshot={out}", p.as_uri())
    print(out.name, png_size(out))

# contact sheet at phone scale: 3 per row, 360x480 each
imgs = "".join(f'<img src="{(cards / (p.stem + ".png")).as_uri()}">' for p in pages)
rows = (len(pages) + 2) // 3
h = rows * 480 + (rows + 1) * 20
sheet = (f'<!doctype html><html><head><style>html,body{{margin:0;background:#222}}'
         f'body{{display:grid;grid-template-columns:repeat(3,360px);gap:20px;padding:20px}}img{{width:360px;height:480px;display:block}}</style></head><body>{imgs}</body></html>')
(ROOT / "work/preview.html").write_text(sheet, encoding="utf-8")
chrome(f"--window-size={3*360+4*20},{h}", f"--screenshot={ROOT/'preview.png'}", "--allow-file-access-from-files", (ROOT / "work/preview.html").as_uri())
print("preview.png", png_size(ROOT / "preview.png"))
sys.exit(1 if bad else 0)
