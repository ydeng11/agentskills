#!/usr/bin/env python3
"""Inventory music and copy a reviewed selection; never decide musical value."""

import argparse
import hashlib
from html import escape
import json
import os
import re
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import uuid


AUDIO = {".flac", ".mp3", ".m4a", ".aac", ".alac", ".wav", ".aif", ".aiff",
         ".ogg", ".opus", ".wma", ".ape", ".wv", ".dsf", ".dff", ".mka"}
CATEGORIES = {"Studio Albums", "Compilations", "EPs & Singles", "Live", "Other"}
DECISIONS = {"Keep", "Remove", "Unresolved"}


class CurationError(ValueError):
    pass


def safe_path(value):
    path = Path(os.path.abspath(Path(value).expanduser()))
    for component in [*reversed(path.parents), path]:
        if component.is_symlink():
            raise CurationError(f"Symlink traversal refused: {component}")
    return path


def digest(path):
    safe_path(path)
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def tree(root):
    """Return regular files and directories; fail on links and special files."""
    safe_path(root)
    files, directories = [], []

    def raise_walk_error(error):
        raise error

    for parent, dirs, names in os.walk(root, followlinks=False, onerror=raise_walk_error):
        for name in sorted(dirs + names):
            path = Path(parent) / name
            mode = path.lstat().st_mode
            if stat.S_ISLNK(mode):
                raise CurationError(f"Symlink traversal refused: {path}")
            if stat.S_ISDIR(mode):
                directories.append(path.relative_to(root).as_posix())
            elif stat.S_ISREG(mode):
                files.append(path)
            else:
                raise CurationError(f"Unsupported special file: {path}")
    return sorted(files), sorted(directories)


def file_record(path, root):
    return {"path": path.relative_to(root).as_posix(), "bytes": path.stat().st_size,
            "sha256": digest(path), "audio": path.suffix.lower() in AUDIO}


def inventory(source, probe=True):
    source = safe_path(source)
    if not source.is_dir():
        raise CurationError(f"Source is not a directory: {source}")
    files, directories = tree(source)
    releases = {name: {"source": name, "directories": [], "files": []}
                for name in directories if "/" not in name}
    for name in directories:
        if "/" in name:
            first, relative = name.split("/", 1)
            releases[first]["directories"].append(relative)
    result = {"version": 1, "source": str(source), "releases": [],
              "root_files": [], "limitations": []}
    executable = shutil.which("ffprobe") if probe else None
    if not executable:
        result["limitations"].append("Audio tags not inspected: ffprobe unavailable or disabled.")
    for path in files:
        relative = path.relative_to(source)
        root_file = len(relative.parts) == 1
        record = file_record(path, source if root_file else source / relative.parts[0])
        if record["audio"] and executable:
            try:
                response = subprocess.run(
                    [executable, "-v", "error", "-show_format", "-show_streams",
                     "-of", "json", str(path)], capture_output=True, text=True,
                    check=True, timeout=20)
                metadata = json.loads(response.stdout)
                record["metadata"] = {
                    "format": {k: v for k, v in metadata.get("format", {}).items()
                               if k in {"duration", "format_name", "tags"}},
                    "streams": [{k: v for k, v in stream.items()
                                 if k in {"codec_name", "codec_type", "sample_rate",
                                          "channels", "bits_per_raw_sample", "tags"}}
                                for stream in metadata.get("streams", [])
                                if stream.get("codec_type") == "audio"],
                }
            except (OSError, subprocess.SubprocessError, ValueError) as exc:
                record["metadata_error"] = str(exc)
                result["limitations"].append(f"Cannot inspect tags: {relative}: {exc}")
        if root_file:
            result["root_files"].append(record)
            if record["audio"]:
                result["limitations"].append(f"Root audio needs manual release grouping: {relative}")
        else:
            releases[relative.parts[0]]["files"].append(record)
    result["releases"] = list(releases.values())
    return result


def snapshot(inventory_data):
    """Compare content and structure independently of optional probe results."""
    def records(files):
        return [(f["path"], f["bytes"], f["sha256"]) for f in files]
    return (inventory_data["source"], records(inventory_data["root_files"]),
            [(r["source"], r["directories"], records(r["files"]))
             for r in inventory_data["releases"]])


def read_json(path):
    with safe_path(path).open(encoding="utf-8") as stream:
        return json.load(stream)


def validate_manifest(manifest, saved):
    if manifest.get("version") != 2 or saved.get("version") != 1:
        raise CurationError("Expected manifest version 2 and inventory version 1; reassess legacy decisions")
    entries = manifest["releases"]
    names = [r["source"] for r in entries]
    expected = {r["source"] for r in saved["releases"]}
    if len(names) != len(set(names)) or set(names) != expected:
        raise CurationError("Manifest must give exactly one decision for every release")
    keep = {r["source"] for r in entries if r["decision"] == "Keep"}
    for entry in entries:
        if (entry["decision"] not in DECISIONS or entry["category"] not in CATEGORIES
                or entry["confidence"] not in {"high", "medium", "low"}
                or not isinstance(entry["reason"], str) or not entry["reason"].strip()
                or not isinstance(entry["evidence"], list) or not entry["evidence"]
                or not all(isinstance(e, str) and e.strip() for e in entry["evidence"])):
            raise CurationError(f"Invalid decision or missing rationale/evidence: {entry['source']}")
        if entry["decision"] == "Remove":
            coverage = entry.get("retained_releases", [])
            if (not isinstance(coverage, list)
                    or not set(coverage).issubset(keep)
                    or not isinstance(entry.get("lost_content"), str)
                    or not entry["lost_content"].strip()):
                raise CurationError("Remove needs explicit lost_content; coverage must reference Keep releases")


def plan(manifest):
    saved = read_json(manifest["inventory"])
    source = safe_path(saved["source"])
    destination = safe_path(manifest["destination"])
    # Existing ancestors identify aliases even on case-insensitive filesystems.
    for child, parent in [(source, destination), (destination, source)]:
        if parent.exists() and any(p.exists() and p.samefile(parent)
                                   for p in [child, *child.parents]):
            raise CurationError("Source and destination overlap")
    # Use the live, validated tree for all paths, never paths supplied in JSON.
    current = inventory(source, probe=False)
    if snapshot(saved) != snapshot(current):
        raise CurationError("Source changed since inventory; reassess before copying")
    validate_manifest(manifest, current)
    releases = {r["source"]: r for r in current["releases"]}
    operations, directory_paths = [], []
    for entry in manifest["releases"]:
        release = releases[entry["source"]]
        target = safe_path(destination / entry["decision"].lower() / entry["source"])
        if target.exists() and not target.is_dir():
            raise CurationError(f"Destination conflict: {target}")
        directory_paths.extend([str(target), *[str(target / d) for d in release["directories"]]])
        for record in release["files"]:
            output = safe_path(target / record["path"])
            exists = output.exists()
            if exists and (not output.is_file() or digest(output) != record["sha256"]):
                raise CurationError(f"Destination checksum conflict: {output}")
            operations.append({"source": str(source / entry["source"] / record["path"]),
                               "destination": str(output), "bytes": record["bytes"],
                               "sha256": record["sha256"], "action": "verify" if exists else "copy"})
    if destination.is_dir():
        allowed_files = {Path(f["destination"]) for f in operations}
        allowed_dirs = {Path(d) for d in directory_paths}
        allowed_dirs.update(destination / r["decision"].lower() for r in manifest["releases"])
        existing_files, existing_dirs = tree(destination)
        for path in [*existing_files, *[destination / d for d in existing_dirs]]:
            relative = path.relative_to(destination)
            if relative.parts[0] == ".curation" and (len(relative.parts) > 1 or path.is_dir()):
                continue
            allowed = allowed_dirs if path.is_dir() else allowed_files
            if path not in allowed:
                raise CurationError(f"Unexpected destination content conflict: {path}")
    ancestor = destination
    while not ancestor.exists():
        ancestor = ancestor.parent
    if not ancestor.is_dir():
        raise CurationError(f"Destination parent is not a directory: {ancestor}")
    required = sum(f["bytes"] for f in operations if f["action"] == "copy")
    if shutil.disk_usage(ancestor).free < required + 1024 * 1024:
        raise CurationError(f"Insufficient space: need {required} bytes plus 1 MiB report reserve")
    return {"status": "ready", "source": str(source), "destination": str(destination),
            "bytes_to_copy": required, "directories": directory_paths, "files": operations}


def copy_file(source, target, expected, staging):
    safe_path(source)
    safe_path(target)
    partial = safe_path(staging / f"copy-{uuid.uuid4().hex}.part")
    output = partial.open("xb")
    try:
        with output:
            with source.open("rb") as stream:
                shutil.copyfileobj(stream, output)
            output.flush()
            os.fsync(output.fileno())
        if digest(partial) != expected:
            raise CurationError(f"Copied checksum mismatch: {target}")
        shutil.copystat(source, partial)
        # Neither operation replaces a file that appeared after preflight.
        if os.name == "nt":
            os.rename(partial, target)
        else:
            os.link(partial, target)
    finally:
        partial.unlink(missing_ok=True)


def write_json(path, value):
    with path.open("x", encoding="utf-8") as stream:
        json.dump(value, stream, ensure_ascii=False, indent=2)
        stream.write("\n")


def render_report(manifest, report, output):
    """Generate a self-contained review; never interpret supplied text as HTML."""
    saved = read_json(manifest["inventory"])
    validate_manifest(manifest, saved)
    sizes = {r["source"]: sum(f["bytes"] for f in r["files"]) for r in saved["releases"]}
    rows = []
    for entry in manifest["releases"]:
        name, decision = entry["source"], entry["decision"]
        evidence = []
        for item in entry["evidence"]:
            label = escape(item)
            evidence.append(f'<a href="{label}" rel="noreferrer">{label}</a>'
                            if item.startswith(("https://", "http://")) else label)
        coverage = ", ".join(entry.get("retained_releases", []))
        detail = "<p>" + escape(entry["reason"]) + "</p>"
        if coverage:
            detail += "<p>Covered by: " + escape(coverage) + "</p>"
        if entry.get("lost_content"):
            detail += "<p>Losses / tradeoffs: " + escape(entry["lost_content"]) + "</p>"
        target = str(Path(manifest["destination"]) / decision.lower() / name)
        rows.append(f'<tr data-decision="{decision}" data-confidence="{entry["confidence"]}" '
                    f'data-bytes="{sizes[name]}"><td>{escape(name)}<small>{escape(target)}</small></td>'
                    f'<td><span class="badge {decision}">{decision}</span><small>{entry["confidence"]}</small></td>'
                    f'<td>{escape(entry["category"])}</td><td>{detail}'
                    f'<details><summary>Evidence</summary>{"<br>".join(evidence)}</details></td>'
                    f'<td>{sizes[name] / 1_000_000:.2f} MB</td></tr>')
    template = Path(__file__).resolve().parents[1] / "assets" / "report.html"
    # Substitute in one pass so marker-like source text stays literal.
    values = {"SOURCE": escape(saved["source"]), "ROWS": "".join(rows),
              "NARRATIVE": escape(safe_path(report).read_text(encoding="utf-8"))}
    html = re.sub(r"__(SOURCE|ROWS|NARRATIVE)__", lambda m: values[m[1]],
                  template.read_text(encoding="utf-8"))
    with safe_path(output).open("x", encoding="utf-8") as stream:
        stream.write(html)
    return {"status": "complete", "report": str(safe_path(output))}


def copy_collection(manifest, report):
    report_text = safe_path(report).read_text(encoding="utf-8")
    if not report_text.strip():
        raise CurationError("A nonempty assessment report is required")
    proposed = plan(manifest)
    metadata = safe_path(Path(proposed["destination"]) / ".curation")
    metadata.mkdir(parents=True, exist_ok=True)
    run = Path(tempfile.mkdtemp(prefix="run-", dir=metadata))
    write_json(run / "manifest.json", manifest)
    saved = read_json(manifest["inventory"])
    write_json(run / "inventory.json", saved)
    write_json(run / "dry-run.json", proposed)
    (run / "report.md").write_text(report_text, encoding="utf-8")
    render_report(manifest, report, run / "report.html")
    result = {"status": "partial", "run_directory": str(run),
              "copied_files": 0, "verified_files": 0, "verified_bytes": 0,
              "source_unchanged": False}
    try:
        staging = run / "staging"
        staging.mkdir()
        for directory in proposed["directories"]:
            safe_path(directory).mkdir(parents=True, exist_ok=True)
        for operation in proposed["files"]:
            target = safe_path(operation["destination"])
            if operation["action"] == "copy":
                copy_file(Path(operation["source"]), target, operation["sha256"], staging)
                result["copied_files"] += 1
            if digest(target) != operation["sha256"]:
                raise CurationError(f"Final checksum mismatch: {target}")
            result["verified_files"] += 1
            result["verified_bytes"] += operation["bytes"]
        if snapshot(saved) != snapshot(inventory(proposed["source"], probe=False)):
            raise CurationError("Source changed during copying; collection needs reassessment")
        result["source_unchanged"] = True
        result["status"] = "complete"
    except (OSError, CurationError, KeyboardInterrupt) as exc:
        result["error"] = str(exc) or type(exc).__name__
    write_json(run / "verification.json", result)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    scan = commands.add_parser("inventory")
    scan.add_argument("--source", required=True)
    scan.add_argument("--no-probe", action="store_true")
    for command in ["dry-run", "copy", "report"]:
        child = commands.add_parser(command)
        child.add_argument("--manifest", required=True)
        if command in {"copy", "report"}:
            child.add_argument("--report", required=True)
        if command == "report":
            child.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        if args.command == "inventory":
            result = inventory(args.source, probe=not args.no_probe)
        else:
            manifest = read_json(args.manifest)
            if args.command == "report":
                result = render_report(manifest, args.report, args.output)
            else:
                result = plan(manifest) if args.command == "dry-run" else copy_collection(manifest, args.report)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if result.get("status") == "partial" else 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
