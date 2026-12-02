import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "skills" / "social-post-writer" / "scripts" / "check_post.py"


class PostCheckTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        spec = importlib.util.spec_from_file_location("check_post", CHECKER)
        cls.checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.checker)

    def test_count_retains_punctuation_and_all_emoji_code_points(self):
        # A visible emoji is not always one code point; don't understate this count.
        self.assertEqual(self.checker.count_characters(" 看完了！\n 👩‍💻 ☕️ "), 9)

    def test_reflow_preserves_words_and_segment_order(self):
        self.assertEqual(
            self.checker.compare_segments(
                ["  Keep this\nphrase. ", "我会想，她会不会？👩‍💻"],
                ["Keep this phrase.", "我会想，她会不会？👩‍💻"],
            ),
            [],
        )

    def test_content_changes_fail_even_when_layout_looks_plausible(self):
        source = ["A part of it.", "我会想，会不会？☕️", "Keep this ending."]
        variants = {
            "missing": source[:-1],
            "duplicated": source + [source[-1]],
            "reordered": [source[1], source[0], source[2]],
            "punctuation": [source[0], "我会想，会不会！☕️", source[2]],
            "emoji_selector": [source[0], "我会想，会不会？☕", source[2]],
            "emoji_joiner": [source[0], source[1] + "👩💻", source[2]],
            "word_boundary": ["Apart of it.", *source[1:]],
            "private_notes": source + ["Editor only: private background."],
        }
        for name, rendered in variants.items():
            with self.subTest(name=name):
                self.assertTrue(self.checker.compare_segments(source, rendered))

    def test_zero_width_joiner_is_not_ignored_as_layout_whitespace(self):
        self.assertTrue(self.checker.compare_segments(["👩‍💻"], ["👩💻"]))

    def run_checker(self, files, arguments):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name, content in files.items():
                (root / name).write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(CHECKER), *arguments],
                cwd=root, text=True, capture_output=True, check=False,
            )

    def test_length_boundary_enforces_the_authors_limit(self):
        for length, code in [(700, 0), (701, 1)]:
            with self.subTest(length=length):
                result = self.run_checker(
                    {"body.txt": "字" * length},
                    ["--body-file", "body.txt", "--max-body", "700"],
                )
                self.assertEqual(result.returncode, code, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["counts"]["body"], length)
                self.assertEqual(report["ok"], code == 0)
                self.assertIn("code points", report["counting_convention"])

    def test_title_limit_is_independent_of_body_limit(self):
        result = self.run_checker(
            {"title.txt": "Too long", "body.txt": "Fine."},
            ["--title-file", "title.txt", "--max-title", "3",
             "--body-file", "body.txt", "--max-body", "700"],
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(len(json.loads(result.stdout)["errors"]), 1)

    def test_no_platform_limit_is_assumed(self):
        result = self.run_checker({"body.txt": "字" * 1200}, ["--body-file", "body.txt"])
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_coverage_command_reports_mismatch_without_echoing_private_text(self):
        result = self.run_checker(
            {"source.json": '["Public copy."]',
             "rendered.json": '["Public copy.", "SECRET EDITOR NOTE"]'},
            ["--source-segments", "source.json", "--rendered-segments", "rendered.json"],
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertFalse(json.loads(result.stdout)["coverage"]["matches"])
        self.assertNotIn("SECRET", result.stdout + result.stderr)

    def test_coverage_command_accepts_valid_ordered_text(self):
        segments = json.dumps(["我会想，会不会？👩‍💻", "One last thought."])
        result = self.run_checker(
            {"source.json": segments, "rendered.json": segments},
            ["--source-segments", "source.json", "--rendered-segments", "rendered.json"],
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["coverage"]["source_segments"], 2)

    def test_invalid_inputs_never_report_success(self):
        files = {"empty.txt": " \n", "empty.json": "[]", "object.json": "{}",
                 "bad.json": "[", "number.json": '["Text", 3]',
                 "blank.json": '[" "]', "valid.json": '["Text"]'}
        cases = [
            [],
            ["--max-body", "700"],
            ["--body-file", "empty.txt"],
            ["--body-file", "missing.txt"],
            ["--body-file", "empty.txt", "--max-body", "-1"],
            ["--source-segments", "valid.json"],
            ["--rendered-segments", "valid.json"],
        ]
        cases += [
            ["--source-segments", name, "--rendered-segments", "valid.json"]
            for name in ["empty.json", "object.json", "bad.json", "number.json", "blank.json"]
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                result = self.run_checker(files, arguments)
                self.assertEqual(result.returncode, 2, result.stdout + result.stderr)
                self.assertNotIn("Traceback", result.stderr)

    def test_non_utf8_input_reports_an_input_error_without_a_traceback(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "body.txt"
            path.write_bytes(b"\xff")
            result = subprocess.run(
                [sys.executable, str(CHECKER), "--body-file", str(path)],
                text=True, capture_output=True, check=False,
            )
        self.assertEqual(result.returncode, 2)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
