import importlib.util
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = ROOT / "skills" / "consult-advisor"
RUNNER_PATH = SKILL_DIR / "scripts" / "run_advisor.py"


def load_runner():
    spec = importlib.util.spec_from_file_location("run_advisor", RUNNER_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class SkillMetadataTests(unittest.TestCase):
    def test_skill_is_explicit_only(self):
        metadata = (SKILL_DIR / "agents" / "openai.yaml").read_text()
        self.assertIn("allow_implicit_invocation: false", metadata)

    def test_skill_has_no_unresolved_placeholders(self):
        instructions = (SKILL_DIR / "SKILL.md").read_text()
        self.assertNotIn("TODO", instructions)
        self.assertIn("name: consult-advisor", instructions)

    def test_skill_defines_stages_and_bounded_context(self):
        instructions = (SKILL_DIR / "SKILL.md").read_text()
        self.assertIn("initial", instructions)
        self.assertIn("recovery", instructions)
        self.assertIn("final-check", instructions)
        self.assertIn("18", instructions)
        self.assertIn("five", instructions.lower())
        self.assertIn("advisor-packet-template.md", instructions)
        template = (SKILL_DIR / "references" / "advisor-packet-template.md").read_text()
        self.assertIn("## Closing context", template)
        self.assertIn("## Output contract", template)


class AdvisorRunnerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.runner = load_runner()

    def test_codex_command_is_ephemeral_and_read_only(self):
        command = self.runner.build_command(
            backend="codex",
            executable="codex",
            model="gpt-5.6-sol",
            effort="high",
            workspace=Path("/tmp/project"),
        )

        self.assertEqual(
            command[:4], ["codex", "--ask-for-approval", "never", "exec"]
        )
        self.assertIn("--ephemeral", command)
        self.assertIn("--ignore-user-config", command)
        self.assertIn("--skip-git-repo-check", command)
        self.assertIn("read-only", command)
        self.assertIn("gpt-5.6-sol", command)
        self.assertIn('model_reasoning_effort="high"', command)
        self.assertEqual(command[-1], "-")

    def test_claude_command_disables_writes_and_persistence(self):
        command = self.runner.build_command(
            backend="claude",
            executable="claude",
            model="opus",
            effort="max",
            workspace=Path("/tmp/project"),
        )

        self.assertEqual(command[0], "claude")
        self.assertIn("--print", command)
        self.assertIn("--no-session-persistence", command)
        self.assertIn("--strict-mcp-config", command)
        self.assertIn("--no-chrome", command)
        settings_index = command.index("--setting-sources")
        self.assertEqual(command[settings_index + 1], "")
        self.assertIn("plan", command)
        tools_index = command.index("--tools")
        self.assertEqual(command[tools_index + 1], "")
        self.assertNotIn("Bash", command)
        self.assertNotIn("Edit", command)
        self.assertNotIn("Write", command)

    def test_missing_config_uses_portable_defaults(self):
        with tempfile.TemporaryDirectory() as directory:
            config = self.runner.load_config(Path(directory) / "missing.json")

        self.assertEqual(config["default_backend"], "codex")
        self.assertIsNone(config["backends"]["codex"]["model"])
        self.assertIsNone(config["backends"]["claude"]["effort"])

    def test_saved_defaults_round_trip(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "advisor.json"
            self.runner.save_defaults(
                path,
                backend="claude",
                model="opus",
                effort="max",
            )
            config = self.runner.load_config(path)

        self.assertEqual(config["default_backend"], "claude")
        self.assertEqual(config["backends"]["claude"]["model"], "opus")
        self.assertEqual(config["backends"]["claude"]["effort"], "max")

    def test_reset_defaults_removes_saved_model_and_effort(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "advisor.json"
            self.runner.save_defaults(
                path,
                backend="claude",
                model="opus",
                effort="max",
            )
            self.runner.reset_defaults(path)
            config = self.runner.load_config(path)

        self.assertEqual(config, self.runner.default_config())

    def test_invocation_settings_override_saved_defaults(self):
        config = {
            "version": 1,
            "default_backend": "claude",
            "backends": {
                "codex": {"model": "saved-codex", "effort": "high"},
                "claude": {"model": "saved-claude", "effort": "medium"},
            },
        }

        settings = self.runner.resolve_settings(
            config,
            backend="codex",
            model="request-codex",
            effort="xhigh",
        )

        self.assertEqual(settings, ("codex", "request-codex", "xhigh"))

    def test_malformed_config_fails_loudly(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "advisor.json"
            path.write_text('{"default_backend": "invalid"}')

            with self.assertRaisesRegex(self.runner.AdvisorError, "Invalid advisor config"):
                self.runner.load_config(path)

    def test_missing_executable_is_reported_without_traceback(self):
        with mock.patch.object(
            self.runner.subprocess,
            "run",
            side_effect=FileNotFoundError("missing"),
        ):
            with self.assertRaisesRegex(self.runner.AdvisorError, "could not start"):
                self.runner.run_advisor(
                    backend="codex",
                    prompt="Review this plan.",
                    model=None,
                    effort=None,
                    workspace=ROOT,
                    executable="missing-codex",
                )

    def test_rejects_effort_unsupported_by_backend(self):
        with self.assertRaisesRegex(ValueError, "Claude effort"):
            self.runner.build_command(
                backend="claude",
                executable="claude",
                model=None,
                effort="xhigh",
                workspace=Path("/tmp/project"),
            )

    def test_run_uses_argument_list_and_prompt_on_stdin(self):
        completed = subprocess.CompletedProcess([], 0, stdout="advice\n", stderr="")
        with mock.patch.object(self.runner.subprocess, "run", return_value=completed) as run:
            result = self.runner.run_advisor(
                backend="codex",
                prompt="Review this plan.",
                model=None,
                effort=None,
                workspace=ROOT,
                executable="codex",
            )

        self.assertEqual(result, "advice\n")
        kwargs = run.call_args.kwargs
        self.assertEqual(kwargs["input"], "Review this plan.")
        self.assertNotIn("shell", kwargs)


if __name__ == "__main__":
    unittest.main()
