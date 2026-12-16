"""Generate cards, caption and check inputs from copy.md.

Usage: python3 build.py [--stress]   (--stress lengthens every step by ~25% for a layout test)
"""
import hashlib, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent
STRESS = "--stress" in sys.argv
OUT = ROOT / ("work/stress" if STRESS else "html")
OUT.mkdir(parents=True, exist_ok=True)

src = (ROOT / "copy.md").read_text(encoding="utf-8")

# ---------- parse ----------
blocks = re.split(r"^# ", src, flags=re.M)[1:]
title = cover = None
cards, body, topics = [], "", ""
for b in blocks:
    head, _, rest = b.partition("\n")
    rest = rest.strip("\n")
    if head == "标题":
        title = rest.strip()
    elif head == "封面":
        cover = {"photo": None, "big": [], "facts": []}
        for line in rest.splitlines():
            k, _, v = line.partition("：")
            if k == "照片": cover["photo"] = v
            elif k == "大字": cover["big"].append(v)
            elif k == "要点": cover["facts"].append(v.split("｜", 1))
    elif head == "卡片":
        secs = []
        for s in re.split(r"^## ", rest, flags=re.M)[1:]:
            h, _, srest = s.partition("\n")
            sec = {"heading": h.strip(), "photo": None, "diagram": None, "labels": [], "steps": []}
            for line in srest.splitlines():
                if line.startswith("照片："): sec["photo"] = line[3:]
                elif line.startswith("图："):
                    name, _, labels = line[2:].partition("｜")
                    sec["diagram"], sec["labels"] = name, labels.split("；")
                elif line.startswith("- "): sec["steps"].append(line[2:])
            secs.append(sec)
        cards.append(secs)
    elif head == "正文":
        body = rest.strip()
    elif head == "话题":
        topics = rest.strip()

if STRESS:
    for secs in cards:
        for sec in secs:
            sec["steps"] = [s + s[: max(1, len(s) // 4)] for s in sec["steps"]]

E = html.escape
segments = []  # (card_index, text) in DOM order


NUM = re.compile(r"\d[\d.]*(?:\s?[–-]\s?\d[\d.]*)?\s?(?:cm|°C|个月|小时|层果穗|天)?")


def keep_together(text):
    """Escape text, wrapping number+unit groups and the last 3 characters in nowrap spans (textContent unchanged)."""
    spans = [m.span() for m in NUM.finditer(text)] + [(max(0, len(text) - 3), len(text))]
    merged = []
    for a, b in sorted(spans):
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    out, pos = [], 0
    for a, b in merged:
        out.append(E(text[pos:a]) + f'<span class="nw">{E(text[a:b])}</span>')
        pos = b
    return "".join(out) + E(text[pos:])


def seg(card_i, text, tag="span", cls="", svg=None):
    segments.append((card_i, text))
    if svg:
        x, y, extra = svg
        return f'<text x="{x}" y="{y}" {extra} data-seg>{E(text)}</text>'
    c = f' class="{cls}"' if cls else ""
    inner = keep_together(text) if tag == "li" or cls == "v" else E(text)
    return f"<{tag}{c} data-seg>{inner}</{tag}>"


# ---------- diagrams (simple inline SVG, 320 wide) ----------
RED, GREEN, SOIL, POT, INK = "#C8371F", "#3C7A3A", "#8A5A3B", "#D9824B", "#2B2B2B"
LBL = f'font-size="30" font-weight="700" fill="{INK}" text-anchor="middle"'
WHITE = LBL.replace(INK, "#fff")
START = 'text-anchor="start"'
_ids = iter(range(1000))


def pot(y_top, y_bot, w_top=240, w_bot=180):
    cx = 160
    return f'<polygon points="{cx-w_top/2},{y_top} {cx+w_top/2},{y_top} {cx+w_bot/2},{y_bot} {cx-w_bot/2},{y_bot}" fill="{POT}"/>'


def arrow(mid, x1, y1, x2, y2, both=False):
    start = f' marker-start="url(#{mid})"' if both else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="4"{start} marker-end="url(#{mid})"/>'


def diagram(name, labels, ci):
    L, mid = labels, f"m{next(_ids)}"
    if name == "花盆":
        vh = 420
        body_ = (seg(ci, L[0], svg=(160, 34, LBL)) + arrow(mid, 44, 60, 276, 60, both=True)
                 + pot(80, 350)
                 + f'<polygon points="48,94 272,94 254,334 66,334" fill="{SOIL}"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#F1D9A6"/>' for x, y in [(110,280),(150,296),(190,282),(130,312),(176,314),(214,302)])
                 + seg(ci, L[2], svg=(160, 240, WHITE))
                 + f'<rect x="138" y="340" width="44" height="12" fill="#fff"/>'
                 + seg(ci, L[1], svg=(160, 404, LBL)))
    elif name == "定植":
        vh = 440
        body_ = (f'<line x1="160" y1="250" x2="160" y2="30" stroke="{GREEN}" stroke-width="10"/>'
                 + f'<ellipse cx="128" cy="112" rx="30" ry="11" fill="{GREEN}"/><ellipse cx="192" cy="112" rx="30" ry="11" fill="{GREEN}"/>'
                 + f'<ellipse cx="138" cy="44" rx="24" ry="9" fill="{GREEN}"/><ellipse cx="184" cy="60" rx="24" ry="9" fill="{GREEN}"/>'
                 + seg(ci, L[0], svg=(232, 122, LBL.replace('text-anchor="middle"', START)))
                 + pot(160, 400)
                 + f'<polygon points="46,172 274,172 254,350 66,350" fill="{SOIL}"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="#B9B2A6"/>' for x in range(92, 236, 21) for y in (366, 384))
                 + f'<ellipse cx="160" cy="262" rx="56" ry="60" fill="#5E3A24"/>'
                 + seg(ci, L[2], svg=(160, 272, WHITE))
                 + f'<line x1="8" y1="172" x2="312" y2="172" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/>'
                 + seg(ci, L[1], svg=(8, 160, LBL.replace('text-anchor="middle"', START).replace(INK, RED)))
                 + seg(ci, L[3], svg=(160, 432, LBL)))
    elif name == "浇水":
        vh = 420
        body_ = (f'<line x1="160" y1="160" x2="160" y2="40" stroke="{GREEN}" stroke-width="8"/>'
                 + f'<rect x="14" y="40" width="60" height="50" rx="6" fill="#4A90C2"/>'
                 + f'<line x1="70" y1="56" x2="40" y2="140" stroke="#4A90C2" stroke-width="8" stroke-linecap="round"/>'
                 + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#4A90C2"/>' for x, y in [(40,152),(48,162),(38,168)])
                 + pot(150, 370)
                 + f'<polygon points="46,160 274,160 254,354 66,354" fill="{SOIL}"/>'
                 + f'<polygon points="46,160 274,160 269,210 51,210" fill="#D9B98F"/>'
                 + seg(ci, L[0], svg=(160, 196, LBL))
                 + seg(ci, L[1], svg=(160, 410, LBL)))
    elif name == "施肥":
        vh = 300
        ys = [40, 150, 260]
        body_ = (f'<line x1="50" y1="40" x2="50" y2="260" stroke="{GREEN}" stroke-width="8"/>'
                 + "".join(f'<circle cx="50" cy="{y}" r="24" fill="{c}"/>' for y, c in zip(ys, [GREEN, "#E7A33A", RED]))
                 + "".join(seg(ci, t, svg=(94, y + 11, LBL.replace('text-anchor="middle"', START))) for t, y in zip(L, ys)))
    elif name == "打顶":
        vh = 470
        body_ = (seg(ci, L[0], svg=(160, 32, LBL))
                 + f'<line x1="160" y1="410" x2="160" y2="80" stroke="{GREEN}" stroke-width="10"/>'
                 + "".join(f'<line x1="160" y1="{y}" x2="{160+d*60}" y2="{y-20}" stroke="{GREEN}" stroke-width="6"/>'
                           f'<circle cx="{160+d*70}" cy="{y-8}" r="12" fill="{RED}"/><circle cx="{160+d*56}" cy="{y+10}" r="12" fill="{RED}"/>'
                           for y, d in [(390,-1),(340,1),(290,-1),(240,1),(190,-1),(140,1)])
                 + f'<line x1="140" y1="56" x2="180" y2="96" stroke="{RED}" stroke-width="7"/><line x1="180" y1="56" x2="140" y2="96" stroke="{RED}" stroke-width="7"/>'
                 + seg(ci, L[1], svg=(160, 456, LBL)))
    elif name == "采收":
        vh = 420
        levels = [(340, RED), (230, "#E7A33A"), (120, "#7DB35A")]
        body_ = (f'<line x1="200" y1="400" x2="200" y2="40" stroke="{GREEN}" stroke-width="10"/>'
                 + "".join(f'<line x1="200" y1="{y}" x2="260" y2="{y-24}" stroke="{GREEN}" stroke-width="6"/>'
                           + "".join(f'<circle cx="{x}" cy="{yy}" r="16" fill="{c}"/>' for x, yy in [(250, y - 6), (276, y + 12), (238, y + 26)])
                           for y, c in levels)
                 + arrow(mid, 70, 330, 70, 120)
                 + seg(ci, L[0], svg=(70, 384, LBL))
                 + seg(ci, L[1], svg=(70, 84, LBL)))
    else:
        raise SystemExit(f"unknown diagram {name}")
    return (f'<svg viewBox="0 0 320 {vh}" preserveAspectRatio="xMidYMid meet">'
            f'<defs><marker id="{mid}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">'
            f'<path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>{body_}</svg>')


def placeholder(label):
    return f'<div class="ph"><span class="placeholder">照片：{E(label)}</span></div>'


CSS = """
*{box-sizing:border-box}
.nw{white-space:nowrap}
html,body{margin:0;padding:0;background:#fff}
body{font-family:"PingFang SC","Hiragino Sans GB","Noto Sans CJK SC",sans-serif;color:#2B2B2B}
.card{width:1080px;height:1440px;padding:72px 56px;background:#FFF4E6;display:flex;flex-direction:column;gap:26px;overflow:hidden;position:relative}
.sec{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;background:#fff;border-radius:28px;padding:28px 32px;border-top:10px solid #C8371F}
.sec h2{margin:0 0 18px;font-size:50px;line-height:1.25;color:#C8371F;font-weight:800}
.row{flex:1;min-height:0;display:flex;flex-direction:row-reverse;gap:28px}
.fig{width:300px;min-height:300px;flex:none;border-radius:20px;background:#F3F7EE;display:flex;align-items:center;justify-content:center;overflow:hidden}
.fig svg{width:100%;height:100%;display:block}
.few .fig{width:430px}
.ph{width:100%;height:100%;background:#D4D4D4;display:flex;align-items:center;justify-content:center;padding:20px;text-align:center}
.placeholder{font-size:34px;color:#555;line-height:1.4}
ol{flex:1;margin:0;padding:0;list-style:none;counter-reset:s;display:flex;flex-direction:column;justify-content:center;gap:16px}
li{font-size:var(--fs,42px);line-height:1.4;padding-left:60px;position:relative}
li::before{counter-increment:s;content:counter(s);position:absolute;left:0;top:8px;width:44px;height:44px;border-radius:50%;background:#3C7A3A;color:#fff;font-size:28px;font-weight:700;text-align:center;line-height:44px}
/* cover */
.cover{gap:30px}
.big{margin:0;font-size:120px;line-height:1.12;font-weight:900;color:#C8371F;letter-spacing:2px}
.big span{display:block}
.big span+span{color:#2B2B2B;font-size:96px}
.facts{display:flex;flex-direction:column;gap:14px;background:#fff;border-radius:24px;padding:26px 32px}
.fact{font-size:44px;line-height:1.3;display:flex;gap:22px}
.fact .k{color:#fff;background:#3C7A3A;border-radius:10px;padding:0 14px;font-weight:700;flex:none}
.cover .photo{flex:1;min-height:0;border-radius:28px;overflow:hidden}
"""

pages = []
# cover = card 0
c = ['<div class="card cover">', '<h1 class="big">' + "".join(seg(0, t) for t in cover["big"]) + "</h1>",
     '<div class="facts">']
for k, v in cover["facts"]:
    c.append('<div class="fact">' + seg(0, k, cls="k") + seg(0, v, cls="v") + "</div>")
c += ["</div>", f'<div class="photo">{placeholder(cover["photo"])}</div>', "</div>"]
pages.append("".join(c))

for i, secs in enumerate(cards, start=1):
    parts = ['<div class="card">']
    for sec in secs:
        few = " few" if len(sec["steps"]) <= 3 else ""
        parts.append(f'<section class="sec{few}">' + seg(i, sec["heading"], tag="h2"))
        fig = placeholder(sec["photo"]) if sec["photo"] else diagram(sec["diagram"], sec["labels"], i)
        parts.append(f'<div class="row"><div class="fig">{fig}</div><ol>'
                     + "".join(seg(i, s, tag="li") for s in sec["steps"]) + "</ol></div></section>")
    parts.append("</div>")
    pages.append("".join(parts))

CHECK_JS = (ROOT / "check_layout.js").read_text(encoding="utf-8")
FIT_JS = (ROOT / "fit.js").read_text(encoding="utf-8")


def doc(inner, check=False):
    js = f"<script>{FIT_JS}</script>" + (f"<script>{CHECK_JS}</script>" if check else "")
    return f'<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}{js}</body></html>'


for n, p in enumerate(pages, start=1):
    (OUT / f"{n:02d}.html").write_text(doc(p), encoding="utf-8")
(OUT / "all.html").write_text(doc("".join(pages), check=True), encoding="utf-8")

if not STRESS:
    (ROOT / "title.txt").write_text(title + "\n", encoding="utf-8")
    (ROOT / "body.txt").write_text(body + "\n\n" + topics + "\n", encoding="utf-8")
    work = ROOT / "work"
    (work / "source-segments.json").write_text(json.dumps([t for _, t in segments], ensure_ascii=False, indent=0), encoding="utf-8")
    (work / "card-text.txt").write_text("\n".join(t for _, t in segments) + "\n", encoding="utf-8")
    (work / "copy.sha256").write_text(hashlib.sha256(src.encode()).hexdigest() + "\n")
print(f"built {len(pages)} pages into {OUT}, {len(segments)} segments")
