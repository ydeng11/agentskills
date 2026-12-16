# Process: 3-tomato-guide

Brief: Xiaohongshu image-card how-to, from notes. Author unavailable, so the skill's "exactly one post / package" path applies: steps 1-3 done internally, strongest package delivered, questions after it.

## Files

- `copy.md` — single editable source (title, cover, card blocks, caption, topics). sha256 in `work/copy.sha256`.
- `build.py` — parses `copy.md`, writes `html/NN.html` + `html/all.html`, `title.txt`, `body.txt`, `work/source-segments.json`. Diagrams are inline SVG generated here; their labels come from the `图：名｜标注` lines in `copy.md`.
- `fit.js` — per-card type rebalance (step text 42px, steps down to 36px minimum only if a section overflows).
- `check_layout.js` + `render.py` — geometry check, DOM text extraction, PNG export, preview. Uses `chromium_headless_shell-1234` (the full Chromium build hung on `--dump-dom`).
- `cards/01-06.png`, `preview.png` (phone-scale contact sheet, 360×480 per card).

## Step 1: material

Stance: 新手别从育苗开始 + three reasons + promise of a 育苗 follow-up. Three varieties. Seedling criteria (good / bad / too small / too big) and 2–3 day rest on arrival. Habit numbers (≥6h sun, pH 6.0–6.8, pot ≥20cm, 20–30°C, no frost). Pot/soil prep. 7 planting steps. Six growth-stage items. Regional calendar. Timeline (30 days to flower, 45–60 to ripe, 2.5–3 months). Photos: 手捧小苗, 搭好架的盆栽, 手指掐侧枝, 开花到成熟几个阶段; no planting photos. No voice file or earlier posts in the project; notes are written register, no emoji.

## Step 2: angles (6)

1. 从买苗到采收的完整步骤 (the obvious search guide).
2. 新手别从育苗开始 (the author's stance as the hook).
3. 你那里什么时候买苗：南中北时间表 (calendar first).
4. 杈长到 3cm 就抹 (one small move, too small for a whole post).
5. 全是“不”：不暴晒、不施肥、不天天浇、不浇半截水、不淋叶子、宁少勿多 (a device already in the notes; the odd one).
6. 倒数：定植→30 天开花→45–60 天成熟 (timeline as the spine).

## Step 3: drafts (title + cover + opening)

- A (designed-cards variant of 备忘录截图攻略): 「阳台种小番茄新手教程｜从买苗到采收」; cover 「阳台种小番茄 / 买苗种到采收」 + sun/temperature facts; caption opens 「新手别从育苗开始。」 — **chosen**: the author asked for a 新手教程 on cards, and three of their four photo types are procedure shots that match single sections.
- B (no template, angle 5): 「阳台小番茄｜这几件事别做」; cover three large lines 「不暴晒 不施肥 / 不天天浇 / 宁少勿多」; caption opens with the rules themselves. Named in package.md as the angle to try next.
- C (angle 3, 同构编号清单): 「小番茄什么时候买苗｜南中北时间表」; cover a three-region card; caption opens 「南方春天 2–4 月、秋天 8–10 月都能种」.

## Rules followed

- Read xiaohongshu.md and image-packages.md before drafting; media planned first, caption last.
- Split mode (default for a how-to): procedure on cards; why, varieties, regional calendar and the 育苗 promise in the caption. Checked by code that no card segment appears in the caption.
- Reference-card rules: numbered sections two to a card, heading = step + bracket, numbered fragments, one picture per section (author photo placeholder or drawn diagram), one template (colors, heading, picture on the right), cover = promise in large type + key facts.
- Title: search register with 「｜」, 17/20 by the web-publisher rule. Body: plain text, no headings/emoji, ends on the last fact (the northern calendar line), no question to readers. 8 topics after the text, seasonal one last.
- Kept the author's recommendations and first person (「我再单独出一期」), their numbers and units. No invented payoffs: every bracket is the author's own phrase (随长随绑, 只留主茎, 见干见湿, 薄肥勤施宁少勿多, 养分集中给果子, 越摘越结, 盆底必须有排水孔, 带营养钵或土坨的最好) or a count/time from the notes.
- Revision pass from notes: removed a duplicate (pot size and 盆底排水孔 appeared under both 习性 and 定植前准备; 光照不够会徒长落花 was both a heading bracket and a step); kept the 缓苗 rest in both places because it may be two separate rests (asked).
- No photo borrowed across cards: planting has no photo, so its section uses a cross-section diagram. The 开花到成熟 set is used for the cover (ripe shot) and section 九 (the stages), both of which show what their text says.
- Questions not inline: see conflicts below. Listed after the package, each naming its line, three plus the post-level one.
- Checks run (all pass): `check_post.py --platform xiaohongshu --max-title 20` (17); body + topics `--max-body 1000` (242 code points); coverage, 65 source vs 65 DOM-extracted segments, match; marker check on the extracted card text; geometry per card (text inside card and its box, no text/text or text/figure overlap, figures inside sections, no stray text outside `[data-seg]`/placeholders); +25% text stress build passes (cards 2/3/5 rebalance to 37–39px); PNG count, order, 1080×1440 read from file headers; copy hash unchanged after render. Inspected every PNG and the phone-scale preview by eye.

## Rules unclear or conflicting

1. **Inline `{{问：…}}` vs. a complete package.** The skill says questions go in the copy file beside the line when one exists, and the checker fails any `{{…}}`, so cards cannot render with them. For a blind "exactly one post" run, I listed questions after the package instead. The skill does not say which wins.
2. **"Settle wording with the author before the final layout"** (image-packages) vs. "deliver the strongest complete package" with no author. Followed the latter.
3. **Two-or-three sections per card vs. density.** 定植 has 7 steps; paired with 备盆备土 it overflowed at readable type. To keep two per card I moved 光照/温度 onto the cover's key-facts block and moved the timeline from the caption onto card 6 (section 九). The reference's designed-cards variant and the split rule both put a timeline in the caption by default; this deviates for layout reasons and because the author's 开花到成熟 photos illustrate exactly that timeline.
4. **15% empty-height rule is undefined.** Measured as rows inside the card's safe padding covered by no text or picture: every card is 9.5–14.7%, all padding and gaps. But short sections (2–3 steps beside a tall picture) leave 40–70% of the text column blank, which the rule as written does not catch. Mitigated by widening pictures in sections with ≤3 steps (430px vs 300px); still visible on cards 5–6.
5. **Bracket payoff.** The template wants each heading to name "what it buys", but the notes give a benefit for only a few steps. Inventing one (e.g. 防倒伏) would widen the facts, so some brackets carry a rule or a count instead.
6. **Cover key facts in split mode.** "Nothing appears in both" covers cards vs caption only; the cover summarising card content is allowed by the reference-card rule. Avoided repeating anything between cover and the other cards anyway.
7. **Diagram labels as public text.** Not addressed by the coverage rules. Treated them as card text: they live in `copy.md` and are part of the coverage arrays.

## Judgment calls

- Six images (cover + five), ten sections. Section order follows the notes except 光照/温度, which went to the cover.
- 缓苗 kept twice (arrival and post-planting), flagged as question 1.
- Seasonal topic #春天种什么: the next planting window from mid-December is spring.
- Number+unit groups and each step's last three characters are kept from wrapping via nowrap spans (DOM text unchanged, verified by the coverage check).
- Told the author to apply 「笔记含AI合成内容」, since copy and diagrams are AI-made.
