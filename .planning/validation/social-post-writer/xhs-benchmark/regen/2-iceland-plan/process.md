# Process notes: 2-iceland-plan (blind run of social-post-writer as written)

## Rules followed

- Choose the work: a new post, so the "From a thought to a post" loop. The brief asks for exactly one post, so steps 1-3 done myself, strongest draft delivered, alternatives shown, questions placed after the package (per the "exactly one post" sentence and the "draft, and put any remaining questions after the drafts" rule).
- Read the platform reference before drafting: references/xiaohongshu.md read in full. image-packages.md not read: SKILL.md gates it on the user asking for cards or a carousel to be made, and the brief asks only for the note.
- Media first: cover and image plan written before the body. No photos exist, so used the reference's no-image options (文字配图 / text card / memo screenshot). 3:4 throughout, text kept off top and bottom edges.
- Notes vs draft: the brief is notes (bullets). Kept facts, opinions and vivid phrases ("半 J 半 P", "到时候随缘", "有点莽，但想先出发再说", "吃吃逛逛", "第一次一个人去这么远", "特别兴奋"), kept person ("我"), kept the admission-like details (D6 undecided, no photos -> text-card cover).
- Voice: searched the project for a voice file (none outside the excluded benchmark folder); no earlier posts available. Matched the brief's own register: full sentences with commas/periods, Chinese-Latin spacing as the author typed it ("1.3 万多", "40 分钟").
- Step 2: seven angles opened (itinerary-as-search, the 40-minute connection, half-J-half-P/D6 blank, the 1.3万 number, first solo trip this far, a no-photo pre-trip note, Budapest one day + sleeping on the plane).
- Step 3: three drafts differing in angle and form: A guide (memo-screenshot template 备忘录截图攻略, hybridised with a story cover), B continuous first-person account (no template), C chat-register short lines. B labelled as the take the author did not ask for.
- Sizing: long body, so A in full; B and C as title + cover + opening lines.
- Step 4: one-sentence recommendation of A; one line naming the next angle to try (B).
- Facts not widened: checked every "happened" sentence. Did not say self-drive or tours, did not say where the 40-minute connection is, did not imply the transfer is Stockholm->Budapest, did not promise aurora, did not call it 攻略 (untested plan), did not break down the 1.3万. Title says 8天, which matches D1-D8; did not say 冰岛8天 because D8 is Budapest.
- Ending: body ends on the last fact ("晚上在飞机上睡"), no question to readers, no moral, no greeting, no like/follow ask.
- Topics: 10 (the publisher cap), after the text, subject keywords -> place names -> seasonal.
- Declarations: told the author to apply 「笔记含AI合成内容」 if true.
- Checker: run with --platform xiaohongshu on title.txt and body.txt (topics included, since the reference says keep text plus topics under 1,000). Exit 0: title 15 (web rule), body 266. Default code-point title count 18. Alternative titles counted with the same script: B 16, C 13. All counts shown in the package come from the script.

## Unclear or conflicting

- "Exactly one post" says deliver the strongest draft and add one line naming another angle; the parent's brief also asked for the other drafts. I showed B and C (title/cover/opening) plus the one-line next angle. The skill does not say whether the full loop output should still be shown in the one-post case.
- The "Draw out details" section says to put questions beside the line as {{问：…}} in a copy file, but the one-post rule says put questions after the package. With no copy file requested beyond package.md, and the checker rejecting {{…}} in public text, I put numbered questions after the package. Conflict between the two placements is unresolved in the skill.
- Body length: the reference observes no strong note between 250 and 590 characters; A sits at 266 with topics. The memo-screenshot template says the body is "nothing or a short skeleton"; A's body is a skeleton plus four short lines. Treated the 250-590 gap as an observation, not a rule.
- "Earn each verdict": "特别兴奋" is the author's own bare feeling. The skill says keep the author's verdicts and ask for a detail; I kept it as-is and did not ask (the question budget went to facts readers will need). Judgment call.
- The memo template puts prices in brackets per stop and "a line or two of advice". The author has no per-stop prices and, pre-trip, no advice; left both out rather than invent, and asked for the cost split.
- 攻略 vs 行程: the template's title pattern uses 攻略/怎么玩; chose 行程 because the trip has not happened and 攻略 would claim tested advice.

## Judgment calls

- Opened the body with the author's feeling line ("第一次一个人去这么远，特别兴奋。") rather than the cost, so the body opens on the person, and the itinerary closes it.
- Paragraph joins use only the author's facts; deliberately avoided linking the ticket to "半 J 半 P" (an inference) with a phrase like "连机票都是这个风格".
- Changed "有行程" to "行程排好了" in A (same fact, reads as a sentence); kept "有行程" verbatim in C's chat register.
- Picked A over B because the request is "分享我的冰岛行程计划" and searchers look for 冰岛行程; B is the stronger story but hides the itinerary the author asked to share.
- Optional cost card listed but marked as blocked on the author's breakdown, rather than left out.
