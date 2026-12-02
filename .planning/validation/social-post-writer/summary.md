# Social Post Writer validation

## Implemented

- `skills/social-post-writer/SKILL.md`: drafting, revision, optional standalone proofreading and fact-checking, platform adaptation, optional image packages, and explicit-request publishing guidance.
- Two conditional references: Xiaohongshu composition/research and image-package production/checks.
- `agents/openai.yaml`: generated UI metadata; normal automatic discovery remains enabled by default.
- Standard-library `check_post.py`: explicit length targets and ordered logical-text parity; no platform-specific limit assumptions, file mutations, factual judgments, or visual claims.
- Eleven helper tests, sixteen anonymized behavioral cases, and README usage/validation instructions. The private source chat and account details are not bundled with the skill or test cases.

## TDD and automated checks

1. Wrote behavioral cases and helper tests before production implementation. The initial targeted run failed because `check_post.py` did not exist (`setUpClass` error, zero tests executed); this is the recorded red baseline, not a passing test run.
2. Implemented the helper; the initial ten tests passed. Added a UTF-8 error-handling test before the final repository suite.
3. `python3 -m unittest discover -s tests -v`: **50 tests passed, none skipped**, including all eleven new tests. Subcases cover the 700/701 boundary, independent title/body targets, no assumed platform limits, punctuation, emoji variation selectors and joiners, whitespace reflow, meaningful word spaces, omissions, duplicates, reordering, additional editor notes, invalid JSON/paths/arguments, and non-UTF-8 input.
4. Skill-creator `quick_validate.py skills/social-post-writer`: **Skill is valid**. The default Python lacked PyYAML and the default uv cache was outside writable roots, so the validator used the already-installed PyYAML from the local opensandbox-cli environment through a process-local import path. No dependencies or global configuration were changed.
5. Relative reference links resolve, no scaffold TODOs remain, and `git diff --check` passes. UI metadata uses the exact skill name in the default prompt and a short description within the documented length band.
6. SHA-256 baselines confirm all seven pre-existing modified files outside README are unchanged. README's existing music-curation edit was retained; only the new skill listing, usage examples, optional-mode explanation, and validation command were added.

## Behavioral exercises

Before the local-main commit, the exact staged snapshot was exported to an isolated temporary checkout and its full suite passed: **48 tests, none skipped**, including all eleven new helper tests. The earlier 50-test result above included pre-existing, uncommitted music-curation changes, which are intentionally excluded from this commit.

See [behavior-results.json](behavior-results.json) for prompts, generated example outputs, assessments, and CLI evidence. These are **primary-agent self-evaluations**, not independent agent runs or an automated model-quality benchmark.

- Fifteen cases were self-evaluated: interview-first, direct drafting, proofreading-only, fact-check-only, combined reviews, allegation ambiguity, rough voice, latest local file, protected shortening, impossible length, missing carousel input, unavailable metrics, unavailable rendering, preparation without publishing, and simulated submission state.
- Proofreading changed subject-verb agreement without erasing informal voice or launching research. Fact-checking used only supplied fictional notices, identified contradictions and left opinions alone; fact-check-only did not rewrite the post. Combined review kept language/factual notes outside public copy.
- The latest-file case used a real isolated temporary file and preserved all original text while appending one chosen emoji. The shortened caption retained both protected phrases and passed the real CLI at 51 non-whitespace Unicode code points against a limit of 60.
- One layout-only case was **partially exercised for text only**: source hash unchanged and supplied text arrays matched. Those identical arrays exercise the helper wiring, not independent DOM extraction, actual image completeness, phrase wrapping, or visibility. No rendered-card pass is claimed.
- Temporary exercises were isolated from the working tree; only the result record remains under `.planning/validation/`.

## Review and simplification

Reviewed the complete new helper, tests, skill instructions, references, metadata and README changes after adding more than 50 production-code lines. Checked unused variables, duplicate patterns, unnecessary abstractions, branch complexity, Unicode/empty-input handling, and claim boundaries. Removed an unused test fixture entry. Kept one small CLI with two focused checking functions and an input reader; no new dependencies, publishing adapter, framework, or mandatory external skill.

Proofreading/fact-checking remain independent opt-in modes in the entrypoint and UI prompt. Basic non-fabrication and attribution apply during ordinary drafting without implying that a fact-check was performed. The image instructions explicitly distinguish source-text parity from actual visual QA and defer to the user's full-text requirement over compression defaults.

## Scope and limits

- No live social account access, publication, or upload occurred; the publishing result exercise was explicitly simulated.
- No real image deck was rendered or visually qualified. The skill describes the workflow and tool prerequisites; actual image delivery must still undergo DOM extraction, geometry checks and visual inspection when requested.
- No live-web fact-check or current platform-limit verification was performed. Review exercises used fictional sources supplied in their prompts; platform guidance instructs future use to verify current requirements when needed.
- No independent model evaluation was performed. Behavioral results demonstrate this agent's interpretation of the instructions, not cross-model reliability.
- Created the installable skill in this repository. Did not install it globally, commit, or change unrelated skill files.
