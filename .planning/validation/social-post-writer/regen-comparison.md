# Sarasota stone crab: published vs regenerated (upgraded skill)

Labels: **(O)** observed in files or images, **(I)** inferred. PUB = `sarasota-stone-crab/final/` + `post-copy.md`. REGEN = `sarasota-stone-crab/regen/`. Notes = `card-text.md`.

## Summary

The upgraded skill produced a cleaner, consistent, factually tight package with a better causal order. It still drifts from this author's words: it replaced her cover title, folded her headings into body text, and dropped her brunch recommendation. Its questions had the right form but mostly the wrong targets. Two of its three questions would not have drawn out what she later added by hand (I).

## Comparison

- **Faithfulness.** Nothing material was invented (O). Small additions: "路过海鲜柜台" and "那时已经是晚饭时间"; the second is a confirmed fact (O). Kept: brisket 超级嫩, 零食和饮料, 睡觉发呆, the 21/39/27 prices with units, 第一次遇到周末放假的超市, the Hyatt 🤦, and the admission "海鲜柜台我忘记拍照了" (card 3) (O). This is better than both earlier text-only runs, which dropped that admission (O, `summary.md`). Dropped: the brunch verdict "味道也不错，还是推荐" (card 6) and "AI 也说…" (O). The author also cut the AI line from PUB (O). Caveat: the notes contain "大也就只是大", which `sarasota-session-improvements.md` attributes to the agent, and the author deleted it from PUB. REGEN kept it as her phrase, so the notes are not pure author text (O).
- **Voice.** PUB is the author's own wording (O). REGEN rewrote the cover from "石蟹的季节到了，是时候去 Sarasota 爽吃了", which PUB kept verbatim, to "Sarasota 爽吃石蟹，要早点去" (O). It adds "我" throughout, while the author writes "我们" (O). It turned "另外推荐一下这个酒店" into "好像和 Amish 文化有些关系，所以我也推荐这家", a false causal join (O, card 4).
- **Story and order.** REGEN moves the hotel (card 4) before the colossal verdict (card 5), so the crab is eaten before it is judged. That is causally better than PUB, where the size card comes before the hotel (I). The "要早点去" thread appears only in the title; the body never pays it off, and the post ends flat on "吃了 brunch。" (O). PUB's caption ends with advice and a question (O).
- **Readability and engagement.** Both use 40px Songti body text (O). PUB has more hooks: full-sentence headings on 5 of 6 cards, 😱/🤦, and a closing question (O). REGEN has headings on 3 cards (O) and reads calmer and less clickable (I).
- **Layout.** REGEN uses a flow layout and nothing overlaps (O, preview and cards 03 and 05 at full size). Defects: (1) `build.py:30` writes `style=object-position:50% 58%` unquoted, so the vertical crop is silently dropped (O). (2) The card 5 photo caption is in PingFang 600, while the rest of the set is Songti (O). (3) Card 3 has the editor-style line "这里放的是寿司和沙拉" and a stray tray edge at the bottom (O). (4) The sushi photo repeats on cards 3 and 4; PUB repeats it too (O). In PUB, text was hand-placed at fixed offsets (O).
- **Caption-card consistency.** REGEN's body.txt is the card bodies verbatim (O). PUB's cards read "siesta key", "miami", "costco" and "肉价比", while its caption is capitalized and adds a fact line and a closing (O). REGEN wins here.

## Verdicts on the applied changes

1. **Author revision is a draft: not exercised.** The run had a single notes input and no author round (O).
2. **One copy file: improved.** `copy.md` holds per-card 标题/正文/图片/图说, inline `{{问}}` and topics. `build.py` generates index.html, title, body and topics from it (O). It used its own block names ("## 卡片 2", "图说") instead of the author's ("## 2. Detwiler's", "图片说明") (O).
3. **Keep the author's voice: mixed.** Kept: the brisket and hotel recommendations, the Costco comparison and the Hyatt line (O). Regressed: the cover title, and the brunch recommendation dropped under the unanswered-question rule (O). There is no voice.md in the project, so the voice-file step was not exercised (O).
4. **Layout and geometry check: improved.** Per process-notes.md: flow layout, a +25% text stress pass, overlap and empty-space checks, and a marker check on DOM-extracted segments (O). I did not rerun them; the rendered cards show no overlap (O). The check cannot catch wrong crops or font mismatches (I).
5. **Draw-out section: improved in form, weak in targeting.** Each question sits beside its line. Each asks for a concrete answer, offers a sample shape marked as an example, follows the one-per-card and three-per-round limits, and none leaked into public text (O).

## Question quality

- Card 5 "石蟹肉本身吃起来是什么样": this would likely have produced 纤维感 (I). **Hit.**
- Card 3 "第一反应": this could have produced the 😱/🤦 (I). **Partial.**
- Card 6 "Breakfast Company 点了什么": the author added nothing about brunch. Her additions to that card were the Costco comparison and the captain-direct website (O). **Miss.**
- Not asked: "沙踩着很舒服" was a verdict with no comparison behind it, and the author added "比 Miami 强太多" (O). "一开始没抱什么期待" was an expected-vs-found line, and she added the motel name joke (O). Colossal "拿在手里像什么" is the skill's own example question (O), but it was skipped because the notes already said 拳头. The author upgraded that to 炸鸡/鸡腿 (O). The notes rule ("skip anything the notes already answer") and the cap together pushed the questions away from where she added most (I).

## Remaining gaps, ranked, with the smallest fix

1. **Question targeting.** In "Draw out", add: ask first on the author's own bare verdicts and expected-vs-found lines; ask for a sharper comparison even when the notes have one; allow one post-level question, "what would you tell a friend going next week", answered in the caption-only block.
2. **Author verdict vs unanswered question.** Add one sentence: an author-written verdict stays when its question goes unanswered; drop only verdicts the agent proposed.
3. **Author's title and headings in notes.** In "Write from notes", say that a 标题 line the author wrote is a chosen title or protected phrase, so keep it, as a heading or as body text.
4. **Thread payoff.** Add to the revision checklist: the advice the title promises appears in the body where the story earns it.
5. **Editor notes in public copy.** Add to the revision checklist: no line that describes the layout or the photo choice ("这里放的是…").
6. **Copy-file format.** In image-packages, require the author's own block labels when a notes file exists.

## process-notes.md "unclear" list

- **Real gaps:** verdict vs skip (gap 2); one-per-card vs thin verdicts (gap 1); full text vs highlights, which needs a default when the author can't answer ("per-card notes imply full text"); where topics come from (one line).
- **Noise or handled:** title equals cover (a judgment call, mooted by gap 3); the "AI 也说" line (handled by asking, and the author agreed by cutting it); the untasted medium recommendation (handled by listing the inference); the 15% empty-height definition, the source hash and `--max-title 20` (reasonable readings; the 20 is deliberately not hard-coded).

## Limits

One run, with no author round. I judged the results myself, so this is not reader-tested. Item 5 (the missing-photo admission) was kept in this run without the rule; one run doesn't show that it holds.
