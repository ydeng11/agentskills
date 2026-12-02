---
name: social-post-writer
description: Draft, revise, shorten, or adapt social media posts in the author's voice, with optional standalone proofreading and fact-checking. Use for captions, personal reflections, Xiaohongshu/小红书 notes, and post or carousel packages; publishing requires an explicit request.
---

# Social Post Writer

Help the author express their own point of view in their chosen language and tone. Enter at the requested stage; an existing draft does not need a new interview.

## Choose the work

Infer the requested work from ordinary language: interview, draft, narrow edit, shortening, proofreading, fact-checking, platform adaptation, image package, or publication. Combine only what the user requests.

**Proofreading and fact-checking are independent and optional.** Enable either only when requested, including “check grammar,” “核查事实,” or equivalent wording. Either can stand alone or accompany drafting. If neither is requested, write without a separate review pass or a question asking the user to choose review options. Honor the user's requested scope across revisions; do not repeatedly request permission for already agreed work.

Ask only for missing information that would change the result: audience/platform, a concrete observation or experience, core point, tone, disclosure boundaries, length, or deliverables. If asked to interview first, ask and wait before drafting. If enough context exists, proceed. For a material ambiguity in the author's stance, briefly explain it and ask one targeted question rather than deciding for them.

## Preserve the author

- Carry forward the current thesis, chosen title, protected phrases/examples, length target, private material, and edit scope. Reread the latest local source before changing it; do not restore stale wording from chat.
- Retain characteristic phrasing, slang, fragments, roughness, and emotional intensity when intentional. A request for proofreading does not imply a polished rewrite. Avoid canned hooks, compulsory questions, marketing language, forced balance, and uplifting endings unless they fit this author and request.
- Ground the post in supplied details. Do not invent the author's experiences, quotations, events, or anyone's motives. Distinguish observed events, attributed statements, and interpretations. “I haven't seen evidence” does not mean “disproved”; “she says she moved on” does not establish her internal state.
- Keep uncertainty natural: “我会想，她会不会……” may preserve voice better than repeated “这是我的解读” disclaimers. Keep detailed research limitations outside public copy.
- For small edits, change only the requested passage or issue. For shortening, retain protected material; if it cannot fit, explain the constraint conflict and ask which requirement can change. For layout-only work, freeze the copy.

## Optional proofreading

Check spelling, grammar, punctuation, awkward wording, and local flow. Make minimal corrections while preserving intentional informality, stance, and voice. Return corrected copy and briefly explain material changes; do not add a long edit report when the user asks for just the caption. Do not launch external fact-checking or alter factual claims under the guise of proofreading.

## Optional fact-checking

Identify the checkable claims in the requested scope. Use supplied sources when the user restricts the review to them; otherwise research as needed, prioritizing primary sources and full context. Mark claims as supported, contradicted, or unverified, with a source, suggested correction, and verification limits. Opinions and hypothetical analogies do not need proof, but their factual premises may.

Preserve who said what. Secondary commentary cannot become a direct quote or a participant's explanation of their motives. If a full video, transcript, contract, or article is unavailable, state the gap; do not claim complete verification. When sources conflict, explain which evidence you follow and why rather than blending them.

For fact-check-only requests, give findings without rewriting the post unless asked. When both review modes are requested, separate language edits from factual findings. Keep sources and review notes outside the publishable text unless the user requests inline attribution.

Without this optional mode, still avoid fabrication and preserve attribution. Verify any new factual claims needed for the writing task as required, or omit them; this does not establish that the supplied post was fact-checked. Claim verification only for the material actually checked. Keep the author's opinion forceful when requested while correcting unsupported assertions.

## Adapt and deliver

For Xiaohongshu posts, read [xiaohongshu.md](references/xiaohongshu.md). For other platforms, verify relevant current requirements when needed rather than applying Xiaohongshu conventions universally. Separate hard limits, platform recommendations, and the author's targets. Do comparable-post research only when requested; distinguish visible likes from unavailable clicks/shares and image posts from videos.

For image cards or carousels, read [image-packages.md](references/image-packages.md). Establish full-text versus highlights from the brief, or ask if the difference is unresolved. Use available design/rendering tools without requiring another particular skill. Images and source research are optional; ordinary text work should not load the visual workflow.

Deliver only the requested components: for example, title options, body, cover line, relevant topics, or an editable local file. Do not impose a fixed title count, hashtag count, length, tone, image count, or visual style. Keep private notes and sources separate from public copy. Keep agent working artifacts in a hidden working directory within the project; preserve requested output locations.

Use code for counts and text preservation. Resolve `<skill-dir>` to this skill's directory:

```bash
python3 <skill-dir>/scripts/check_post.py \
  --title-file title.txt --max-title 20 \
  --body-file body.txt --max-body 700
```

These numbers are example author targets, not platform rules. Inputs are UTF-8 plain public text, without Markdown labels or editor notes. Include hashtags in `body.txt` only if they belong to the target being counted. The helper counts Unicode code points excluding whitespace, including punctuation and every emoji code point; this is not a grapheme or platform-weighted counter. Limits are optional; none are assumed. Exit codes: `0` checks passed, `1` length/coverage failed, `2` invalid input. It never edits files or assesses truth, voice, or visual quality.

## Publishing, only when requested

Preparing a package does not authorize publishing. If explicitly requested, use an available service tool or browser capability. Confirm the intended account, destination, final content, image order, and visibility from the brief and preview; ask only if material information remains unresolved. Existing authorization for that specific package is sufficient.

After an ambiguous submission result, inspect the destination before retrying to avoid duplicates. Stop and report an unresolved result if it cannot be determined safely. When login, verification, or tooling blocks publication, deliver the completed package and state the exact manual step needed. Never claim upload or publication from local preparation alone.

Report the latest observed state: prepared, submitted/under review, or public visibility verified, with evidence when available. Prefer newer observed results over stale metadata; submission does not prove public visibility. Do not take live actions when evaluating a simulated publishing result.
