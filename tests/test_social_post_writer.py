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

    def test_x_count_matches_twitter_text_conformance_vectors(self):
        # Texts and expected weights are X's own, from twitter-text conformance/validate.yml.
        vectors = [
            ("Hi http://test.co", 26),
            ("H\U0001f431\u263a\U0001f468\u200d\U0001f469\u200d\U0001f467\u200d\U0001f466", 7),
            ("\U0001f64b\U0001f3fd\U0001f468\u200d\U0001f3a4", 4),
            ("1\u20e3", 2),
            ("Unicode 10.0 emoji: \U0001f92a; \U0001f9d5; \U0001f9d5\U0001f3fe; "
             "\U0001f3f4\U000e0067\U000e0062\U000e0065\U000e006e\U000e0067\U000e007f", 34),
            ("randomurlrandomurlrandomurlrandomurlrandomurlrandomurlrandomurls.com", 68),
            # 282 code points; A + combining acute normalises to one character.
            ("282 chars" + "-xxxxxxxxxx" * 24 + "-xxxxxA\u0301x", 281),
        ]
        for text, weighted in vectors:
            with self.subTest(text=text):
                self.assertEqual(self.checker.count_x_weighted(text), weighted)

    def test_x_platform_fails_a_chinese_post_that_the_default_count_passes(self):
        # X holds 140 Chinese characters, full-width punctuation included.
        for length, code in [(140, 0), (141, 1)]:
            with self.subTest(length=length):
                files = {"post.txt": "字" * (length - 1) + "。\n"}
                arguments = ["--body-file", "post.txt", "--max-body", "280"]
                self.assertEqual(self.run_checker(files, arguments).returncode, 0)
                result = self.run_checker(files, ["--platform", "x", *arguments])
                self.assertEqual(result.returncode, code, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["counts"]["body"], 2 * length)
                self.assertIn("X weighted", report["counting_convention"])

    def test_xiaohongshu_title_count_matches_the_web_publisher(self):
        # Expected values come from running the publisher's own counting function.
        vectors = [
            ("J 人花 72h 总结的大连攻略已经 next level", 20),  # published title, 29 code points
            ("\U0001f1eb\U0001f1f7巴黎一个人怎么玩｜6天5晚含地图路线版", 22),  # the flag counts 4
            ("字" * 20, 20),
            ("a" * 40, 20),
            ("a" * 41, 21),
            ("^" * 20, 20),
        ]
        for title, count in vectors:
            with self.subTest(title=title):
                self.assertEqual(self.checker.count_xiaohongshu_title(title), count)

    def test_xiaohongshu_platform_changes_only_the_title_count(self):
        for title, code in [("字" * 19 + "ab", 0), ("字" * 19 + "abc", 1)]:
            with self.subTest(title=title):
                result = self.run_checker(
                    {"title.txt": title + "\n", "body.txt": "正文 a b\n"},
                    ["--platform", "xiaohongshu", "--title-file", "title.txt", "--max-title", "20",
                     "--body-file", "body.txt", "--max-body", "1000"],
                )
                self.assertEqual(result.returncode, code, result.stderr)
                report = json.loads(result.stdout)
                self.assertEqual(report["counts"], {"title": 20 + code, "body": 4})
                self.assertIn("title: Xiaohongshu", report["counting_convention"])
                self.assertIn("body: Unicode code points", report["counting_convention"])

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

    def test_unresolved_markers_block_publication_text(self):
        # Placeholders the author typed, and open-question markers from the copy file,
        # must never reach a card or caption, even when length and coverage pass.
        for text in ["吃完了 {emoji:捂脸}", "卖完了「emoji：震惊」。",
                     "很推荐 {{问：哪里好吃？}}", "价格 TODO"]:
            with self.subTest(text=text):
                result = self.run_checker({"body.txt": text}, ["--body-file", "body.txt"])
                self.assertEqual(result.returncode, 1, result.stderr)
                self.assertTrue(json.loads(result.stdout)["errors"])
        segments = json.dumps(["卖完了「emoji：震惊」。"])
        result = self.run_checker(
            {"source.json": segments, "rendered.json": segments},
            ["--source-segments", "source.json", "--rendered-segments", "rendered.json"],
        )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertNotIn("震惊", result.stdout)

    def test_real_emoji_and_braces_free_text_pass_marker_check(self):
        result = self.run_checker({"body.txt": "卖完了😱，只能站着吃🤦"}, ["--body-file", "body.txt"])
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_invalid_inputs_never_report_success(self):
        files = {"empty.txt": " \n", "empty.json": "[]", "object.json": "{}",
                 "bad.json": "[", "number.json": '["Text", 3]',
                 "blank.json": '[" "]', "valid.json": '["Text"]', "post.txt": "Text"}
        cases = [
            [],
            ["--platform", "x", "--title-file", "post.txt"],
            ["--platform", "instagram", "--body-file", "post.txt"],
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
