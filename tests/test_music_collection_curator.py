import importlib.util
from contextlib import nullcontext
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock


SCRIPT = (Path(__file__).resolve().parents[1] / "skills" /
          "music-collection-curator" / "scripts" / "curate.py")


class CuratorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("curate", SCRIPT)
        cls.curate = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.curate)

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source = self.root / "坂本 Artist"
        self.source.mkdir()
        self.release = self.source / "作品 (Deluxe)"
        (self.release / "Disc 1").mkdir(parents=True)
        (self.release / "Disc 2").mkdir()
        (self.release / "Disc 1" / "曲.flac").write_bytes(b"music")
        (self.release / "booklet.pdf").write_bytes(b"booklet")
        (self.source / "advertisement.url").write_text("unrelated")
        self.inventory = self.curate.inventory(self.source, probe=False)
        self.inventory_path = self.root / "inventory.json"
        self.inventory_path.write_text(json.dumps(self.inventory))
        self.destination = self.root / "Curated"
        self.manifest = {
            "version": 2,
            "inventory": str(self.inventory_path),
            "destination": str(self.destination),
            "releases": [{
                "source": self.release.name, "decision": "Keep",
                "category": "Studio Albums", "reason": "Core original work",
                "confidence": "high", "evidence": ["local: tracklist"],
            }],
        }
        self.report = self.root / "report.md"
        self.report.write_text("Evidence-backed collection assessment")

    def test_inventory_keeps_unicode_multidisc_and_reports_root_exclusions(self):
        release = self.inventory["releases"][0]
        self.assertEqual(release["source"], self.release.name)
        self.assertIn("Disc 2", release["directories"])
        self.assertEqual(len(release["files"]), 2)
        self.assertEqual(self.inventory["root_files"][0]["path"], "advertisement.url")
        self.assertTrue(self.inventory["limitations"])

    def test_dry_run_creates_nothing_and_counts_whole_release(self):
        result = self.curate.plan(self.manifest)
        self.assertEqual(result["bytes_to_copy"], 12)
        self.assertFalse(self.destination.exists())

    def test_copy_preserves_companions_empty_discs_and_originals_then_resumes(self):
        before = self.curate.inventory(self.source, probe=False)
        result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "complete")
        target = self.destination / "keep" / self.release.name
        self.assertEqual((target / "booklet.pdf").read_bytes(), b"booklet")
        self.assertTrue((target / "Disc 2").is_dir())
        self.assertFalse((self.destination / "advertisement.url").exists())
        self.assertEqual(before, self.curate.inventory(self.source, probe=False))
        again = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(again["copied_files"], 0)
        self.assertEqual(again["verified_files"], 2)
        self.assertTrue(Path(again["run_directory"], "verification.json").is_file())

    def test_collision_never_overwrites_existing_content(self):
        target = self.destination / "keep" / self.release.name
        target.mkdir(parents=True)
        (target / "booklet.pdf").write_bytes(b"personal document")
        with self.assertRaisesRegex(self.curate.CurationError, "conflict"):
            self.curate.plan(self.manifest)
        self.assertEqual((target / "booklet.pdf").read_bytes(), b"personal document")

    def test_unknown_destination_files_are_not_silently_accepted(self):
        target = self.destination / "keep" / self.release.name
        target.mkdir(parents=True)
        (target / "extra.flac").write_bytes(b"other edition")
        with self.assertRaisesRegex(self.curate.CurationError, "conflict"):
            self.curate.plan(self.manifest)

    def test_previous_selection_cannot_leave_unreported_releases_in_collection(self):
        old = self.destination / "Other" / "Previously selected"
        old.mkdir(parents=True)
        (old / "old.mp3").write_bytes(b"old selection")
        with self.assertRaisesRegex(self.curate.CurationError, "conflict"):
            self.curate.plan(self.manifest)

    def test_directory_collision_is_found_before_any_copy(self):
        target = self.destination / "keep" / self.release.name
        target.mkdir(parents=True)
        (target / "Disc 2").write_bytes(b"not a directory")
        with self.assertRaisesRegex(self.curate.CurationError, "conflict"):
            self.curate.plan(self.manifest)

    def test_changed_source_invalidates_selection_snapshot(self):
        (self.release / "booklet.pdf").write_bytes(b"changed")
        with self.assertRaisesRegex(self.curate.CurationError, "changed"):
            self.curate.plan(self.manifest)
        self.assertFalse(self.destination.exists())

    def test_insufficient_space_fails_before_copy(self):
        with mock.patch.object(self.curate.shutil, "disk_usage",
                               return_value=SimpleNamespace(free=1)):
            with self.assertRaisesRegex(self.curate.CurationError, "space"):
                self.curate.copy_collection(self.manifest, self.report)
        self.assertFalse(self.destination.exists())

    def test_source_and_destination_must_not_overlap(self):
        for destination in [self.source, self.source / "curated", self.root]:
            self.manifest["destination"] = str(destination)
            with self.assertRaisesRegex(self.curate.CurationError, "overlap"):
                self.curate.plan(self.manifest)

    def test_case_alias_overlap_is_rejected_before_source_mutation(self):
        alias = self.source.with_name(self.source.name.swapcase())
        # Exercise native aliases where available, emulate identity elsewhere.
        real_samefile = Path.samefile
        native_alias = alias.exists()
        if not native_alias:
            alias.mkdir()

        def samefile(path, other):
            if {path, Path(other)} == {alias, self.source}:
                return True
            return real_samefile(path, other)

        before = self.curate.inventory(self.source, probe=False)
        with nullcontext() if native_alias else mock.patch.object(Path, "samefile", samefile):
            for target in [alias, alias / "Curated"]:
                self.manifest["destination"] = str(target)
                with self.assertRaisesRegex(self.curate.CurationError, "overlap"):
                    self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(before, self.curate.inventory(self.source, probe=False))
        self.assertFalse((alias / "Curated").exists())

    def test_ancestor_alias_overlap_is_rejected(self):
        alias = self.root / "Artist parent alias"
        alias.mkdir()
        real_samefile = Path.samefile

        def samefile(path, other):
            if {path, Path(other)} == {alias, self.root}:
                return True
            return real_samefile(path, other)

        self.manifest["destination"] = str(alias)
        with mock.patch.object(Path, "samefile", samefile):
            with self.assertRaisesRegex(self.curate.CurationError, "overlap"):
                self.curate.plan(self.manifest)

    def test_rejects_source_and_destination_symlinks(self):
        (self.release / "linked.flac").symlink_to(self.report)
        with self.assertRaisesRegex(self.curate.CurationError, "[Ss]ymlink"):
            self.curate.inventory(self.source, probe=False)
        (self.release / "linked.flac").unlink()
        self.destination.symlink_to(self.root, target_is_directory=True)
        with self.assertRaisesRegex(self.curate.CurationError, "[Ss]ymlink"):
            self.curate.plan(self.manifest)

    def test_all_releases_need_one_decision_and_paths_cannot_escape(self):
        for entries in [[], self.manifest["releases"] * 2,
                        [dict(self.manifest["releases"][0], source="../outside")]]:
            bad = dict(self.manifest, releases=entries)
            with self.assertRaises(self.curate.CurationError):
                self.curate.plan(bad)

    def test_redundancy_requires_retained_coverage_and_loss_disclosure(self):
        entry = self.manifest["releases"][0]
        entry["decision"] = "Remove"
        with self.assertRaises(self.curate.CurationError):
            self.curate.plan(self.manifest)
        entry.update(retained_releases=[entry["source"]], lost_content="None")
        with self.assertRaises(self.curate.CurationError):
            self.curate.plan(self.manifest)

    def test_all_decisions_are_copied_without_deleting_originals(self):
        for decision in ["Keep", "Remove", "Unresolved"]:
            with self.subTest(decision=decision):
                self.manifest["destination"] = str(self.root / decision / "Curated")
                entry = self.manifest["releases"][0]
                entry.update(decision=decision, lost_content="No unique material worth retaining")
                result = self.curate.copy_collection(self.manifest, self.report)
                self.assertEqual(result["status"], "complete")
                target = Path(self.manifest["destination"]) / decision.lower() / self.release.name
                self.assertEqual((target / "booklet.pdf").read_bytes(), b"booklet")
                self.assertTrue(self.release.exists())
                self.assertTrue(Path(result["run_directory"], "report.html").is_file())

    def test_legacy_decisions_and_manifest_are_rejected(self):
        for decision in ["Optional", "Redundant"]:
            self.manifest["releases"][0]["decision"] = decision
            with self.assertRaises(self.curate.CurationError):
                self.curate.plan(self.manifest)
        self.manifest["releases"][0]["decision"] = "Keep"
        self.manifest["version"] = 1
        with self.assertRaises(self.curate.CurationError):
            self.curate.plan(self.manifest)

    def test_html_report_escapes_untrusted_content_and_includes_review_evidence(self):
        entry = self.manifest["releases"][0]
        entry["reason"] = '<script>alert("bad")</script>'
        entry["evidence"] = ["javascript:alert(1)", "https://example.com/credits"]
        output = self.root / "review.html"
        self.curate.render_report(self.manifest, self.report, output)
        html = output.read_text()
        self.assertNotIn(entry["reason"], html)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn('href="javascript:', html)
        self.assertIn('href="https://example.com/credits"', html)
        self.assertIn(self.release.name, html)
        self.assertIn("Evidence-backed collection assessment", html)
        self.assertFalse(self.destination.exists())

    def test_interruption_is_reported_and_partial_file_is_removed(self):
        def interrupt(source, target):
            target.write(b"partial")
            raise OSError("simulated interruption")
        with mock.patch.object(self.curate.shutil, "copyfileobj", side_effect=interrupt):
            result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "partial")
        self.assertIn("simulated interruption", result["error"])
        result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "complete")

    def test_corrupt_copy_is_not_marked_verified(self):
        def corrupt(source, target):
            target.write(b"bad")
        with mock.patch.object(self.curate.shutil, "copyfileobj", side_effect=corrupt):
            result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "partial")
        self.assertIn("checksum", result["error"])
        self.assertEqual(result["verified_files"], 0)

    def test_abrupt_process_exit_leaves_no_partial_final_file_and_can_resume(self):
        manifest_path = self.root / "selection.json"
        manifest_path.write_text(json.dumps(self.manifest))
        child = '''
import importlib.util, json, os, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("curate", sys.argv[1])
curate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(curate)
def interrupted(source, target):
    target.write(b"partial")
    target.flush()
    os.fsync(target.fileno())
    os._exit(15)
curate.shutil.copyfileobj = interrupted
curate.copy_collection(json.loads(Path(sys.argv[2]).read_text()), Path(sys.argv[3]))
'''
        result = subprocess.run([sys.executable, "-c", child, str(SCRIPT),
                                 str(manifest_path), str(self.report)], timeout=20)
        self.assertEqual(result.returncode, 15)
        target = self.destination / "keep" / self.release.name
        self.assertEqual(list(target.rglob("*.flac")), [])
        resumed = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(resumed["status"], "complete")
        self.assertTrue(resumed["source_unchanged"])
        self.assertEqual(resumed["verified_files"], 2)

    def test_file_appearing_during_copy_is_never_overwritten_or_removed(self):
        target = self.destination / "keep" / self.release.name / "Disc 1" / "曲.flac"
        real_copy = self.curate.shutil.copyfileobj

        def competing_file(source, output):
            real_copy(source, output)
            target.write_bytes(b"another owner's file")

        with mock.patch.object(self.curate.shutil, "copyfileobj", side_effect=competing_file):
            result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "partial")
        self.assertEqual(target.read_bytes(), b"another owner's file")

    def test_failed_copy_closes_file_before_removing_it_for_portable_resume(self):
        opened = []
        real_open, real_unlink = Path.open, Path.unlink

        def track_open(path, *args, **kwargs):
            stream = real_open(path, *args, **kwargs)
            if args and args[0] == "xb":
                opened.append(stream)
            return stream

        def check_unlink(path, *args, **kwargs):
            self.assertTrue(all(stream.closed for stream in opened),
                            "Open files cannot be removed on Windows")
            return real_unlink(path, *args, **kwargs)

        with mock.patch.object(Path, "open", track_open), \
             mock.patch.object(Path, "unlink", check_unlink), \
             mock.patch.object(self.curate.shutil, "copyfileobj", side_effect=OSError("interrupted")):
            result = self.curate.copy_collection(self.manifest, self.report)
        self.assertEqual(result["status"], "partial")

    def test_unreadable_subtree_fails_loudly_instead_of_hiding_releases(self):
        def denied_walk(*args, **kwargs):
            callback = kwargs.get("onerror")
            if callback:
                callback(PermissionError("unreadable release"))
            return iter([])

        with mock.patch.object(self.curate.os, "walk", side_effect=denied_walk):
            with self.assertRaisesRegex(PermissionError, "unreadable release"):
                self.curate.inventory(self.source, probe=False)

    def test_metadata_failure_is_visible_without_hiding_audio(self):
        with mock.patch.object(self.curate.shutil, "which", return_value="ffprobe"), \
             mock.patch.object(self.curate.subprocess, "run",
                               side_effect=subprocess.TimeoutExpired("ffprobe", 20)):
            result = self.curate.inventory(self.source)
        audio = next(f for f in result["releases"][0]["files"] if f["audio"])
        self.assertIn("metadata_error", audio)
        self.assertTrue(result["limitations"])

    def test_cli_inventory_dry_run_and_copy(self):
        inventory_run = subprocess.run(
            [sys.executable, str(SCRIPT), "inventory", "--source", str(self.source),
             "--no-probe"], capture_output=True, text=True)
        self.assertEqual(inventory_run.returncode, 0, inventory_run.stderr)
        self.assertEqual(json.loads(inventory_run.stdout)["source"], str(self.source))
        manifest_path = self.root / "selection.json"
        manifest_path.write_text(json.dumps(self.manifest))
        for operation in ["report", "dry-run", "copy"]:
            command = [sys.executable, str(SCRIPT), operation,
                       "--manifest", str(manifest_path)]
            if operation in {"copy", "report"}:
                command += ["--report", str(self.report)]
            if operation == "report":
                command += ["--output", str(self.root / "cli-report.html")]
            result = subprocess.run(command, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["status"],
                             "ready" if operation == "dry-run" else "complete")


if __name__ == "__main__":
    unittest.main()
