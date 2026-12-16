# Process: 3-tomato-guide

Skill run as written: `skills/social-post-writer/SKILL.md`, `references/xiaohongshu.md`, `references/image-packages.md`, `scripts/check_post.py`. No web, no Xiaohongshu, nothing else in the benchmark folder read.

## Rules followed

- **Choose the work.** Request is a new post and an image package; no proofreading or fact-check requested, so none run and none offered.
- **Exactly one post / package.** Did loop steps 1–3 myself (material, 7 angles, 3 drafts as title + cover + opening), delivered the strongest in full, one line naming another angle, questions after the package.
- **Angles considered.** (1) skip seedling-raising, buy seedlings (author's stance); (2) the whole timeline, 2.5–3 months; (3) only 打杈, "3cm then pinch" (the too-small one); (4) regional planting calendar, "can I plant now"; (5) watering mistakes 见干见湿; (6) "越摘越结" as the hook; (7) numbers-only cheat sheet (no template). Drafted 1, 7 and 2; chose 1.
- **Platform reference first.** How-to title built for search (keyword + 「｜」 + promise), 15 by `--platform xiaohongshu`. Cover is how-to style: 3 large lines, white/yellow with dark outline, plus a sub line, kept away from top and bottom edges. 3:4 throughout. Written register, no emoji, to match the brief. Guide content on the images, so body short (112 code points; reference: 11 of 26 strong notes under 40, guides short). Ends on the last fact. 8 topics after the text, plain keywords. No contact details.
- **Write from notes.** Treated the brief as notes: kept facts, recommendations, the author's headings, first person 「我」 and the 「以后我再单独出一期」 promise; did not keep note order or wording. Merged the duplicated 「盆口径 ≥20cm」 (in both 习性 and 定植前准备) into 定植前准备, and the duplicated soil advice likewise (pH stays under 习性). No voice file or earlier posts exist in the project, so voice taken from the brief itself.
- **No widening.** Checked each sentence against the notes. Removed two widenings found on reread: 「气温稳定在 15°C」 became 「稳定在 15°C」 (notes do not say air vs soil), and the caption 「从定植到吃上」 became 「全程」. Placeholder labels for the stage photos say 开花/中间/成熟, not invented stage names.
- **Photos match cards.** Author has 4 photo subjects; each is placed only on a card whose text describes it. No 定植 photo, so the 定植步骤 card is text-only; did not borrow another photo; did not add a public admission the author did not write (offered it as a question).
- **copy.md** is the single editable source: title, one block per card (heading, body, photo), caption lines, topics. Cards, title.txt, body.txt and the source segments are generated from it by `.work/build.py`.
- **Layout.** Normal-flow column; photo takes the leftover height (min 470px). Body type fits from 52px (58px on text-only cards) down to a 32px floor. Numbers with units wrapped in nowrap spans so 「20–30°C」 never splits. Tried +25% text on every paragraph.
- **Checks run (all pass):**
  - `check_post.py --platform xiaohongshu --title-file title.txt --max-title 20 --body-file body.txt --max-body 1000`: title 15, body 112 (topics included), no markers.
  - Coverage: 44 source segments from copy.md vs 44 segments read from rendered DOM `textContent`, `check_post.py --source-segments/--rendered-segments`: match.
  - Geometry in Chromium (`.work/render.py`, results printed per card): every text box and photo inside the card, no text/text or text/photo overlap, no horizontal clipping, no column overflow, no text outside the counted segments, empty height ≤15% (max 8%, card 05). Same checks at +25% text: pass, smallest body size 46px.
  - PNGs: 10 files, each 1080×1440, names 01–10 in card order; preview.png built from them. Looked at the preview and at cards 01, 05 and 10 at full size.
  - copy.md sha256 at render: `224595a87a4f8de02ae1842d032400c7763d7429da1b8d8150f6cb53170c47ae`.

## Unclear or conflicting rules

1. **Where questions go.** "Draw out details" says ask beside the line as `{{问：…}}` in the copy file, not in chat. The one-post rule says deliver the strongest complete package and put questions after it, and the checker fails any card or caption containing `{{`. With the author unavailable, inline markers would either block the render or force stripping (forbidden). I kept copy.md clean and put the questions in package.md, each tied to a card. The skill does not say which rule wins when the author is unreachable or when a render is requested in the same turn as the first draft.
2. **Full text vs highlights.** The brief lists all points and asks for cards; it does not say "all text on the cards". The skill says establish it from the brief or ask. I inferred full text (every point on the cards, caption short) because XHS guides put content on the images. Judgment, not stated.
3. **Author headings vs "most cards need no heading".** image-packages says add headings only where the story turns, but "headings the author wrote stay", and "Guides … may need headings." Kept all 7 author headings; added none except the 「生长期」 kicker, which is also the author's heading (shown as a tag on cards 07–10 because the section spans four cards).
4. **Geometry "must not overlap a photo" vs XHS cover style.** The reference describes cover headlines in large outlined text, which sits on the photo. I exempted only the cover from the text/photo overlap check; text/text overlap is still checked there.
5. **"Draft" stage vs settled copy.** image-packages says settle wording with the author before final layout; the one-post rule says deliver a complete package. Rendered anyway, as instructed, and said the copy is not yet approved.
6. **Empty-height rule on text-only cards.** Text-only cards first came out 19–29% empty at a uniform 46–52px. Fixed by letting text-only cards use larger type (up to 58px), so body size now differs between cards (50–58px). The skill does not say whether consistent type size or the 15% rule takes priority.
7. **Duplicate 缓苗 2–3 天.** The "same advice twice" rule says keep one, but the notes put it in two contexts (on arrival; after transplanting) that may be two separate rests. Cutting one could drop a real step, so both stay and the author is asked.

## Judgment calls

- Chose the "别从育苗开始" angle: it is the only line in the notes that takes a side, and it fits both search (阳台种小番茄) and the how-to cover.
- Moved 种植时间 from last to card 03, right after "buy seedlings", because the reader needs to know when to buy before how to plant.
- Cover photo is "成熟的小番茄", and 手捧小苗 went to card 02 where the text says 「直接买小苗」. This reuses a ripe photo on card 10's stage strip; asked the author for a second ripe shot or a cover swap.
- Light rewording for complete card sentences (e.g. 「浇到盆底流出水」 for 「到盆底流水」); no new facts.
- Caption repeats the card 02 stance and the timeline instead of pointing at the images (a line about the layout would break the "no line about the photos" rule).
- Placeholder boxes read 「照片：…」; the label text is excluded from coverage and from the "text outside segments" check.
- Headless Chromium could not start inside the command sandbox (mach-port bootstrap denied), so rendering commands ran outside it.
