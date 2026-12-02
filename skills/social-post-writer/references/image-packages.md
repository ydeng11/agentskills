# Image packages and full-text carousels

Use only when images are requested. Text-only drafting and optional reviews do not require this workflow.

## Agree the content boundary

- **Highlights:** selected points accompany the caption. Describe the cards as highlights; do not claim they contain the full post.
- **Full text:** every agreed public segment appears in order, including punctuation and emoji. Determine whether the title, cover line, and topics belong in the images too. Exclude private notes and research records unless explicitly intended for publication.

Infer the mode from a clear request; ask once if the distinction remains material and unresolved. Do not silently choose highlights when the user asks for all the text. Freeze the latest approved copy for layout-only changes and record a source hash. Reread and refreeze after an authorized copy edit, then regenerate dependent outputs.

Honor supplied photos, requested sourcing, or text-only cards. Ask about image provenance only when unresolved and consequential, and retain the answer across revisions. Never fabricate an event screenshot as evidence. Preserve useful resolution and aspect ratio, avoid covering faces or meaningful captions, and keep provenance outside public copy unless visible credit is requested or required.

## Lay out and render

Use available rendering/design tools that fit the chosen style. Another installed visual skill may help, but this skill has no mandatory dependency on one. If its default advice is to compress text, the author's explicit full-text requirement takes precedence.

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

Derive the caption, image text, topic list, manifest, and any upload instructions from the same current source. Deliver the requested editable files, ordered image set, and preview; an archive is optional. Keep checks and working notes in a hidden working directory, and keep sources/editorial notes out of upload text and images.

Record checks actually performed and unresolved failures. If rendering is unavailable, provide useful copy or editable layout source while clearly naming the missing rendered images; do not claim visual QA or an upload-ready image package. Publication follows the explicit-request boundary in `SKILL.md`; never infer it from a request to prepare images.
