"""Exercise the participant CLI in a clean folder with no presentation material."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from workshop import ROOT
from workshop_core import READY, load_bundle, read


class ParticipantInitiatives(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.kit = Path(tmp.name)
        for name in ("workshop.py", "workshop_core.py", "templates/initiative.json",
                     "templates/stakeholder-request.md"):
            self.write(name, read(ROOT / name))

    def write(self, name, content):
        path = self.kit / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    def cli(self, *args, succeeds=True):
        result = subprocess.run(
            [sys.executable, "-E", "-B", "workshop.py", *args], cwd=self.kit,
            capture_output=True, encoding="utf-8", timeout=10,
        )
        self.assertEqual(result.returncode == 0, succeeds, (args, result.stderr, result.stdout))
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_create_distinct_initiatives_without_the_examples(self):
        idea = "Let readers request delivery of a library book to their home."
        self.cli("init", "library-delivery", "--idea", idea)
        run = self.kit / "runs/library-delivery"
        manifest = json.loads(read(run / "initiative.json"))
        self.assertEqual(manifest["scenario"], "library-delivery")
        self.assertEqual(manifest["title"], "Library Delivery")
        self.assertEqual([m["id"] for m in manifest["milestones"]], ["M1", "M2", "M3"])
        self.assertEqual(read(run / "input/stakeholder-request.md"), f"# Library Delivery\n\n{idea}\n")

        title = 'The “Kraków” pilot'
        self.cli("init", "bike-repair-2", "--name", "practice", "--title", title)
        second = self.kit / "runs/practice"
        manifest = json.loads(read(second / "initiative.json"))
        self.assertEqual(manifest["scenario"], "bike-repair-2")
        self.assertEqual(manifest["title"], title)
        blank = read(second / "input/stakeholder-request.md")
        self.assertEqual(blank, read(ROOT / "templates/stakeholder-request.md"))
        self.assertFalse((self.kit / "examples").exists())

    def test_run_names_do_not_overwrite_prior_work_or_escape_the_kit(self):
        self.cli("init", "member-signup")
        file = self.kit / "runs/member-signup/input/stakeholder-request.md"
        file.write_text("A decision from the interview.", encoding="utf-8")
        self.cli("init", "member-signup", "--idea", "Replace it", succeeds=False)
        self.cli("init", "book-vans", "--name", "member-signup", succeeds=False)
        self.assertEqual(read(file), "A decision from the interview.")
        self.cli("init", "book-vans", "--name", "../outside", succeeds=False)
        self.assertFalse((self.kit / "outside").exists())

    def test_safe_identifier_boundaries_and_reserved_examples(self):
        for name in ("a", "m" * 48):
            self.cli("init", name)
            self.assertTrue((self.kit / "runs" / name / "initiative.json").is_file())
        for name in ("../escape", "a/b", "MixedCase", "two words", "a_b", "a--b", "a-", "a" * 49):
            with self.subTest(name=name):
                self.cli("init", name, "--name", "invalid", succeeds=False)
        self.assertFalse((self.kit / "runs/invalid").exists())
        self.assertFalse((self.kit / "escape").exists())
        self.assertIn("No examples", self.cli("examples"))
        self.assertNotIn("recover", self.cli("--help"))
        self.write("examples/next-meetup/input/stakeholder-request.md", "Try a different idea.")
        self.assertIn("next-meetup", self.cli("examples").splitlines())
        self.cli("init", "next-meetup", succeeds=False)
        self.cli("start", "next-meetup", "--name", "extra")
        self.assertEqual(read(self.kit / "runs/extra/input/stakeholder-request.md"), "Try a different idea.")

    def test_legacy_blank_starter_still_works(self):
        self.cli("start", "my-initiative")
        self.assertEqual(read(self.kit / "runs/live/input/stakeholder-request.md"),
                         read(ROOT / "templates/stakeholder-request.md"))

    def test_independent_idea_through_local_handover(self):
        self.cli("init", "home-loans", "--idea", "Deliver library books to readers at home.")
        run = self.kit / "runs/home-loans"
        manifest = json.loads(read(run / "initiative.json"))
        manifest["milestones"] = [
            {"id": f"M{n}", "name": name, "goal": goal}
            for n, (name, goal) in enumerate([
                ("Requests", "Request a book"), ("Tracking", "Track delivery"), ("Returns", "Arrange pickup")
            ], start=1)
        ]
        self.write(run / "initiative.json", json.dumps(manifest))
        self.write(run / "product-brief.md", "- **BO-01** Serve readers who cannot visit the library.")
        self.write(run / "specs/request/spec.md", """- **BR-01** Only available books can be ordered.
- **FR-01** Confirm an order from available stock.
- **NFR-01** A retry must never duplicate a request.
- **SC-01** Count successful deliveries in the pilot.
- **AC-01** Given an available book, when ordered, then it is reserved.
""")
        self.write(run / "roadmap.md", "Pilot home delivery.")
        self.write(run / "dependencies.md", "No external prerequisites.")
        self.write(run / "change-proposal.md", "Review the pilot policy.")
        for code, kind, title in [("EPIC-01", "Epic", "Local delivery"), ("STORY-01", "Story", "Reserve a book")]:
            header = dict(id=code, type=kind, title=title, milestone="M1", team="Alpha",
                          roles=["Back-end"], priority=1, status=READY, requires=[], refs=["BO-01", "AC-01"])
            if kind == "Story":
                header["parent"] = "EPIC-01"
            self.write(run / f"backlog/{code}.md", "---\n" + json.dumps(header) + """\n---
## Why
Readers can request a book without visiting the library.
## Scope
Reserve a single available book.
## Acceptance examples
- AC-01 · Given an available book, when ordered, then it is reserved.
## Open questions
No material question remains.
""")
        self.assertIn(manifest["title"], self.cli("validate", str(run)))
        self.assertIn("STORY-01", self.cli("trace", str(run), "AC-01"))
        self.assertIn("Reserve a book", self.cli("poker", str(run)))
        self.assertIn("STORY-01", self.cli("capacity", str(run)))
        self.assertIn("Reserve a book", self.cli("handover", str(run)))

        config, _ = load_bundle(run)
        self.assertEqual(config["scenario"], "home-loans")
        self.write(run / "initiative.json", json.dumps({**config, "scenario": "../outside"}))
        with self.assertRaises(ValueError):
            load_bundle(run)
