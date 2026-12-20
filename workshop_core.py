"""Small, dependency-free reader and decision aids for the live workshop."""
from __future__ import annotations

import json
import math
import re
from collections import Counter
from pathlib import Path

ROLES = ("Front-end", "Back-end", "QA", "DevOps", "UI/UX")
TEAMS = ("Alpha", "Beta", "Shared")
TYPES = {"Epic": "EPIC", "Story": "STORY", "Task": "TASK", "Subtask": "SUB"}
READY = "Ready for team refinement"
CLARIFY = "Needs clarification"
DEFINITION = re.compile(r"^- \*\*((?:BO|BR|FR|NFR|AC|SC)-\d{2,})\*\*", re.M)
FIELDS = set("id type title milestone parent team roles priority status requires refs questions".split())


def require(test, message):
    if not test:
        raise ValueError(message)


def nonempty(s):
    return isinstance(s, str) and bool(s.strip())


def valid_id(value):
    """Stable initiative identifier shared by local work files and reports."""
    return (isinstance(value, str) and 1 <= len(value) <= 48
            and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value) is not None)


def read(path):
    path = Path(path)
    require(path.is_file() and not path.is_symlink(), f"Missing or unsafe file: {path}")
    data = path.read_text(encoding="utf-8")
    require(nonempty(data), f"Empty file: {path}")
    return data


def unique_object(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, f"Duplicate JSON key: {k}")
        result[k] = v
    return result


def decode(raw):
    return json.loads(raw, object_pairs_hook=unique_object)


def specification_files(path, *, allow_empty=False):
    """Find the one authoritative set of capability specs, excluding change proposals."""
    root = Path(path)
    legacy = root / "specs"
    native = (root / ".specify").exists() or (root / "openspec").exists()
    directory = root / "openspec/specs" if native else legacy
    for folder in (root / "openspec", legacy, directory):
        require(not folder.is_symlink(), f"Unsafe specification directory: {folder}")
        if folder.is_dir():
            require(not any(entry.is_symlink() for entry in folder.iterdir()),
                    f"Symbolic link in specification directory: {folder}")
    if native:
        require(not any(legacy.rglob("spec.md")),
                "Native initiatives use only openspec/specs/<capability>/spec.md. Reconcile files under specs/ first.")
    expected = f"{directory.relative_to(root).as_posix()}/<capability>/spec.md"
    specs = sorted(directory.rglob("spec.md"))
    require(specs or allow_empty, f"Expected {expected}")
    for file in specs:
        require(file.parent.parent == directory and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", file.parent.name)
                and file.is_file() and not file.is_symlink(),
                f"Expected {expected} with a lowercase capability ID. Check {file}")
    return specs


def definition_index(path):
    root = Path(path)
    specs = specification_files(root)
    index = {}
    for file in [root / "product-brief.md", *specs]:
        for match in DEFINITION.finditer(read(file)):
            code = match[1]
            require(code not in index, f"Duplicate definition {code} in {file}")
            index[code] = str(file.relative_to(root))
    for prefix in ("BO", "BR", "FR", "NFR", "SC", "AC"):
        require(any(k.startswith(prefix + "-") for k in index), f"No {prefix} definition found")
    return index


def issue_from(path, definitions):
    text = read(path)
    match = re.fullmatch(r"---\n(.+?)\n---\n(.+)", text, re.S)
    require(match, f"{path}: expected --- / JSON header / --- / Markdown")
    meta = decode(match[1])
    require(isinstance(meta, dict), f"{path}: invalid header")
    unknown = set(meta) - FIELDS
    require(not unknown, f"{path}: unsupported fields {sorted(unknown)}. Estimates belong in Jira only.")
    code = path.stem
    kind = meta.get("type")
    require(kind in TYPES and meta.get("id") == code and
            re.fullmatch(TYPES[kind] + r"-\d{2,}", code), f"{path}: ID, type and filename must agree")
    require(nonempty(meta.get("title")), f"{code}: missing title")
    require(meta.get("team") in TEAMS, f"{code}: missing or unknown owner")
    require(meta.get("milestone") in ("M1", "M2", "M3"), f"{code}: unknown milestone")
    require(type(meta.get("priority")) is int and meta["priority"] > 0, f"{code}: invalid PO priority")
    require(meta.get("status") in ("Draft", CLARIFY, READY), f"{code}: check handover status")
    for field in ("refs", "requires", "roles", "questions"):
        values = meta.get(field, [] if field == "questions" else None)
        require(isinstance(values, list) and all(map(nonempty, values)) and
                len(set(values)) == len(values), f"{code}: expected distinct strings in {field}")
    require(meta["roles"] and set(meta["roles"]) <= set(ROLES), f"{code}: missing or unknown role")
    missing = set(meta["refs"]) - definitions.keys()
    require(meta["refs"] and not missing, f"{code}: missing or unknown source IDs {sorted(missing)}")
    if meta.get("questions"):
        require(meta["status"] == CLARIFY, f"{code}: a material question requires {CLARIFY}")
    if meta["status"] == CLARIFY:
        require(meta.get("questions"), f"{code}: name the material question")
    body = match[2].strip()
    if kind != "Epic":
        for section in ("Why", "Scope", "Acceptance examples", "Open questions"):
            heading = re.search(r"^## " + section + r"[ \t]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
            require(heading and heading[1].strip() not in ("", "TBD", "..."), f"{code}: complete '{section}'")
        if kind == "Story" and meta["status"] == READY:
            require(any(r.startswith("AC-") for r in meta["refs"]), f"{code}: link an acceptance example")
    return dict(meta, body=body)


def closure(edges):
    """Transitive predecessors. Give a concrete loop when references cycle."""
    done = {}
    def visit(code, path):
        if code in path:
            raise ValueError("Dependency cycle: " + " → ".join(path[path.index(code):] + [code]))
        if code not in done:
            seen = set()
            for parent in edges[code]:
                require(parent in edges, f"{code}: missing prerequisite {parent}")
                seen.add(parent)
                seen.update(visit(parent, path + [code]))
            done[code] = seen
        return done[code]
    for key in edges:
        visit(key, [])
    return done


def load_bundle(path):
    root = Path(path)
    config = decode(read(root / "initiative.json"))
    require(isinstance(config, dict) and valid_id(config.get("scenario")),
            "Use the initiative ID in scenario (1–48 lowercase letters or digits, with single hyphens between words)")
    require(nonempty(config.get("title")), "Give the initiative a title")
    releases = config.get("milestones")
    require(isinstance(releases, list) and all(isinstance(m, dict) and nonempty(m.get("name"))
            and nonempty(m.get("goal")) for m in releases) and
            [m.get("id") for m in releases] == ["M1", "M2", "M3"] and
            len({m["name"] for m in releases}) == 3, "Define three distinct milestones M1, M2 and M3")
    require(not any(re.fullmatch(r"\[.*\]", m[k].strip()) for m in releases for k in ("name", "goal")),
            "Replace the milestone prompts in initiative.json with the release names and goals")
    definitions = definition_index(root)
    for name in ("roadmap.md", "dependencies.md"):
        read(root / name)
    items = [issue_from(f, definitions) for f in sorted((root / "backlog").glob("*.md"))]
    by_id = {i["id"]: i for i in items}
    require(items, "No backlog items found")
    for code, item in by_id.items():
        # A labelled quotation is a copy of the scenario. Free-form counterexamples
        # still need human review, especially at policy boundaries.
        if item["type"] == "Story":
            for ref, quote in re.findall(r"^- (AC-\d+) · (.+)$", item["body"], re.M):
                require(ref in item["refs"], f"{code}: add quoted {ref} to refs")
                line = next(s for s in read(root / definitions[ref]).splitlines()
                            if s.startswith(f"- **{ref}**"))
                source = re.sub(r"\s+\((?:[A-Z]+-\d+[, ]*)+\)\.?$", "", line.split("**", 2)[2].strip())
                require(quote.strip() == source, f"{code}: quoted {ref} differs from {definitions[ref]}. Compare the outcomes.")
        parent = by_id.get(item.get("parent"))
        if item["type"] == "Epic":
            require("parent" not in item, f"{code}: epics have no parent")
        else:
            allowed = ("Story", "Task") if item["type"] == "Subtask" else ("Epic",)
            require(parent and parent["type"] in allowed and parent["milestone"] == item["milestone"],
                    f"{code}: needs a valid same-milestone parent")
            require(item["milestone"] == "M1", f"{code}: keep later work at epic level")
        for prereq in item["requires"]:
            require(prereq in by_id, f"{code}: missing prerequisite {prereq}")
            require(by_id[prereq]["milestone"] <= item["milestone"], f"{code}: depends on later milestone")
    closure({k: i["requires"] for k, i in by_id.items()})
    graph(items)
    return config, items


def check_targets(items):
    counts = Counter(i["type"] for i in items)
    warnings = []
    if not 5 <= counts["Epic"] <= 8:
        warnings.append("Aim for 5–8 epics across the roadmap.")
    if not 8 <= counts["Story"] + counts["Task"] <= 12:
        warnings.append("Aim for 8–12 first-milestone stories and tasks.")
    missing = set(ROLES) - {r for i in items if i["type"] != "Epic" for r in i["roles"]}
    if missing:
        warnings.append("Missing contributions from " + ", ".join(sorted(missing)))
    return warnings


def point_value(value):
    return type(value) in (float, int) and math.isfinite(value) and value >= 0


def jira_snapshot(path, manifest, items):
    if path is None:
        return None
    data = decode(read(path))
    require(isinstance(data, dict) and data.get("source") == "Jira" and
            data.get("scenario") == manifest["scenario"] and isinstance(data.get("issues"), dict),
            "Use the Jira estimates export for this scenario")
    known = {i["id"] for i in items}
    for code, info in data["issues"].items():
        require(code in known and isinstance(info, dict) and nonempty(info.get("status")) and
                nonempty(info.get("key")) and "estimate" in info and
                (info["estimate"] is None or point_value(info["estimate"])), f"Invalid Jira row {code}")
    return data["issues"]


def graph(items):
    """Focus on first release outcomes and enablers. Roll up subtask constraints."""
    by_id = {i["id"]: i for i in items if i["milestone"] == "M1"}
    work = {k: v for k, v in by_id.items() if v["type"] in ("Story", "Task")}
    edges = {k: set() for k in work}
    roles = {k: set(i["roles"]) for k, i in work.items()}
    def expand(i):
        if i["type"] == "Epic":
            return {k for k, v in work.items() if v["parent"] == i["id"]}
        return {i["parent"] if i["type"] == "Subtask" else i["id"]}
    for issue in by_id.values():
        for k in expand(issue):
            if issue["type"] == "Subtask":
                roles[k].update(issue["roles"])
            for p in issue["requires"]:
                parents = expand(by_id[p])
                require(parents, f"{k}: no detailed work for prerequisite {p}")
                edges[k].update(parents - {k})
    upstream = closure(edges)
    downstream = {k: {d for d in work if k in upstream[d]} for k in work}
    return work, edges, roles, upstream, downstream


def shortlist(items, snapshot=None, limit=5):
    require(2 <= limit <= 5, "Select a limit between two and five")
    work, edges, roles, upstream, downstream = graph(items)
    def eligible(k, i):
        if i["type"] != "Story" or i["status"] != READY or i.get("questions"):
            return False
        if snapshot is None:
            return True
        row = snapshot.get(k)
        return bool(row and row["estimate"] is None and row["status"].casefold()
                    in {READY.casefold(), "in refinement"})
    remaining = {k for k, i in work.items() if eligible(k, i)}
    result = []
    while remaining and len(result) < limit:
        possible = [k for k in remaining if not upstream[k] & remaining]
        def score(k):
            shared = bool(roles[k] & {"UI/UX", "DevOps"}) or any(
                work[d]["team"] != work[k]["team"] for d in downstream[k])
            return (-len(downstream[k]), -int(shared), work[k]["priority"], k)
        pick = min(possible, key=score)
        result.append(pick)
        remaining.remove(pick)
    return result


def describe(work, keys):
    return ", ".join(f"{k} ({work[k]['team']})" for k in sorted(keys)) or "none"


def poker_report(items, snapshot=None, limit=5):
    work, edges, roles, upstream, downstream = graph(items)
    picks = shortlist(items, snapshot, limit)
    lines = ["# Planning Poker · facilitator confirms the order", "",
             "No Jira read. These are provisional candidates for a fresh exercise. Check for existing votes in Jira."
             if snapshot is None else "Only matched Jira stories with an empty estimate and a refinement status are eligible.", ""]
    for index, code in enumerate(picks):
        item = work[code]
        lines.extend([f"## {index+1}. {'Discuss' if index < 2 else 'Alternate'} · {code} · {item['title']}",
                      f"- {item['team']} · PO priority {item['priority']} · {', '.join(sorted(roles[code]))}",
                      f"- Direct prerequisites — {describe(work, edges[code])}",
                      f"- Enabling tasks in the chain — {describe(work, [p for p in upstream[code] if work[p]['type']=='Task'])}",
                      f"- Unlocks {len(downstream[code])} directly or indirectly — {describe(work, downstream[code])}", ""])
    if len(picks) < 2:
        lines.append("Fewer than two candidates. Check unresolved rules, missing Jira rows, statuses and existing votes.")
    for code, item in work.items():
        if item.get("questions"):
            lines.append(f"- Withhold {code} — " + " ".join(item["questions"]))
    lines.append("A dependency affects delivery order. The team can still discuss a blocked story. Humans vote and record consensus in Jira.")
    return "\n".join(lines)


def capacity_report(items, snapshot=None, capacities=None, days=10):
    require(type(days) is int and 1 <= days <= 10, "Choose 1–10 working days in a fortnight")
    work, edges, roles, upstream, downstream = graph(items)
    direct = {k for k in work if "DevOps" in roles[k]}
    affected = set().union(*(downstream[k] for k in direct)) - direct
    independent = set(work) - affected - direct
    lines = ["# Launch target fixed · availability only", "",
             f"Six two-week iterations · {days} working days per person per iteration. Assumes no further absences.",
             "DevOps has 30% total availability for iterations 1 and 2, then returns to 80%.",
             "", "| Available person-days | Normal per iteration | I1 | I2 | I3–I6 each | Six-iteration total |",
             "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for team, count in (("Alpha · 2 front-end, 2 back-end, 1 QA", 5),
                        ("Beta · 1 front-end, 3 back-end, 1 QA", 5),
                        ("Shared · 1 UI/UX", 1), ("Shared · 1 DevOps", 1)):
        normal = days * count * .8
        incident = days * .3 if team.endswith("DevOps") else normal
        lines.append(f"| {team} | {normal:g} | {incident:g} | {incident:g} | {normal:g} | {incident*2+normal*4:g} |")
    lines += ["", f"DevOps supply across the next two iterations falls from {days*1.6:g} to {days*.6:g} person-days.",
              "The teams share one specialist. A drop in supply does not establish a delivery delay.", "",
              f"- Direct DevOps work — {describe(work, direct)}",
              f"- Downstream exposure — {describe(work, affected)}",
              f"- Outside this chain — {describe(work, independent)}", ""]
    for code in sorted(affected | direct):
        for parent in sorted(edges[code] & (affected | direct)):
            lines.append(f"- {parent} · {work[parent]['title']} → {code} · {work[code]['title']} ({work[code]['team']})")
    if capacities is not None:
        require(snapshot is not None, "A fresh Jira export is required to compare team points")
        require(isinstance(capacities, dict) and capacities and set(capacities) <= {"Alpha", "Beta"},
                "Use separate Alpha and Beta team inputs")
        lines.extend(["", "## Team-confirmed scope for iterations 1–2 · points"])
        for team, row in capacities.items():
            require(isinstance(row, dict) and set(row) == {"points_available", "stories"} and
                    point_value(row["points_available"]) and isinstance(row["stories"], list) and row["stories"]
                    and all(isinstance(k, str) and k in work and work[k]["type"] == "Story" and work[k]["team"] == team
                            for k in row["stories"]) and len(set(row["stories"])) == len(row["stories"]),
                    f"Use only distinct stories owned by {team} and that team's available points")
            absent = [k for k in row["stories"] if snapshot.get(k, {}).get("estimate") is None]
            if absent:
                lines.append(f"- {team} · comparison withheld. Missing Jira estimates for {', '.join(absent)}.")
            else:
                demand = sum(snapshot[k]["estimate"] for k in row["stories"])
                available = row["points_available"]
                sign = "above" if demand > available else ("below" if demand < available else "equal to")
                lines.append(f"- {team} · selected stories total {demand:g} points, {sign} the supplied capacity of {available:g} points.")
    lines.extend(["", "Ask both teams what can proceed independently. Which feature can we defer, and what would customers lose?",
                  "Record a decision owner. Confirm remaining work, specialist demand and actual calendars before forecasting."])
    return "\n".join(lines)


def handover_report(manifest, items, snapshot=None):
    work, edges, _, _, _ = graph(items)
    lines = [f"# {manifest['title']} · refinement handover", "", manifest["milestones"][0]["goal"], "",
             "Proposed status comes from the work files. Check current status and estimates in Jira.",
             "", "| Work | Outcome or enabler | Team | Proposed status | Needs first | Jira |",
             "| --- | --- | --- | --- | --- | --- |"]
    for code, item in sorted(work.items(), key=lambda pair: (pair[1]["priority"], pair[0])):
        row = (snapshot or {}).get(code)
        jira = (f"{row['key']} · {row['status']} · " + ("no vote recorded" if row["estimate"] is None else "estimate recorded")) if row else "unverified"
        lines.append(f"| {code} | {item['title']} | {item['team']} | {item['status']} | {', '.join(sorted(edges[code])) or '—'} | {jira} |")
    lines.extend(["", "## Decisions still needed", ""])
    for item in items:
        for question in item.get("questions", []):
            lines.append(f"- {item['id']} · {item['team']} — {question}")
    lines.extend(["", "## Before committing", "",
                  "1. Confirm business examples and any unresolved rule with the decision owner.",
                  "2. Agree each handoff with the supplier and consumer. Check specialist capacity.",
                  "3. Record the room's scope choice, customer cost, named owner and next check.",
                  "4. Revisit estimates affected by the change in human refinement. Keep existing Jira values until the team decides."])
    return "\n".join(lines)
