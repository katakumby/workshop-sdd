#!/usr/bin/env python3
"""Start a workshop request or your own initiative. Everything here runs offline."""
from __future__ import annotations

import argparse
import difflib
import re
from pathlib import Path

from workshop_core import (CASES, PERSONAL, READY, START_CHOICES, capacity_report, check_targets, decode, definition_index,
                           graph, handover_report, jira_snapshot, load_bundle, poker_report, read, require)

ROOT = Path(__file__).resolve().parent


def new_run(scenario, name, stage="start", base=ROOT):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,47}", name), "Use a short lowercase run name")
    require(scenario in START_CHOICES, "Unknown initiative")
    require(scenario in CASES or stage == "start", "Personal initiatives have no saved answers")
    case = base / "examples" / scenario
    destination = base / "runs" / name
    require(not destination.exists(), f"{destination} already exists. Choose a new name to preserve decisions.")
    require(destination.resolve() == base.resolve() / "runs" / name, "Unsafe run path")
    source = base / "templates" if scenario == PERSONAL else case / "input"
    files = {"input/stakeholder-request.md": read(source / "stakeholder-request.md")}
    if stage != "start":
        reference = case / "reference"
        changes, versions = revisions(reference)
        files["product-brief.md"] = read(reference / "product-brief.md")
        files["initiative.json"] = read(reference / "initiative.json")
        for spec in (reference / "specs").glob("*/spec.md"):
            key = spec.relative_to(reference).as_posix()
            label = {"initial": "before", "proposal": "first"}.get(stage, "after")
            files[key] = versions.get(key, {}).get(label, read(spec))
        if stage == "proposal":
            files["proposal.diff"] = change_diff(reference, "before", "first")
        if stage in ("corrected", "handover"):
            files["change-proposal.md"] = read(reference / "change-proposal.md")
        if stage == "handover":
            for f in [reference / "roadmap.md", reference / "dependencies.md",
                      *sorted((reference / "backlog").glob("*.md"))]:
                files[f.relative_to(reference).as_posix()] = read(f)
        files["RECOVERY.md"] = ("# Saved example · " + stage + "\n\nNo remote action or approval took place. "
                                "Compare with the room’s actual decisions before using any part of this example.\n")
    destination.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        path = destination / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return destination


def revisions(bundle):
    """Reconstruct snapshots from edits, leaving one maintained copy of each specification."""
    delta = decode(read(bundle / "change.json"))
    definitions = definition_index(bundle)
    require(delta["refs"] and set(delta["refs"]) <= definitions.keys(), "Unknown change reference")
    versions = {}
    for edit in [delta, *delta.get("edits", [])]:
        file = edit["file"]
        require(re.fullmatch(r"specs/[a-z0-9-]+/spec\.md", file), "Expected a capability specification")
        current = read(bundle / file)
        version = versions.setdefault(file, dict.fromkeys(("before", "first", "after"), current))
        for key in ("before", "first"):
            require(edit["after"] and version[key].count(edit["after"]) == 1, f"Ambiguous or stale edit in {file}")
            version[key] = version[key].replace(edit["after"], edit[key])
    return delta, versions


def change_diff(bundle, start="before", end="after"):
    _, versions = revisions(bundle)
    output = []
    for path, version in versions.items():
        output.extend(difflib.unified_diff(version[start].splitlines(True), version[end].splitlines(True),
                                           fromfile=start + "/" + path, tofile=end + "/" + path, n=1))
    return "".join(output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for cmd in ("start", "recover"):
        p = sub.add_parser(cmd, help="Open a fresh request" if cmd == "start" else "Copy a saved example to a new run")
        p.add_argument("scenario", choices=START_CHOICES if cmd == "start" else CASES)
        p.add_argument("--name", default="live" if cmd == "start" else "fallback")
        if cmd == "recover":
            p.add_argument("--stage", choices=("initial", "proposal", "corrected", "handover"), default="handover")
    for cmd in ("validate", "poker", "capacity", "handover", "diff", "trace"):
        p = sub.add_parser(cmd)
        p.add_argument("bundle", type=Path)
        if cmd in ("poker", "capacity", "handover"):
            p.add_argument("--jira", type=Path, help="Path to a fresh read-only Jira estimates export")
        if cmd == "poker":
            p.add_argument("--limit", type=int, default=5, choices=range(2, 6))
        if cmd == "capacity":
            p.add_argument("--days", type=int, default=10)
            p.add_argument("--team-capacity", type=Path)
        if cmd == "diff":
            p.add_argument("--version", choices=("first", "after"), default="after")
        if cmd == "trace":
            p.add_argument("source", help="Source requirement or scenario ID")
    args = parser.parse_args()
    try:
        if args.command in ("start", "recover"):
            folder = new_run(args.scenario, args.name, getattr(args, "stage", "start"))
            print(folder)
            if args.scenario == PERSONAL:
                print("Replace the prompts in input/stakeholder-request.md with one fictionalized request.")
                print("Keep this exercise local. Use my-initiative as the scenario in initiative.json.")
            return
        if args.command == "diff":
            print(change_diff(args.bundle, end=args.version))
            return
        manifest, items = load_bundle(args.bundle)
        work, edges, roles, upstream, downstream = graph(items)
        snapshot = jira_snapshot(getattr(args, "jira", None), manifest, items)
        if args.command == "validate":
            print(f"{manifest['title']} · {len(items)} issues · {len(work)} M1 stories and tasks · "
                  f"{sum(i['status'] == READY for i in work.values())} ready for team refinement")
            for warning in check_targets(items):
                print("Check:", warning)
        elif args.command == "poker":
            print(poker_report(items, snapshot, args.limit))
        elif args.command == "capacity":
            caps = decode(read(args.team_capacity)) if args.team_capacity else None
            print(capacity_report(items, snapshot, caps, args.days))
        elif args.command == "handover":
            print(handover_report(manifest, items, snapshot))
        elif args.command == "trace":
            definitions = definition_index(args.bundle)
            require(args.source in definitions, "Unknown source ID")
            print(args.source, "·", definitions[args.source])
            direct = [i for i in items if args.source in i["refs"]]
            for i in direct:
                print(f"  → {i['id']} · {i['title']} ({i['team']})")
            affected = set().union(*(downstream.get(i["id"], set()) for i in direct)) - {i["id"] for i in direct}
            print("Check downstream:", ", ".join(sorted(affected)) or "none")
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Stopped: {exc}\n")


if __name__ == "__main__":
    main()
