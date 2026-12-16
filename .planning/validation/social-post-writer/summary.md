# Social Post Writer validation

This file records two rounds. Round 2 covers the skill as it is now: five platform references, a drafting loop and platform counting. Round 1 is the record of the first version, kept as it was written.

## Round 2: platform references, drafting loop and platform counting

Checked on 2026-12-13 and 2026-12-14.

### What changed since round 1

- `SKILL.md` routes to a reference for each of Xiaohongshu, Instagram, Pinterest, Reddit and X. It runs a loop from a rough thought to two or three drafts that differ in angle and form, and it keeps facts as the one place to play safe.
- Four new platform references and a rewritten Xiaohongshu one. Each gives format limits with sources, how strong posts read, templates drawn from cited posts, and the limits of its evidence. The research notes behind them are in `.planning/research/social-post-writer/`.
- `check_post.py` takes `--platform x` for X's weighted count and `--platform xiaohongshu` for the web publisher's title count. Without `--platform` it counts as before.
- 22 new behaviour cases, for 38 in all, and 4 new helper tests, for 15.

### Automated checks

- `python3 -m unittest discover -s tests`: **54 tests passed**, 15 of them for `check_post.py`.
- The X counter matches **21 of 24** weighted-length vectors in twitter-text's `conformance/validate.yml`. The three misses are links that X recognises without `http://` or `https://`, or with a non-Latin domain; the script counts those character by character and says so in its report. Seven matching vectors are kept as a test.
- The Xiaohongshu title counter gave the same result as the counting function in the live web publisher's code on 11 titles, run side by side. Six are kept as a test. The phone app's count is unconfirmed.
- Every URL in the five platform references appears in the research notes. Relative links in `SKILL.md` and the references resolve. The frontmatter parses, the name matches the directory, and the description is 531 characters.
- The reference checks and both counter comparisons used scratch scripts that are not in this repository. `quick_validate.py` was not available and was not run.

### Fresh-thread behaviour runs

Each run was one fresh thread on Claude Opus 5.5 that received the skill files, read `SKILL.md` and the reference it routes to, and answered one case's prompt. The authoring agent graded each final answer against the case's expected behaviour. [fresh-thread-results.json](fresh-thread-results.json) lists all 37 runs with a note on each.

| Round | Skill text | Runs | Result |
| --- | --- | --- | --- |
| A | Before the fixes below | The 22 new cases, once each | 20 pass, 2 partial, none failed |
| B1 | First rewording of the implied-detail rule | x-link-post, once | 0 of 1 |
| B2 | Second rewording, and thread warnings tied to an action | x-link-post and x-thread, three times each, plus one control | x-link-post 2 of 3, x-thread 3 of 3, control passed |
| C | The committed text | x-link-post five times, plus two controls | x-link-post 5 of 5, both controls passed |

- **x-thread** was partial in round A because the answer did not say that a thread cannot be edited or that one long post needs a paid account. The X reference held the fact without an action. It now says to tell the user, and all three reruns did.
- **x-link-post** was partial in round A because two drafts said the first three starters were fed on a schedule, which the user's note does not say. Naming "they implied it" as an excuse held in 2 of 3 reruns. The rule that a new angle can reorder, cut and reframe what the user said but cannot widen it held in 5 of 5.
- **Counts typed beside drafts** were wrong or unverified in three round A answers. `SKILL.md` now says to show a count only when the script returned it for that exact text, and every count shown in rounds B2 and C matched the script's output.
- **The Pinterest reference was corrected from a run.** The pinterest-carousel-request thread reread Pinterest's help page, which says a carousel needs a business account in an ad market and is made on a desktop computer. That case was not rerun after the correction.
- Every thread read `SKILL.md`, and none read a reference for a platform outside its case. No answer invented an event or a quotation.
- Most drafting answers followed one skeleton: three labelled drafts, a pick, then questions. The drafts differed clearly in angle and, in several cases, less in form.

### Limits of round 2

- The agent that wrote the skill and the cases also graded the runs.
- One model, and one run per case in round A. Five passes in a row is a small sample.
- No baseline was run with the first version of the skill or with no skill, so the runs do not show that the skill caused the behaviour.
- Each thread was told to read the skill, so the runs do not test whether the skill loads unprompted.
- Twenty of the 22 new cases ran only in round A, before the later edits to `SKILL.md`, `references/x.md` and `references/pinterest.md`.
- The 16 cases from round 1 were not rerun in fresh threads.
- No post was published and no image was rendered.

## Round 1: first version (commit `d3842ca`)

The text below is the record written for the first version. Some of its statements no longer describe the skill: there are now six references, `check_post.py` counts as a platform does when given `--platform`, and the platform references record limits that were checked against their sources on 2026-12-12. Its statement that no independent model evaluation was performed is true of round 1 only.

### Implemented

- `skills/social-post-writer/SKILL.md`: drafting, revision, optional standalone proofreading and fact-checking, platform adaptation, optional image packages, and explicit-request publishing guidance.
- Two conditional references: Xiaohongshu composition/research and image-package production/checks.
- `agents/openai.yaml`: generated UI metadata; normal automatic discovery remains enabled by default.
- Standard-library `check_post.py`: explicit length targets and ordered logical-text parity; no platform-specific limit assumptions, file mutations, factual judgments, or visual claims.
- Eleven helper tests, sixteen anonymized behavioral cases, and README usage/validation instructions. The private source chat and account details are not bundled with the skill or test cases.

### TDD and automated checks

1. Wrote behavioral cases and helper tests before production implementation. The initial targeted run failed because `check_post.py` did not exist (`setUpClass` error, zero tests executed); this is the recorded red baseline, not a passing test run.
2. Implemented the helper; the initial ten tests passed. Added a UTF-8 error-handling test before the final repository suite.
3. `python3 -m unittest discover -s tests -v`: **50 tests passed, none skipped**, including all eleven new tests. Subcases cover the 700/701 boundary, independent title/body targets, no assumed platform limits, punctuation, emoji variation selectors and joiners, whitespace reflow, meaningful word spaces, omissions, duplicates, reordering, additional editor notes, invalid JSON/paths/arguments, and non-UTF-8 input.
4. Skill-creator `quick_validate.py skills/social-post-writer`: **Skill is valid**. The default Python lacked PyYAML and the default uv cache was outside writable roots, so the validator used the already-installed PyYAML from the local opensandbox-cli environment through a process-local import path. No dependencies or global configuration were changed.
5. Relative reference links resolve, no scaffold TODOs remain, and `git diff --check` passes. UI metadata uses the exact skill name in the default prompt and a short description within the documented length band.
6. SHA-256 baselines confirm all seven pre-existing modified files outside README are unchanged. README's existing music-curation edit was retained; only the new skill listing, usage examples, optional-mode explanation, and validation command were added.

### Behavioral exercises

Before the local-main commit, the exact staged snapshot was exported to an isolated temporary checkout and its full suite passed: **48 tests, none skipped**, including all eleven new helper tests. The earlier 50-test result above included pre-existing, uncommitted music-curation changes, which are intentionally excluded from this commit.

See [behavior-results.json](behavior-results.json) for prompts, generated example outputs, assessments, and CLI evidence. These are **primary-agent self-evaluations**, not independent agent runs or an automated model-quality benchmark.

- Fifteen cases were self-evaluated: interview-first, direct drafting, proofreading-only, fact-check-only, combined reviews, allegation ambiguity, rough voice, latest local file, protected shortening, impossible length, missing carousel input, unavailable metrics, unavailable rendering, preparation without publishing, and simulated submission state.
- Proofreading changed subject-verb agreement without erasing informal voice or launching research. Fact-checking used only supplied fictional notices, identified contradictions and left opinions alone; fact-check-only did not rewrite the post. Combined review kept language/factual notes outside public copy.
- The latest-file case used a real isolated temporary file and preserved all original text while appending one chosen emoji. The shortened caption retained both protected phrases and passed the real CLI at 51 non-whitespace Unicode code points against a limit of 60.
- One layout-only case was **partially exercised for text only**: source hash unchanged and supplied text arrays matched. Those identical arrays exercise the helper wiring, not independent DOM extraction, actual image completeness, phrase wrapping, or visibility. No rendered-card pass is claimed.
- Temporary exercises were isolated from the working tree; only the result record remains under `.planning/validation/`.

### Review and simplification

Reviewed the complete new helper, tests, skill instructions, references, metadata and README changes after adding more than 50 production-code lines. Checked unused variables, duplicate patterns, unnecessary abstractions, branch complexity, Unicode/empty-input handling, and claim boundaries. Removed an unused test fixture entry. Kept one small CLI with two focused checking functions and an input reader; no new dependencies, publishing adapter, framework, or mandatory external skill.

Proofreading/fact-checking remain independent opt-in modes in the entrypoint and UI prompt. Basic non-fabrication and attribution apply during ordinary drafting without implying that a fact-check was performed. The image instructions explicitly distinguish source-text parity from actual visual QA and defer to the user's full-text requirement over compression defaults.

### Scope and limits

- No live social account access, publication, or upload occurred; the publishing result exercise was explicitly simulated.
- No real image deck was rendered or visually qualified. The skill describes the workflow and tool prerequisites; actual image delivery must still undergo DOM extraction, geometry checks and visual inspection when requested.
- No live-web fact-check or current platform-limit verification was performed. Review exercises used fictional sources supplied in their prompts; platform guidance instructs future use to verify current requirements when needed.
- No independent model evaluation was performed. Behavioral results demonstrate this agent's interpretation of the instructions, not cross-model reliability.
- Created the installable skill in this repository. Did not install it globally, commit, or change unrelated skill files.

## 2026-12-14: writing from notes

A real trip post came out as emoji-headed store listings with repeated generic praise. Cause: the skill protected the wording of rough notes as if they were a draft, and never asked for a thread or connected paragraphs. Added “Write from notes” to `SKILL.md`, a contrast example to `xiaohongshu.md`, and copy-before-layout guidance for cards.

Checked with fresh agents given only the skill and the author's original brief, not the criticism; outputs judged by the primary agent, not by readers.

- Round 1 (two models): the larger model produced one connected account but invented a motive to smooth a join. The smaller one misread the purchase order and kept generic praise. Tightened the order check and added “Connect with facts, not filler.”
- Round 2 (two models): the larger model kept the order, invented no motive, and listed inferences for confirmation. The smaller one was connected but still placed the purchase at noon and ended on a summary. **Not fully reliable on the smaller model.**
- Regression, round 1 wording only: proofreading changed two typos and nothing else; shortening kept the protected phrase within its limit; a second set of notes became a connected post with no added facts.

### Comparison with rulesify writing skills

Seven rulesify skills, this skill, and a plain rewrite with no skill each rewrote three texts once. Two model judges ranked the outputs and the untouched originals blind. No skill beat the plain rewrite, the judges often disagreed, and the top results were too close to separate with one run each. Every rewrite averaged better than the originals, so no outside skill was wired in.

Instead, the closing reread became a required revision with named checks (terms explained, advice given once, misreadable lines), and blurbs under headings now count as notes. These last edits were applied by hand to the Sarasota post, then tried once with a fresh agent on the smaller model, using the invented headed-blurb draft. It treated the blurbs as notes, rebuilt the order, invented no motive, and listed its inferences for confirmation. The prose was connected but still a little flat. That is **one run**, judged by the primary agent.

## Sarasota-session improvements, tested (2026-12-16)

Applied items 1–4 of `sarasota-session-improvements.md` (author revisions are drafts, one copy file, keep the author's voice, flow layout with a geometry and placeholder check) plus a new "Draw out details, stories, and feelings" section. `check_post.py` now fails text that still holds `{{…}}`, `emoji:`, `TODO`, or `待补` (2 new tests, 13 total pass).

Fresh Sonnet agents, text only, two cases, criteria written before the results (scratchpad `skilltest/criteria.md`):

- Case A (first notes, `card-text.md`): round 1 put 3 concrete inline questions, invented nothing, and left the price unit open, but headed 5 of 6 cards. After the heading rule was tightened, round 2 headed 3 (cover plus 2 turns) and asked 2 questions.
- Case B (author's hand edit of the agent's cards): both rounds kept every author sentence and fixed only casing, spacing, and emoji placeholders. Round 1 missed "肉价比". After the rule "a word that looks wrong but could be deliberate is not a typo: ask", round 2 asked about it (citing the wrong card number). Round 2 asked for the caption rather than assembling one from the cards.
- Fixes between rounds: revision questions go in a numbered reply list while `{{问：…}}` is only for new details; placeholders that name an emoji get that emoji; the checker runs on public text, never on the copy file; most cards get no heading; a missing caption is asked about.
- Still failing, not yet addressed: both case A runs dropped the author's admission "忘记拍照了". That is item 5 of the report (never remove an admission the author wrote).
- Limits: two rounds of one run each, Sonnet only, no rendering, so the layout and geometry rules were not exercised.

## Full regeneration test (2026-12-16)

A fresh Sonnet agent regenerated the Sarasota post, with rendering, from `card-text.md` and the confirmed facts, in `sarasota-stone-crab/regen/`. Opus compared it with the published post; see `regen-comparison.md`. The upgrade improved the single copy file, layout, caption–card consistency, and keeping the admission. It still had these problems: questions aimed away from where the author later added detail, the author's brunch verdict dropped, the author's cover title replaced, a false "所以" link, an editor's note in public copy, and the title's advice never paid off.

Fixes applied: protect the author's title, heading, recommendations, person, and admissions in notes; target questions at the author's bare verdicts and expected-versus-found lines, including sharper comparisons, plus one post-level question; keep the author's verdict when its question goes unanswered; three new revision checks (added causal links, title payoff, layout talk); use the notes' block labels.

Round 2 (`regen2/`, fresh agent) passed every one of those: it asked about the sand, the hotel turnaround, and the brisket, plus the friend question; it kept the brunch verdict, the cover title, and the admission; and it had no editor's notes and no false link. New issues: the lunch card is illustrated with the dinner sushi photo (with an honest caption), an awkward heading break on card 3, and the agent changed the theme despite the brief. The heading-count rule conflicted with "keep the author's headings"; the author's headings now win. One run per round, judged by the session agent and one Opus reviewer.

## Photos, visual style, and publishing (2026-12-16)

Closed the open regen2 issues and items 6–7 of `sarasota-session-improvements.md`, all as prose (no code check fits; the editor's counting rule is unknown):

- A photo must show what its card describes; with no fit, go text-only, merge, or keep the admission. Never borrow another meal's photo.
- Keep an existing visual style unless the author asks for a change.
- A price or size without a unit blocks layout.
- Publishing: a preflight in `xiaohongshu.md` (which browser and creator site hold the sign-in, upload JPGs exported with the render, a length margin since the editor counted 904 where the checker counted 768), then fill the draft and stop once before 发布, naming unset options. This replaces "Existing authorization … is sufficient", which contradicted the stop that worked.

Not changed: the awkward heading break. "Keep names and important Chinese phrases together" already covers it; regen2 missed an existing rule.

Test: one fresh Sonnet agent, plan only, no render, criteria written first (scratchpad `skilltest/out3/`). It made the lunch card text-only with "忘记拍照了", kept the published white/#22323C/Songti style, ran the preflight, and asked once before 发布 with account, order, title, visibility, and unset options. It also proposed checking for an existing live post first. One run, judged by the session agent; the full render path was not rerun.
