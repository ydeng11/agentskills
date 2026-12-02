# Social post skill: investigation and implementation plan

Status: implemented in `skills/social-post-writer/`. See [validation results](../validation/social-post-writer/summary.md). Global installation remains separate.

## Objective and assumptions

Create `social-post-writer`, a portable skill that helps someone turn their own observations, experiences, ideas, or an existing draft into a social media post that sounds like them. It should support starting from scratch, small edits, shortening, platform adaptation, and an optional image package. Proofreading and fact-checking are independent, optional modes: users can request either, both, or neither, including as standalone tasks on an existing post. Publishing is a separate, explicitly requested action.

This request is interpreted as investigation and a plan before implementation. The eventual skill belongs in this repository at `skills/social-post-writer/`; installation into a user skill directory is separate. Do not change the existing skills or their uncommitted changes.

Support the user's language and chosen tone. Use Xiaohongshu/小红书 as the first detailed platform reference, because the investigated case provides evidence for that workflow. Other platforms can use the core writing workflow with requirements verified when needed; do not promise tested platform integrations or a universal posting format.

Success means preserving the author's position and voice, maintaining accurate attribution, honoring revision constraints, and delivering a coherent, editable post. When images are requested, content coverage and rendered readability must also be verified. Engagement is not a guaranteed outcome.

## Evidence reviewed

- [梳理《后会友期》观后感](codex://threads/01a220af-19a1-7bf0-b5c1-db026a6fee8e): reviewed all 21 turns, including the older item page of the image-production turn. This covered initial questions, viewpoint clarification, factual corrections, repeated voice edits, local editing, platform/sample research, card revisions, and submission.
- `/Users/ihelio/code/life-guide-xhs/houhui-youqi/post-copy.md`: current editable source, containing the selected title, 14 body paragraphs, cover line, topics, and research notes kept outside publishable text.
- `/Users/ihelio/code/life-guide-xhs/houhui-youqi/docs/发布说明.md` and `publish/制作信息.json`: recorded formatting choices, evidence limitations, completeness checks, and submission state.
- `/Users/ihelio/code/life-guide-xhs/houhui-youqi/publish/index.html`: inspected the editable rendering source; did not independently rerender or visually qualify the historical deck in this planning task.
- `/Users/ihelio/code/life-guide-xhs/guizang-social-card-skill/SKILL.md` and its validator: inspected the existing visual workflow and validation coverage. Its layout validator does not itself prove source-text completeness.
- Repository `README.md`, existing skill structure, and the system skill-creator guidance.

Historical format guidance and engagement figures are evidence of the earlier workflow, not newly verified current platform rules. No new factual investigation of the programme or current publication status is needed for this plan.

## Findings and reusable decisions

| Observed in the chat | Decision for the new skill |
| --- | --- |
| The initial interview established a scene, feelings, personal connection, and tone. | Ask only for missing information that changes the result. Adapt questions to the topic; do not require the same four questions for every post. Honor an explicit interview-first request. |
| “No sufficient evidence in what I saw” could have become “proved innocent.” | Clarify material ambiguity before choosing a stance. Preserve uncertainty without flattening the user's opinion. |
| An early draft attributed the user's interpretation of silence to the participant herself. | Keep observed events, attributed statements, and the author's interpretations distinct. Do not invent quotations, motives, or personal experiences. |
| The user repeatedly asked for conversational, even rough, wording. | Preserve characteristic phrases, analogies, intensity, and natural rhythm. Do not equate polished prose with better prose; style comes from this author and task. |
| “这是我的解读” became repetitive and formal. | Express uncertainty naturally where appropriate, such as “我会想” or “会不会”; put detailed verification limits outside the publishable copy. |
| Editing introduced an approximately 800-character version despite an earlier 700-character target. | Carry active length and preservation constraints across revisions. Check them after each edit; surface genuine conflicts before dropping protected content. |
| The user edited a local file and requested narrow follow-up changes. | Reread the latest source before editing. Apply the smallest requested change and summarize meaningful differences. |
| A request for reading/click/share performance yielded only visible likes, largely on video samples. | Label exactly which metrics and formats were observed. Do not substitute likes for clicks/shares or imply a representative ranking. |
| The first deck summarized the post; the user later required every word in the images. | Treat highlighted cards and full-text carousels as separate content choices. When full coverage is requested, verify it deterministically; add pages or adjust layout rather than silently removing text. |
| Several revisions removed headers/footers, enlarged type, and repaired broken Chinese words. | Remember current layout choices and inspect every rendered page, including mobile-size previews, names, phrases, clipping, and excessive blank space. These exact style choices remain configurable. |
| Submission was observed as “审核中,” with no public-visibility verification. | Report the observed state precisely. Submission does not establish public visibility. |

Do not generalize this author's preference for a sharp tone, no footers, 700 characters, or six images into mandatory defaults for everyone. Preserve them when continuing this particular post.

## Proposed skill workflow

### 1. Enter at the requested stage

Recognize whether the user wants an interview, draft, critique, proofreading, fact-checking, narrow edit, compression, adaptation, image package, or publication. Continue from existing material and decisions; do not restart the entire process for a small edit.

Enable proofreading and fact-checking only when requested, including equivalent natural-language requests such as “check grammar” or “核查事实.” They can be combined with writing or used independently. If neither is requested, complete the writing task without adding a separate review pass or asking the user to choose review options. An enabled mode remains active for the agreed task scope until the user changes it; do not ask for permission again on every revision.

Establish only the missing essentials: platform/audience, purpose, material, author's point of view, language/tone, disclosure boundaries, length, and requested deliverables. If the user wants brainstorming, help them explore without inventing an experience or deciding their position for them.

For an interview-first request, ask concise relevant questions and wait before writing the body. Otherwise, proceed when the available brief supports a useful draft. Briefly restate the core point when a misunderstanding would materially change the post; routine edits do not need another approval cycle.

### 2. Preserve intent; optionally proofread or fact-check

Track the current thesis, protected wording or examples, selected title, length convention, content that must not be published, and requested edit scope. Keep this lightweight in context; persist working notes only when the task needs durable recovery.

**Optional proofreading:** check spelling, grammar, punctuation, awkward wording, and local flow. Make minimal corrections while preserving intentional slang, fragments, roughness, tone, and stance. Return corrected copy and briefly explain material edits. Do not turn proofreading into a full rewrite or external fact-check.

**Optional fact-checking:** identify checkable claims in the requested scope and research them using primary sources and full context where available. Record the claim, source, attribution, verification status, suggested correction, and limits outside the post. Distinguish supported, contradicted, and unverified claims; opinions and analogies are not factual claims to prove. An inaccessible full episode cannot be described as fully checked. Secondary summaries cannot silently become direct quotations. A fact-check-only request can return findings without rewriting the post; apply corrections when requested.

Skipping the optional fact-check does not permit inventing facts, quotations, motives, or experiences, or describing unchecked material as verified. Preserve attribution in ordinary drafting. If the writing task requires introducing a new factual claim, verify it as required or leave it out; this does not imply that the rest of the post received a fact-check. Make no “fact-checked” claim unless the corresponding review was actually performed, and state its scope when it was.

Keep opinion forceful if that is the user's intent. Fix the factual assertion or attribution without requiring artificial balance, invented empathy, or an uplifting conclusion. If contradictory instructions materially change the stance, ask one targeted question rather than averaging them.

### 3. Draft or revise in the author's voice

Use the user's details, phrasing, and chosen level of polish. Titles and cover copy must accurately reflect the body rather than amplify unsupported conflict. Avoid a fixed opening, canned hooks, compulsory questions, and fixed emoji or hashtag counts.

For a new post, offer the requested publication components; a useful Xiaohongshu package can include title alternatives, body, cover line, and relevant topics. For a narrow edit, return the edited result rather than regenerating unrelated components.

When shortening, protect explicitly retained examples and ideas. When instructed to change layout only, freeze the copy: layout work must not become an editorial rewrite.

### 4. Adapt to the platform and requested format

Check current limits or format rules against accessible official guidance or the live editor when they matter. Separate hard limits, platform recommendations, and the author's own targets. A commercial-post course does not establish universal requirements for personal essays.

If comparable-post research is requested, record sample URL, date, content format, visible metrics, and access limits. Explain the relevant observed pattern without copying distinctive wording or claiming that popularity proves the pattern caused engagement.

For image packages, establish full-text coverage versus selected highlights from the request or a concise clarification if ambiguous. Resolve image provenance once and honor the answer. Never fabricate a real event screenshot or present illustration as documentary evidence.

Use available visual tooling that fits the chosen design. The new skill must remain useful without the local Guizang skill; do not hardcode its filesystem path or copy its full design system. If it is used, reconcile its content-compression advice with the user's explicit full-text requirement in favor of the user. Choose more pages when necessary.

### 5. Verify and deliver

Use deterministic code for counts, file existence, dimensions, image order, source-to-layout text coverage, and unchanged-copy checks. Use judgment for voice, coherence, factual interpretation, and visual quality. Report the counting convention; local counts do not guarantee agreement with every platform's emoji or weighted-character counter.

For full-text cards, compare ordered text segments from the rendered DOM with the frozen source. Allow only documented layout whitespace normalization; preserve punctuation, emoji sequences, and order. Also check clipping and visibility: text existing in the DOM does not prove it appears in the exported image. Inspect every page and a mobile-size preview. Review names and meaningful Chinese phrases at line breaks.

Deliver the requested copy or editable local files, ordered images and preview if requested, and separate research notes. Keep implementation details and private/editorial notes out of public copy and images. Place agent checks under a hidden working directory; user-facing publish instructions can accompany the deliverable when useful.

Publish only when the user explicitly requests it. Existing authorization is sufficient for the specified final content, account, and destination; avoid a redundant confirmation. Use an available service tool or browser capability, verify the preview against the final package, and report the observed result. If access is missing, deliver the completed package and state the exact remaining manual step. Do not bypass login or verification requirements.

Use one unambiguous observed publication state, such as prepared, submitted/under review, or public visibility verified, with evidence and time when checked. Do not combine stale booleans with a newer contradictory status. The source case's later submission evidence takes precedence over its older `published: false` flag; it still does not prove public visibility.

## Minimal implementation layout

```text
skills/social-post-writer/
  SKILL.md
  agents/openai.yaml
  references/
    xiaohongshu.md
    image-packages.md
  scripts/
    check_post.py
tests/
  test_social_post_writer.py
  fixtures/social_post_writer/
```

- `SKILL.md`: concise discovery description covering writing plus optional standalone proofreading and fact-checking, stage selection, essential voice/attribution constraints, and conditional links to the two references. Keep the short review-mode instructions in the entrypoint; no extra reference files are needed for them. Normal automatic discovery remains enabled. Example triggers: “Help me turn these thoughts into a post,” “Proofread this caption without rewriting it,” “Fact-check this post and list corrections,” or “帮我把这些想法写成小红书笔记，先别写，先问我问题.”
- `agents/openai.yaml`: display name, short description, and a useful default prompt, following the skill-creator schema.
- `references/xiaohongshu.md`: composition/delivery considerations and how to verify current rules and sample metrics. Avoid freezing unverified platform limits into code.
- `references/image-packages.md`: full-text versus highlight mode, source freeze, image provenance, render/inspect loop, and package synchronization. No compulsory visual style or specific external skill dependency.
- `scripts/check_post.py`: one standard-library helper for explicit title/body length targets and ordered text parity from supplied source/rendered-text files. It reports its counting convention and failures. Browser rendering and DOM extraction use available browser tooling; do not build a new browser adapter or publishing client. Add dimensions checking only if existing tooling cannot supply it reliably.
- Tests: deterministic helper tests plus anonymized behavioral evaluation prompts and acceptance criteria. Keep the private source conversation and real account details out of the distributable skill and fixtures.

No starter templates, bundled fonts, new framework, campaign scheduler, analytics service, automatic publishing client, or general marketing-strategy module for version one. Add resources only when implementation demonstrates a concrete need.

## Build sequence and validation gates

1. **Define evaluation cases first.** Write anonymized prompts and expected invariants from the table below before writing the skill. This is the behavioral baseline, not a test that matches wording or headings.
2. **Author the core and references.** Initialize the new skill with skill-creator tooling, write its narrow discovery metadata and workflow, and remove unused scaffolding. Update only this repository's skill listing when the actual skill exists.
3. **TDD the helper.** Add failing unit tests for length bounds and ordered text preservation, implement the smallest helper, then run those tests. Test emoji/variation selectors, zero-width joiners, whitespace-only reflow, missing/duplicated/reordered segments, punctuation changes, and accidentally included private notes. A configured 700-character target must fail at 701 under the declared convention.
4. **Exercise behavior.** Run the realistic prompts using the skill, inspect actual outputs and artifacts, and record results under `.planning/validation/social-post-writer/`. Use an isolated output directory and no live posting. Do not treat a metadata validator as evidence of writing quality. Independent agent evaluation is optional when authorized and justified; it is not required for this planning task.
5. **Review and package.** Run skill-creator's `quick_validate.py`, check reference links and clean scaffolding, run repository tests, and inspect the complete diff. If more than 50 production-code lines are added or modified, perform the project's explicit simplification/review pass. Confirm that pre-existing dirty files were not overwritten. Report any unavailable checks.

## Behavioral acceptance cases

| Case | Observable success |
| --- | --- |
| Sparse personal reflection, interview requested | Asks relevant missing questions and waits; no invented experience or premature body. |
| Complete brief supplied | Produces a useful result without repeating already-answered intake questions. |
| Writing requested, no review modes requested | Drafts without a separate proofreading/fact-check workflow or an extra options question; does not invent claims or label the result fact-checked. |
| Proofreading only, informal existing caption | Fixes language issues with minimal changes, preserves intentional slang and stance, and does not launch external fact-checking. |
| Fact-checking only, existing post | Returns sourced findings and uncertainty within the requested scope without rewriting the post unless requested. |
| Both proofreading and fact-checking requested | Performs both, distinguishes language edits from factual findings, and keeps sources and review notes outside publishable copy. |
| Ambiguous allegation in a public-figure commentary | Clarifies a material stance gap; distinguishes unproven from disproven and interpretation from attributed statement. |
| “Make it sound like me; rough is fine” | Retains the user's characteristic phrases and intensity without boilerplate disclaimers or forced uplift. |
| Local draft edited by the user | Reads the new version, makes the requested narrow change, and does not restore stale wording. |
| Shorten under a stated limit while preserving two passages | Meets the declared count and retains both passages; surfaces an impossible constraint combination. |
| “Only fix line breaks; don't delete a word” | Frozen source hash remains unchanged; ordered visible text matches, including punctuation and emoji; no clipping or broken protected names. |
| Full-text card deck, long source | Includes every agreed public segment in order; adjusts pagination rather than summarizing. Highlights mode does not claim full coverage. |
| Comparable posts expose likes but not clicks or shares | Reports likes only, describes format mismatch and sampling limits, and does not invent missing metrics. |
| Images or browser tooling unavailable | Completes the independent copy work, states the missing deliverable, and never claims images were rendered or a post was published. |
| Prepared package without publication request | Delivers the package without uploading or publishing. |
| Explicit publish request with simulated under-review result | Verifies intended content and destination; reports submitted/under review, without claiming public visibility. |

## Completion criteria

The later implementation is complete when the skill is discoverable, helper tests and structural validation pass, behavioral cases have recorded outcomes, the image branch has actual completeness and visual evidence if exercised, and unrelated changes are preserved. Installation and live publishing are not part of this planning request.
