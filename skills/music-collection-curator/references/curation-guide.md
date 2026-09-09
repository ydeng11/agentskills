# Curation judgment and deliverables

## Compare what the listener actually gains

Separate artist identity, work/composition, recording/performance, mix/edit, album program, release edition, and local file representation. A shared title establishes none of the later equivalences. A byte-identical file proves identical bytes; different file hashes can reflect tags or encoding rather than different music. For suspected duplicates, compare track order, credits, duration, versions, and available decoded-audio evidence. Never call different hashes different masterings without more evidence.

Build the balanced selection around significant original programs and convincing performances. Add compilations for non-album material, regional tracks, singles mixes, historical sequencing, or an unusually useful career overview. Avoid treating every compilation as disposable or every bonus track as essential. Explain why a live release captures a distinct ensemble, era, arrangement, improvisation, or document, rather than merely counting repeated song titles.

For reissues, compare the original program, bonus content, mix/mastering provenance, completeness, and artifacts such as clipping or missing tracks. A deluxe edition may cover an original program while using a different mix. Keep both when the distinction warrants it; otherwise disclose the tradeoff. Never assume a shorter edition is redundant when the longer edition's identity or quality is unknown. Favor Unresolved over unsupported dismissal.

Count actual tracks against a documented edition; a folder can be an incomplete download rather than a different release. Missing track numbers also prevent a claim of verified album sequencing. A useful partial album may be Keep with a prominent completion caveat, but cannot replace an intact edition. When decoding reports errors, do not use partial output hashes as equivalence evidence. Investigate read-only or mark the comparison unresolved; even matching full decoded audio and embedded checksums do not erase container errors or establish player compatibility.

Album-level copying keeps release integrity. If only one track justifies retaining a large set, disclose that cost instead of extracting tracks or claiming the set has no redundancy. For copies with proven equivalent musical content, choose one using completeness, provenance, file integrity, companions, and the user's format preferences. If these tie, use a stable source-path order and explain that the choice is organizational, not sonic.

## Worldwide and repertoire-specific checks

- Preserve original-script names alongside verified aliases/transliterations. Same-name artists, guest features, reattributed uploads, and inconsistent release credits require identity checks.
- Regional editions can contain exclusive songs, edits, translations, or language performances. Compare their actual contents; country, language, sales, and Western critical visibility are not quality rankings.
- Singles-led traditions, soundtracks, mixtapes, collaborative projects, archival releases, and non-Western catalogs need their own career context. A studio-album checklist may omit the artist's central work.
- Classical and other composed traditions: compare work, soloist, ensemble, conductor, recording date, venue, and interpretation. The same composition played by different performers or in different sessions is not a duplicate.
- Jazz and improvisational traditions: alternate takes and concerts may represent substantially different music; titles and themes alone do not establish redundancy.
- Bootlegs, posthumous sets, and suspiciously attributed releases need provenance checks. Lack of an official listing is insufficient proof of fraud or lack of musical value.

## Evidence and report

Write a readable Markdown report with:

1. Artist identity, collection goal, inspected coverage, and a brief recommended collection with approachable reasons.
2. One row per release: exact source folder, identity/type, decision, confidence, incremental value, evidence links, and destination when kept. For Redundant, name the Keep release(s) covering it and disclose omitted tracks, versions, sound/packaging differences, or explicitly say none established after the stated comparison.
3. Edition-family comparisons where needed. Distinguish facts established from files, published documentation, and curatorial opinion. Do not claim an exact physical pressing from generic online metadata.
4. Missing-release priorities with musical rationale and evidence; qualify “missing” as absent from the inspected folder. Distinguish an absent release from recordings already covered elsewhere.
5. Optional-listening suggestions, unresolved checks, research failures, and whether audio listening, decoded comparison, booklet inspection, or integrity testing was actually done. A copy checksum is not an audio-decode test.
6. Build outcome, if requested: destination, counts/bytes, verification status, source preservation, and any failures. Never disguise omitted or uncertain releases as safely disposable.

Explain technical evidence in ordinary language before using terms such as PCM or checksum: matching decoded sound samples establish audio equality, while matching file checksums establish an unchanged copy. For Optional guest releases, explain the musical or listening tradeoff relative to retained collaborations; featured billing alone is not a reason to exclude one.

Prefer direct artist/label pages for catalog facts. Streaming stores and databases can corroborate titles/tracklists but may misattribute artists or conflate editions. Describe the exact claim each citation supports; critical appraisal is judgment, not a fact established by a store listing. When sources disagree, report the conflict and choose the stronger evidence or leave the identity open.

## Selection manifest interface

The helper accepts UTF-8 JSON with this shape. Use absolute paths for `inventory` and `destination`; `source` is the exact immediate folder name from the generated inventory. Include one entry for **every** inventoried folder, including nonrelease/unknown candidates as Unresolved. Keep the generated inventory unchanged.

```json
{
  "version": 1,
  "inventory": "/work/.curation/inventory.json",
  "destination": "/music/Artist - Curated",
  "releases": [
    {
      "source": "Album",
      "decision": "Keep",
      "category": "Studio Albums",
      "reason": "Core original program; the other edition does not replace its mix.",
      "confidence": "high",
      "evidence": ["local: inventory tracklist", "https://artist.example/discography/album"]
    }
  ]
}
```

Allowed decisions: `Keep`, `Redundant`, `Optional`, `Unresolved`. Allowed confidence: `high`, `medium`, `low`. Allowed categories: `Studio Albums`, `Compilations`, `EPs & Singles`, `Live`, `Other`. Classification confidence describes confidence in the recommendation, with edition uncertainty explained in the reason/report.

A Redundant entry additionally requires `retained_releases`, a nonempty list of exact source names whose decisions are Keep, and `lost_content`, a nonempty explanation of known losses or the evidence supporting no loss. These fields document the agent's judgment; the helper validates structure and bytes, not musical equivalence or citation truth.

Inventory output contains `version`, absolute `source`, per-release `source`, relative `directories`, `files` (relative `path`, `bytes`, `sha256`, `audio`, optional `metadata` or `metadata_error`), `root_files`, and `limitations`. Recognized audio is probed with ffprobe when available; unrecognized files are still hashed/copied as companions, not declared inspected audio.

CLI writes JSON to stdout. Exit code 0 means inventory/dry-run success or a complete copy; 1 means an error or partial copy. Redirect inventory output only to a working directory outside the source. A dry-run performs full source and existing-destination checksum checks without creating directories. The helper reserves 1 MiB beyond required file bytes for reports; filesystem allocation overhead or concurrent disk use can still cause a reported partial run.

New files are staged inside the current `.curation/run-*/staging` directory, synced and checksummed, then published without replacement. On Windows publication uses non-replacing rename; on POSIX it uses a hard link followed by removal of the staging name. POSIX destinations must support hard links, with staging and release folders on the same filesystem; unsupported filesystems fail explicitly instead of falling back to an overwrite-prone operation. Abandoned staging files from abrupt termination remain in their old run directories and consume space, but are never mistaken for completed music or automatically deleted. A retry starts new staging and verifies any already published files. Final-path checksum conflicts from older, unstaged helper versions still require manual inspection.

## Behavioral evaluation

Use realistic local evidence and supplied or independently checked sources. An LLM judge should assess decisions rather than merely match headings. The repository's synthetic cases in `tests/fixtures/music_collection_cases.json` exercise distinctions a single artist cannot cover. When delegated judging is authorized, give the judge the request, skill, raw inventory/evidence, report, manifest, and verification artifacts; let it inspect sources without supplying an expected verdict. Require Pass, Revise, or Fail with concrete findings. Fix supported failures, rerun affected checks, and report unresolved findings after at most three rounds. Mechanical checks cannot certify musical taste or global coverage.
