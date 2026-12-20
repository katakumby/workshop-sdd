#!/usr/bin/env python3
"""Start an initiative offline or add Spec Kit and OpenSpec with --agent."""
from __future__ import annotations

import argparse
import difflib
import json
import re
from pathlib import Path

from workshop_core import (READY, capacity_report, check_targets, decode, definition_index, graph,
                           handover_report, jira_snapshot, load_bundle, nonempty, poker_report, read,
                           require, valid_id)

ROOT = Path(__file__).resolve().parent


def example_ids(base=ROOT):
    """Find optional public request files without reading the worked answers."""
    examples = base / "examples"
    if not examples.is_dir() or examples.is_symlink():
        return []
    return sorted(p.name for p in examples.iterdir()
                  if valid_id(p.name) and not p.is_symlink()
                  and (p / "input/stakeholder-request.md").is_file()
                  and (p / "input/stakeholder-request.md").resolve().is_relative_to(p.resolve()))


def new_run(scenario, name, stage="start", base=ROOT, *, idea=None, title=None, agent=None):
    require(valid_id(scenario), "Choose an ID of 1–48 lowercase letters or digits, with single hyphens between words")
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,47}", name), "Use a short lowercase run name")
    example = scenario in example_ids(base)
    if stage == "init":
        require(not example, f"That ID belongs to an example. Choose another ID or use 'start {scenario}'.")
    if stage not in ("init", "start"):
        require(example, "Personal initiatives have no saved answers")
    case = base / "examples" / scenario
    destination = base / "runs" / name
    require(not destination.exists(), f"{destination} already exists. Choose a new name to preserve decisions.")
    require(destination.resolve() == base.resolve() / "runs" / name, "Unsafe run path")
    if example:
        files = {"input/stakeholder-request.md": read(case / "input/stakeholder-request.md")}
    else:
        require(idea is None or nonempty(idea), "Provide a request or omit --idea for a blank template")
        require(title is None or (nonempty(title) and len(title.splitlines()) == 1), "Use a single-line title")
        title = title.strip() if title else scenario.replace("-", " ").title()
        manifest = decode(read(base / "templates/initiative.json"))
        manifest.update(scenario=scenario, title=title)
        request = (read(base / "templates/stakeholder-request.md") if idea is None
                   else f"# {title}\n\n{idea.strip()}\n")
        files = {"input/stakeholder-request.md": request,
                 "initiative.json": json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"}
    if stage not in ("init", "start"):
        reference = case / "reference"
        require((reference / "change.json").is_file(), "No recovery files in this edition. Use start instead.")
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
    if agent:
        from workshop_native import initialize
        initialize(base, destination, agent, scenario, files)
        return destination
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
    init = sub.add_parser("init", help="Create your own initiative from an idea or a blank request")
    init.add_argument("scenario", metavar="ID", help="Short ID such as library-delivery")
    init.add_argument("--idea", help="One anonymized stakeholder request. Omit to edit a blank file.")
    init.add_argument("--title", help="Display title. Defaults to the words in the ID.")
    init.add_argument("--name", help="Run folder under runs/ (defaults to the ID)")
    sub.add_parser("examples", help="List optional presentation examples")
    start = sub.add_parser("start", help="Open an example or start a blank initiative in runs/live")
    start.add_argument("scenario", metavar="ID")
    start.add_argument("--name", default="live")
    for starter in (init, start):
        starter.add_argument("--agent", choices=("codex", "claude"),
                             help="Initialize native Spec Kit and OpenSpec skills for this client")
    sub.add_parser("native-install", help="Prepare or restore the pinned tools in this checkout")
    for cmd, description in (("native-check", "Check the selected skills and validate OpenSpec strictly"),
                             ("agent", "Launch the selected interactive CLI in a native run")):
        sub.add_parser(cmd, help=description).add_argument("bundle", type=Path)
    reports = ["validate", "poker", "capacity", "handover", "trace"]
    saved = [key for key in example_ids() if (ROOT / "examples" / key / "reference/change.json").is_file()]
    if saved:
        recover = sub.add_parser("recover", help="Copy a saved example to a new run")
        recover.add_argument("scenario", choices=saved)
        recover.add_argument("--name", default="fallback")
        recover.add_argument("--stage", choices=("initial", "proposal", "corrected", "handover"), default="handover")
        reports.append("diff")
    for cmd in reports:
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
        if args.command in ("native-install", "native-check", "agent"):
            from workshop_native import Tools, check_native, kit_root, launch
            tools = Tools(kit_root(ROOT))
            if args.command == "native-install":
                tools.install()
                print("Spec Kit 1.5.1 and OpenSpec 2.4.1 are ready.")
            elif args.command == "agent":
                raise SystemExit(launch(tools, args.bundle.resolve()))
            else:
                print(check_native(tools, args.bundle))
            return
        if args.command == "examples":
            print("\n".join(example_ids()) or "No examples installed. Use init to start your own initiative.")
            return
        if args.command in ("init", "start", "recover"):
            stage = getattr(args, "stage", args.command)
            name = args.scenario if args.name is None else args.name
            agent = getattr(args, "agent", None)
            folder = new_run(args.scenario, name, stage, idea=getattr(args, "idea", None),
                             title=getattr(args, "title", None), agent=agent)
            print(folder)
            if agent:
                print(f"From the kit folder, run python3 workshop.py agent runs/{name}")
            if stage in ("init", "start") and (folder / "initiative.json").exists():
                if getattr(args, "idea", None) is None:
                    print(f"Add your request to runs/{name}/input/stakeholder-request.md.")
                print(f"Keep the ID '{args.scenario}' in initiative.json. Work locally.")
                prefix = "" if agent else f"runs/{name}/"
                print(f"As Business Analyst, read {prefix}input/stakeholder-request.md. "
                      "Ask the question most likely to change the first release, then wait.")
            return
        if args.command == "diff":
            print(change_diff(args.bundle, end=args.version))
            return
        if args.command == "validate" and (args.bundle / ".workshop-native.json").exists():
            from workshop_native import Tools, check_native, kit_root
            print(check_native(Tools(kit_root(ROOT)), args.bundle))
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
