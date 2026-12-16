#!/usr/bin/env python3
"""copy.md -> title.txt, body.txt, cards.html, .work/source-segments.json. Rerun after any copy edit."""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def parse(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    doc = {"title": "", "cards": [], "body": [], "topics": ""}
    section, card = None, None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith("## 卡片"):
            card = {"items": []}
            doc["cards"].append(card)
            section = "card"
        elif line.startswith("# "):
            section = line[2:].strip()
            card = None
        elif section == "标题":
            doc["title"] = line
        elif section == "正文":
            doc["body"].append(line)
        elif section == "话题":
            doc["topics"] = line
        elif section == "card":
            for prefix, kind in (("封面小字：", "cover-sub"), ("封面：", "cover"), ("小标签：", "kicker"),
                                 ("照片：", "photo"), ("### ", "heading")):
                if line.startswith(prefix):
                    card["items"].append((kind, line[len(prefix):].strip()))
                    break
            else:
                kind = "step" if re.match(r"^\d+\. ", line) else "para"
                card["items"].append((kind, line))
    return doc


NUMBER = re.compile(r"(?:pH )?\d[\d.]*(?:[–-]\d[\d.]*)?(?: ?(?:°C|cm|个月|小时|层|天|月))?")


def keep_together(escaped):
    """Wrap numbers with their units (20–30°C, 2–3 天) so a line never breaks inside them."""
    return NUMBER.sub(lambda m: f'<span class="nw">{m.group()}</span>', escaped)


def render_item(kind, text, seg_id):
    t = keep_together(html.escape(text))
    if kind == "step":
        num, rest = text.split(" ", 1)
        return (f'<p class="seg step" data-seg="{seg_id}"><span class="num">{html.escape(num)}</span> '
                f'{keep_together(html.escape(rest))}</p>')
    tag = {"cover": "div", "cover-sub": "div", "kicker": "div", "heading": "h2", "para": "p"}[kind]
    return f'<{tag} class="seg {kind}" data-seg="{seg_id}">{t}</{tag}>'


def build():
    doc = parse((ROOT / "copy.md").read_text(encoding="utf-8"))
    (ROOT / "title.txt").write_text(doc["title"] + "\n", encoding="utf-8")
    (ROOT / "body.txt").write_text("\n".join(doc["body"]) + "\n\n" + doc["topics"] + "\n", encoding="utf-8")

    segments, cards_html = [], []
    for n, card in enumerate(doc["cards"], start=1):
        is_cover = any(k == "cover" for k, _ in card["items"])
        photos = [t for k, t in card["items"] if k == "photo"]
        parts = []
        for kind, text in card["items"]:
            if kind == "photo":
                continue
            segments.append(text)
            parts.append(render_item(kind, text, len(segments)))
        ph = "".join(f'<div class="ph"><span class="ph-label">照片：{html.escape(p)}</span></div>' for p in photos)
        photo_block = f'<div class="photos n{len(photos)}">{ph}</div>' if photos else ""
        if is_cover:
            inner = f'{photo_block}<div class="cover-text">{"".join(parts)}</div>'
        else:
            inner = f'<div class="col">{"".join(parts)}{photo_block}</div>'
        kind = "cover" if is_cover else ("photo-card" if photos else "text-card")
        cards_html.append(f'<section class="card {kind}" id="c{n:02d}" data-card="{n:02d}">{inner}</section>')

    template = (WORK / "template.html").read_text(encoding="utf-8")
    (ROOT / "cards.html").write_text(template.replace("<!--CARDS-->", "\n".join(cards_html)), encoding="utf-8")
    (WORK / "source-segments.json").write_text(json.dumps(segments, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(doc['cards'])} cards, {len(segments)} segments")


if __name__ == "__main__":
    build()
