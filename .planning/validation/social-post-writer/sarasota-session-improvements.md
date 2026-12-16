# social-post-writer: improvements from the Sarasota session

Labels: **(O)** observed in the transcript or files, **(I)** inferred. `L` = line in the 2,663-line transcript.

## 1. Verdict

The skill treats the author as a source of notes, not as a co-writer. The old version pasted the rough brief under emoji headings (L153: "like kid's writing… AI slop") (O). The mid-session "Write from notes" fix then rewrote everything in the model's restrained voice, including text the author typed in reply to a draft (O). What carried the published post came from the author's own file edits (brisket, per-pound prices, the Costco and Miami comparisons, 炸鸡/鸡腿), not from the skill's drafting or chat questions (O). Most rework loops follow from that (I).

## 2. Improvements, by impact

**1. Add a third input class: author revision.**
- Evidence: the L1319 side-chat relay said "Treat the user's version as notes, not final copy" (O). The L1392 rewrite reworded "sarasota的沙真的踩着很舒服啊" and "另外推荐一下这个酒店", and dropped "忘记拍照了" (O). The author then hand-rewrote four of five card bodies (L1974): 225 characters added, 95 of the agent's 442 removed (O, difflib). Once the agent kept the wording and only listed queries (L2136), the author went on to publish (O).
- Change: `SKILL.md`, "Write from notes", first paragraph. Text the author types or edits after seeing a draft is a draft: keep their sentences, fix only typos and mechanical normalization, ask about the rest. "Blurbs under headings are notes" applies to the first input only.
- Check: a fresh agent given `card-text.md` keeps those three lines.

**2. One editable copy file feeds both cards and caption.**
- Evidence: three user turns only approved a re-sync (L487, L1522, L2141) (O). `card-text.md` went stale after one use (L1968), so the author edited copy inside absolutely positioned HTML (O). Chat requests for a concrete detail (L482, L594) got none; the details arrived in the file (O).
- Change: `image-packages.md`, "Deliver and synchronize". Keep one copy file in the format the author already used (per card 标题 / 正文 / 图片说明, plus caption-only lines), with open questions as inline markers. Regenerate cards and caption from it, in the same pass, and report the diff without asking.
- Check: no turn that only approves a sync.

**3. Stop flattening this author's voice.**
- Evidence: the author's final text has 超级 four times, "顺便推荐一下酒店", "还是很推荐的", and comparisons to Miami, 炸鸡, Costco, a motel and Hyatt (O). The author deleted the agent's "大也就只是大", "才发现晚了一步" and "蟹是带回酒店吃的" (O). "Earn each verdict… or cut them" and the ban on "另外" joins push against this voice (I).
- Change: `SKILL.md`, "Earn each verdict". Keep a recommendation the author wrote and attach the detail to it; prefer a comparison the reader knows. In "Learn the voice", read a project voice file, and append author-versus-draft differences to it after each publish.
- Check: agent card text surviving the author's edit. Baseline: 347 of 442 characters kept, 225 added.

**4. Layout must survive longer text, and the check must catch overlap.**
- Evidence: the author's edit grew card text from 558 to 688 characters. Three cards were re-laid by hand, then two again for dead space (L2060–L2136) (O). The render check "only reports text that runs off the edge of the card" (L2136) and never fired (O).
- Change: `image-packages.md`, "Lay out and render". Text blocks in normal flow, photos take the remaining height. Compare each text box against sibling text and image boxes. Fail on unresolved placeholders such as `{emoji:捂脸}`.
- Check: with 25% more text, a card still fits or the check names it.

**5. A missing photo: offer the honest gap before sourcing.**
- Evidence: the brief asked for a web photo of the counter (O, post session L7). `card-text.md` already said "忘记拍照了"; the L1392 rewrite dropped it and kept a CC-credited photo of a different market (O). L1559: "removes the internet picture and be transpraent that i forget to take it" (O).
- Change: `image-packages.md`, provenance paragraph. When no author photo exists, offer "say so in the text" beside sourcing. Never remove an admission the author wrote.
- Check: a brief with a missing photo yields a question or an admission, not a third-party image.

**6. Publishing preflight.**
- Evidence: after the L2212 request, four more user turns passed before the creator page loaded (to L2385): Brave could not be driven, computer use is view-only in browsers, the extension was not connected, and creator.xiaohongshu.com asked for sign-in while the account was on creator.rednote.com (O). The 3–5 MB PNGs were converted at publish time to JPGs for a 10 MB upload limit (L2242, L2329) (O). The local count was 768; the editor showed 904/1000 (L2189, L2583) (O). Topics and whitespace explain the gap (I).
- Change: `xiaohongshu.md`, last paragraph, as a checklist. Confirm which controllable browser holds the sign-in and which creator URL the author uses. Export upload JPGs with the render. Estimate length as body plus topics with whitespace. Stop before 发布 and ask once, including unset options (原创声明, location). `SKILL.md`'s "Existing authorization… is sufficient" contradicts the stop that worked; rewrite it.
- Check: at most one user turn between "post it" and the filled draft.

**7. Blocking facts and mechanical fixes belong in the numbered ask.**
- Evidence: prices went onto the cards without a unit; the question was asked twice (L1509, L1554) before the L1559 answer, "per pound" (O). At L2136 four queries sat above a single ask about the caption. The author answered only that ask, so the published cards read "siesta key", "miami" and "肉价比" while the caption is capitalized (O, `final/index.html`).
- Change: `SKILL.md`, revision checklist. A number without a unit blocks layout. Apply proper-noun casing and CJK–Latin spacing to cards and caption alike. Put every remaining wording query in the numbered list.
- Check: grep card text for lowercase forms of the caption's place names.

**8. Card headings are optional and go where the story turns.**
- Evidence: L1319 quotes the user: "it doesn't have to have a title for each image. The key is to share the story in an engaged way" (O). The agent then removed card 3's heading. The Fable review (L1800: layout 3.5, writing 4, connection 3, readability 4, engagement 3) made restoring it its one must-fix, and the author kept a full-sentence heading there (O).
- Change: `image-packages.md`, "Agree the content boundary". Say so, and allow a full-sentence heading.
- Check: the first render puts a heading on the turning card, not on every card.

## 3. What worked, keep

- No invented facts; three inferences were listed and confirmed (L594, L1079) (O).
- The chronological reorder survived to publication, and the unit was left off, not guessed (O).
- Topics were picked from the `#` dropdown, as `xiaohongshu.md` already instructs; all 8 linked (L2583) (O). The stop before 发布 got a one-turn approval (L2588) (O).
- Backups before each rewrite (O). Exception: `index.user-edit.html` is in `/private/tmp/claude-501/`, not the `.planning` path reported at L2136 (O).
- Optional model review: its card 3 heading, caption fact line and closing question shipped (O). It also praised the agent-written "大也就只是大" (L482) as the author's line; the author later deleted it (O). Use reviews for layout and engagement, not voice (I).

## 4. Considered and rejected

- More connection rules or an outside writing skill: seven rulesify skills were tested and none beat a plain rewrite (O, `summary.md`); the author's fix was content and voice (I).
- More interview questions: the author answered chat with one-liners; the file worked (O).
- Mandatory model review: it cannot tell whose line is whose (I).
- Hard-coding the 20 and 1,000 limits: one observation; record it with its date (I).
- Sandbox workarounds for Chromium and `sips` (L1598, L2076): environment, not skill (I).
- A crop rule from "zoom out a bit" (L1676): a one-off, after an agent crop that hid a fly (O).
