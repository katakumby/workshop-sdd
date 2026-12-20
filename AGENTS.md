# Agile pod Wawelem workshop

Follow [CONSTITUTION.md](CONSTITUTION.md) for all workshop work. Use English and plain language for a room of managers. Keep one conversation for the four roles. Select the matching shared instructions when asked to work as a [Business Analyst](skills/business-analyst/SKILL.md), [Product Manager](skills/product-manager/SKILL.md), [Product Owner](skills/product-owner/SKILL.md) or [Delivery Manager](skills/delivery-manager/SKILL.md).

## During a live exercise

- Work in the one run selected by the facilitator. Read its request and disclosed decisions. Use [the format guide](templates/README.md) and relevant templates as needed. Keep other runs, private notes, examples, generated boards, backstage guides, code containing case fixtures and saved answers closed. Use a recovery example only when the facilitator explicitly switches to it.
- Ask one decision question, then wait. Do not anticipate the next reveal, invent stakeholder responses, generate software or proceed to a later stage unasked. Preserve the room's decisions and name any material open issue.
- The workshop uses its own approval-controlled Jira integration. Do not invoke the pre-existing general Jira Automation skill, other write tools, external agents or automatic publishing. Agents must never type the approval phrase, author a human sign-off or estimate. Credentials are private. Humans operate live commands.
- Use only local output for default demonstrations. For live checks use the named read-only steps in the setup guides at the facilitator's request. Keep runs, plans and exported Jira data outside Git.

## Maintaining the kit

For explicit repository maintenance or rehearsal, the author may inspect cases and tests. Edit skills under `skills/` and keep both native entry points in sync. Use Python 3.10+ and the standard library. Run `python3 -m unittest discover -s tests -v` and `python3 prepare.py` from the root after changes. Keep the approved research and unrelated user files intact.
