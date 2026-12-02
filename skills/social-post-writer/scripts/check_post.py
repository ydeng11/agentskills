#!/usr/bin/env python3
"""Check explicit length targets and ordered text preservation, without editing files."""

import argparse
import json
from pathlib import Path


def count_characters(text):
    """Count Unicode code points except whitespace, including punctuation and emoji."""
    return sum(not character.isspace() for character in text)


def compare_segments(source, rendered):
    """Compare logical segments, collapsing whitespace runs but preserving word spaces."""
    errors = []
    if len(source) != len(rendered):
        errors.append(f"segment count differs: source={len(source)}, rendered={len(rendered)}")
    for index, (expected, actual) in enumerate(zip(source, rendered), start=1):
        if " ".join(expected.split()) != " ".join(actual.split()):
            errors.append(f"segment {index} differs")
    return errors


def read_segments(path):
    segments = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(segments, list) or not segments:
        raise ValueError(f"{path}: expected a non-empty JSON array of text segments")
    if any(not isinstance(text, str) or not text.strip() for text in segments):
        raise ValueError(f"{path}: segments must be non-empty strings")
    return segments


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--title-file", type=Path, help="UTF-8 plain title, without labels")
    parser.add_argument("--body-file", type=Path, help="UTF-8 public body, without editor notes")
    parser.add_argument("--max-title", type=int, help="author's explicit title code-point limit")
    parser.add_argument("--max-body", type=int, help="author's explicit body code-point limit")
    parser.add_argument("--source-segments", type=Path, help="frozen public text segments as JSON")
    parser.add_argument("--rendered-segments", type=Path, help="matching ordered DOM text as JSON")
    args = parser.parse_args()

    if not (args.title_file or args.body_file or args.source_segments or args.rendered_segments):
        parser.error("provide title/body files or both segment files")
    if bool(args.source_segments) != bool(args.rendered_segments):
        parser.error("--source-segments and --rendered-segments must be provided together")
    for label in ("title", "body"):
        limit = getattr(args, f"max_{label}")
        if limit is not None:
            if limit < 0:
                parser.error(f"--max-{label} must be non-negative")
            if getattr(args, f"{label}_file") is None:
                parser.error(f"--max-{label} requires --{label}-file")

    report = {
        "ok": True,
        "counting_convention": "Unicode code points excluding whitespace; punctuation, emoji "
                               "variation selectors and zero-width joiners count separately; "
                               "not a platform-specific or grapheme counter",
        "counts": {},
        "errors": [],
    }
    try:
        for label in ("title", "body"):
            path = getattr(args, f"{label}_file")
            if path is None:
                continue
            text = path.read_text(encoding="utf-8")
            if not text.strip():
                raise ValueError(f"{path}: {label} must not be empty")
            count = count_characters(text)
            report["counts"][label] = count
            limit = getattr(args, f"max_{label}")
            if limit is not None and count > limit:
                report["errors"].append(f"{label} length {count} exceeds limit {limit}")
        if args.source_segments:
            source = read_segments(args.source_segments)
            rendered = read_segments(args.rendered_segments)
            errors = compare_segments(source, rendered)
            report["coverage"] = {
                "matches": not errors,
                "source_segments": len(source),
                "rendered_segments": len(rendered),
                "normalization": "strip edges and collapse whitespace runs to one space per segment",
            }
            report["errors"].extend(errors)
    except (OSError, UnicodeError, ValueError) as error:
        parser.error(str(error))

    report["ok"] = not report["errors"]
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
