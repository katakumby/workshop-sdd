"""Offline safeguards plus an opt-in smoke test using both real, pinned CLIs."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from workshop import ROOT, new_run
from workshop_core import definition_index, read, specification_files
from workshop_native import MARKER, SKILLS, Tools, active_feature, check_runtime, launch


class NativeSetup(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit = Path(tmp.name).resolve()
        for name in ("workshop.py", "workshop_core.py", "workshop_native.py", "CONSTITUTION.md",
                     "THIRD_PARTY_NOTICES.md"):
            shutil.copyfile(ROOT / name, self.kit / name)
        for directory in ("native", "templates", "docs/native", "licenses", "skills"):
            shutil.copytree(ROOT / directory, self.kit / directory)
        self.run_dir = self.kit / "runs/pilot"

    def test_missing_runtime_explains_fallback_without_installing(self):
        with patch("workshop_native.shutil.which", return_value=None):
            with self.assertRaisesRegex(ValueError, "omit --agent|Omit --agent"):
                check_runtime(self.kit)
        self.assertFalse((self.kit / ".workshop").exists())

    def test_failed_setup_preserves_work_and_leaves_no_partial_run(self):
        with patch.object(Tools, "install") as install:
            with patch("workshop_native.configure", side_effect=ValueError("interrupted")):
                with self.assertRaisesRegex(ValueError, "interrupted"):
                    new_run("pilot", "pilot", "init", self.kit, agent="codex")
            self.assertEqual(list(self.run_dir.parent.iterdir()), [])
            run = new_run("pilot", "pilot", "init", self.kit, idea="Original request.")
            with self.assertRaisesRegex(ValueError, "already exists"):
                new_run("next", "pilot", "init", self.kit, agent="claude")
            self.assertIn("Original request.", read(run / "input/stakeholder-request.md"))
            install.assert_called_once()

    def test_only_one_source_and_no_change_ids_in_current_specifications(self):
        spec = self.run_dir / "openspec/specs/delivery/spec.md"
        spec.parent.mkdir(parents=True)
        shutil.copyfile(self.kit / "templates/native-specification.md", spec)
        delta = self.run_dir / "openspec/changes/earlier-cutoff/specs/delivery/spec.md"
        delta.parent.mkdir(parents=True)
        shutil.copyfile(self.kit / "templates/native-change.md", delta)
        (self.run_dir / "product-brief.md").write_text("- **BO-01** Get books to readers.", encoding="utf-8")
        self.assertEqual(definition_index(self.run_dir)["AC-02"], "openspec/specs/delivery/spec.md")
        extra = self.run_dir / "specs/extra/spec.md"
        extra.parent.mkdir(parents=True)
        shutil.copyfile(spec, extra)
        with self.assertRaisesRegex(ValueError, "Reconcile"):
            specification_files(self.run_dir, allow_empty=True)

    def test_launcher_uses_selected_cli_and_local_tools_without_stale_feature(self):
        (self.run_dir / ".specify").mkdir(parents=True)
        pointer = self.run_dir / ".specify/feature.json"
        pointer.write_text('{"feature_directory":"../other"}', encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "feature_directory"):
            active_feature(self.run_dir)
        pointer.write_text('{"feature_directory":"openspec/specs/pilot"}', encoding="utf-8")
        (self.run_dir / MARKER).write_text('{"agent":"claude"}', encoding="utf-8")
        tools = Tools(self.kit)
        with patch.dict(os.environ, {"SPECIFY_INIT_DIR": "/other", "SPECIFY_FEATURE_DIRECTORY": "specs/stale"}), \
                patch.object(tools, "verify"), patch("workshop_native.shutil.which", return_value="/cli/claude"), \
                patch("workshop_native.subprocess.run") as process:
            launch(tools, self.run_dir)
            args, kwargs = process.call_args
            self.assertEqual(args[0], ["/cli/claude"])
            self.assertEqual(kwargs["cwd"], self.run_dir)
            env = kwargs["env"]
            self.assertNotIn("SPECIFY_INIT_DIR", env)
            self.assertNotIn("SPECIFY_FEATURE_DIRECTORY", env)
            self.assertEqual(env["PATH"].split(os.pathsep)[:2],
                             [str(tools.bin), str(tools.root / "node_modules/.bin")])

    def cli(self, *args, cwd=None, succeeds=True):
        result = subprocess.run([sys.executable, "-B", "workshop.py", *args], cwd=cwd or self.kit,
                                capture_output=True, encoding="utf-8", timeout=1400)
        self.assertEqual(result.returncode == 0, succeeds, (args, result.stderr, result.stdout))
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout if succeeds else result.stderr

    @unittest.skipUnless(os.environ.get("WORKSHOP_NATIVE_TEST") == "1", "opt in to real tool installation")
    def test_pinned_frameworks_from_clean_checkout(self):
        self.cli("init", "library-delivery", "--name", "pilot", "--agent", "codex",
                 "--idea", "Let readers request delivery of a library book.")
        tools = Tools(self.kit)
        for agent, directory in SKILLS.items():
            run = self.run_dir
            if agent == "claude":
                request = self.kit / "examples/store/input/stakeholder-request.md"
                request.parent.mkdir(parents=True)
                request.write_text("Test the store.", encoding="utf-8")
                self.cli("start", "store", "--name", "demo", "--agent", agent)
                run = self.kit / "runs/demo"
                self.assertEqual(read(run / "input/stakeholder-request.md"), "Test the store.")
                self.assertFalse((run / "initiative.json").exists())
            self.assertIn("no specifications", self.cli("native-check", ".", cwd=run))
            self.assertFalse((run / "specs").exists())
            self.assertFalse((run / ".git").exists())
            for name in ("speckit-specify", "speckit-clarify", "openspec-propose", "product-owner"):
                self.assertTrue((run / directory / name / "SKILL.md").is_file())
            self.assertIn("Keep estimates human", read(run / ".specify/memory/constitution.md"))

        def script(name, *args):
            command = [sys.executable, f".specify/scripts/python/{name}.py", *args, "--json"]
            return json.loads(subprocess.check_output(command, cwd=self.run_dir, env=tools.environment()))

        target = self.run_dir / "openspec/specs/library-delivery/spec.md"
        self.assertEqual(Path(script("check_prerequisites", "--paths-only")["FEATURE_SPEC"]), target)
        template = script("resolve_template", "spec-template")["TEMPLATE_CONTENT"]
        self.assertEqual(template.strip(), read(self.kit / "templates/native-specification.md").strip())
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(template, encoding="utf-8")
        tools.execute("openspec", ["new", "change", "earlier-cutoff", "--json"], self.run_dir)
        change = self.run_dir / "openspec/changes/earlier-cutoff"
        self.assertIn("schema: workshop", read(change / ".openspec.yaml"))
        (change / "proposal.md").write_text("""# Earlier cutoff
## Why
The courier collects requests at 16:00.
## What Changes
BR-01 moves the cutoff one hour earlier.
## Capabilities
### Modified Capabilities
- `library-delivery` — Earlier cutoff for next-day requests.
## Impact
The library desk hands the list to the courier earlier. Pending human review.
""", encoding="utf-8")
        delta = change / "specs/library-delivery/spec.md"
        delta.parent.mkdir(parents=True)
        shutil.copyfile(self.kit / "templates/native-change.md", delta)
        status = json.loads(tools.execute("openspec", ["status", "--change", "earlier-cutoff", "--json"],
                                          self.run_dir).stdout)
        self.assertEqual(status["schemaName"], "workshop")
        self.assertEqual([a["id"] for a in status["artifacts"]], ["proposal", "specs"])
        report = self.cli("native-check", str(self.run_dir))
        self.assertIn("spec library-delivery", report)
        self.assertIn("change earlier-cutoff", report)
        self.assertEqual(read(target), template)
        self.make_backlog()
        # Exercise the actual venv interpreter that the launched client finds on PATH.
        check = subprocess.run([tools.python, "workshop.py", "validate", "."], cwd=self.run_dir,
                               env=tools.environment(interactive=True), capture_output=True,
                               encoding="utf-8", timeout=90)
        self.assertEqual(check.returncode, 0, check.stderr)
        self.assertIn("1 ready for team refinement", check.stdout)
        self.assertIn("openspec/specs/library-delivery/spec.md", self.cli("trace", str(self.run_dir), "AC-02"))
        proposal = change / "proposal.md"
        proposal.rename(change / "unfinished.md")
        self.assertIn("proposal.md", self.cli("native-check", str(self.run_dir), succeeds=False))
        (change / "unfinished.md").rename(proposal)
        delta.write_text("No requirements here.", encoding="utf-8")
        self.assertIn("earlier-cutoff", self.cli("validate", str(self.run_dir), succeeds=False))
        self.assertEqual(read(target), template)

    def make_backlog(self):
        run = self.run_dir
        manifest = json.loads(read(run / "initiative.json"))
        for row, name in zip(manifest["milestones"], ("Delivery", "Tracking", "Returns")):
            row.update(name=name, goal=f"Pilot {name}")
        (run / "initiative.json").write_text(json.dumps(manifest), encoding="utf-8")
        (run / "product-brief.md").write_text("- **BO-01** Reach readers at home.", encoding="utf-8")
        (run / "roadmap.md").write_text("Pilot first.", encoding="utf-8")
        (run / "dependencies.md").write_text("No handoffs yet.", encoding="utf-8")
        (run / "backlog").mkdir()
        for kind in ("Epic", "Story"):
            code = kind.upper() + "-01"
            header = dict(id=code, type=kind, title="Offer a delivery day", team="Alpha", priority=1,
                          roles=["Back-end"], milestone="M1", status="Ready for team refinement",
                          requires=[], refs=["BO-01", "AC-02"])
            if kind == "Story":
                header["parent"] = "EPIC-01"
            (run / f"backlog/{code}.md").write_text("---\n" + json.dumps(header) + """\n---
## Why
Readers need to plan for the delivery.
## Scope
Show the earliest date.
## Acceptance examples
- AC-02 · Given an available book on Monday, when a reader requests delivery at 16:00, then the earliest offer is Tuesday.
## Open questions
No material questions within the pilot.
""", encoding="utf-8")
