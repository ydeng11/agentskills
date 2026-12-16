# Image packages and full-text carousels

Use only when images are requested. Text-only drafting and optional reviews do not require this workflow.

## Agree the content boundary

- **Highlights:** selected points accompany the caption. Describe the cards as highlights; do not claim they contain the full post.
- **Full text:** every agreed public segment appears in order, including punctuation and emoji. Determine whether the title, cover line, and topics belong in the images too. Exclude private notes and research records unless explicitly intended for publication.
- **Split:** the cards and the caption carry different parts of one post, and nothing appears in both. This is the default for a guide or how-to: the procedure goes on the cards, and the why, the choices, a calendar or timeline, and any follow-up the author promised go in the caption. Run the coverage check on the card segments only.

Write the full post first, and settle its wording with the author before the final layout; choosing a template is not approval of the copy.

Keep that wording in one plain copy file the author can edit, such as `copy.md`. It holds the title, then one block per card (an optional heading, the body, and the photo file), then the caption-only lines and topics. If the author already has a format, such as a notes file with their own block labels, use theirs, labels included. Open questions go inline as `{{问：…}}` (see “Draw out details, stories, and feelings” in `SKILL.md`). Cards and caption are both generated from this file, so never send the author into layout source to change wording. When the file changes, regenerate cards and caption in the same pass and report what changed; don't ask first.

In a set that tells a story or argues a point, most cards need no heading; the cover always has one. Add a heading of your own only where the story turns, usually on one or two cards in a set of six. Headings the author wrote stay, whatever the count. A full-sentence heading is fine. Derive highlight cards from that text. Read the card text alone, in order: it should still follow one thread, with each card picking up from the last. Use complete sentences in card bodies. A card title should say something specific to this post, not label a topic or chop a phrase with a comma for effect. If a card has only a generic verdict to show, let the photo stand with a short caption or merge the card.

Reference cards, the kind people save to follow later (a how-to, a checklist, a schedule), are built the other way:

- Number the sections, two or three to a card, and give each a heading that names the step and what it buys, such as 「五、打杈（影响结果量）」. Take the payoff from the author's notes, such as a rule or a number they gave, and never invent a benefit.
- Steps are numbered fragments, not full sentences: 「长到 3cm 就抹掉，越早越好」.
- Give each section one picture beside its steps: the author's photo of that step, or a simple diagram drawn for it, such as a pot in cross-section. A diagram is not a photo and needs no caption saying so.
- The cover sums up the whole at a glance: the promise in large type, plus a short block of key facts or a difficulty rating.
- Keep one template, with the same colors, heading style and picture position, on every card.

Infer the mode from a clear request; ask once if the distinction remains material and unresolved. Do not silently choose highlights when the user asks for all the text. Freeze the latest approved copy for layout-only changes and record a source hash. Reread and refreeze after an authorized copy edit, then regenerate dependent outputs.

Honor supplied photos, requested sourcing, or text-only cards. Ask about image provenance only when unresolved and consequential, and retain the answer across revisions. When the author has no photo of something, offer to say so in the text before sourcing one, and keep any such admission they already wrote. A photo must show what its card's text describes. When none of the author's photos fits a card, don't borrow one from another meal, place, or day, even with an honest caption: make the card text-only, merge it with a neighbor, or keep the admission. Never fabricate an event screenshot as evidence. Preserve useful resolution and aspect ratio, avoid covering faces or meaningful captions, and keep provenance outside public copy unless visible credit is requested or required.

## Lay out and render

When the post already has a visual style, such as a published set or an earlier render, keep its colors, fonts, and layout unless the author asks for a change. Use available rendering/design tools that fit the chosen style. Another installed visual skill may help, but this skill has no mandatory dependency on one. If its default advice is to compress text, the author's explicit full-text requirement takes precedence.

Lay out each card's text in normal flow, for example as a column where the photo takes whatever height is left, not at fixed pixel offsets. Then longer text pushes the photo aside instead of running into it. Expect the author's edits to lengthen the text, and try the layout with a quarter more text before calling it done.

After every render, check the geometry with code; a check that only looks for text past the card edge misses most failures. Every text box must sit inside the card and must not overlap another text box or a photo. The one exception is a cover headline set on its photo: keep it off the photo's subject. Flag any card with more than about 15% empty area, counting a blank column beside a short list as well as blank height. Run `check_post.py` on the rendered segments so that a leftover placeholder such as `{emoji:捂脸}` fails before export.

Plan page breaks around ideas, preserving the argument across cards. Add pages or rebalance type and spacing before dropping text. Fix an abrupt transition editorially only when copy edits are authorized. In layout-only mode, change composition rather than wording. Retain requested choices such as no headers or footers; do not introduce branding, page numbers, or citations by habit.

Export ordered images, an overall preview, and editable source if requested. Check actual file existence, dimensions, and order with code. Inspect every rendered page and a phone-size preview for clipping, hidden text, readable size, excessive blank space, and natural line breaks. Keep names and important Chinese phrases together when feasible; do not solve overflow by shrinking everything into unreadable type.

## Check full-text coverage

Use a frozen source array and an independently extracted rendered-text array of matching logical segments, usually one per paragraph. Include title, cover line, and topics if they are in the agreed public image content. Use stable segment IDs in the layout. If a paragraph spans cards, concatenate its fragments in reading order into the original logical segment without adding or removing text. Do not build the rendered array by copying the source array.

Read rendered DOM `textContent` for the content elements after layout/fonts settle. Collect only intended publication elements, excluding template labels and duplicated preview elements. Check unexpected text too, so private notes or duplicate segments cannot hide outside the selected elements. Do not insert manual line-break characters inside words to control wrapping; use CSS or spans and preserve the source's semantic spaces. Reading `textContent` avoids mistaking visual wrapping for textual newlines.

Save the two UTF-8 JSON arrays, then run:

```bash
python3 <skill-dir>/scripts/check_post.py \
  --source-segments source-segments.json \
  --rendered-segments rendered-segments.json
```

Each input must be a non-empty array of non-empty strings. The comparison strips segment edges and collapses whitespace runs to one space within each segment. It preserves word spaces, punctuation, case, Unicode form, emoji variation selectors, and zero-width joiners. It does not ignore all whitespace: `a part` and `apart` must differ. A changed segment boundary fails even if concatenated text happens to match; reassemble fragments into the original logical segments first. A mismatch reports segment numbers/counts, without echoing potentially private text.

This proves text parity only against the supplied source and extraction. It cannot prove that the source contains the entire agreed post, that the extraction is honest, or that DOM text is visible in the image. Check the source boundary, inspect actual renders, and use available geometry/overflow checks separately. Compare the frozen source hash after layout-only work to catch unintended edits to the canonical file. Do not call a layout-only validator proof of full-text coverage or factual accuracy.

## Deliver and synchronize

Derive the caption, image text, topic list, manifest, and any upload instructions from the same current copy file. Deliver the requested editable files, ordered image set, and preview; an archive is optional. Keep checks and working notes in a hidden working directory, and keep sources/editorial notes out of upload text and images.

Record checks actually performed and unresolved failures. If rendering is unavailable, provide useful copy or editable layout source while clearly naming the missing rendered images; do not claim visual QA or an upload-ready image package. Publication follows the explicit-request boundary in `SKILL.md`; never infer it from a request to prepare images.
