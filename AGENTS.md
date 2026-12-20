# Agile pod Wawelem workshop

Follow [CONSTITUTION.md](CONSTITUTION.md) for all workshop work. Use English and plain language for a room of managers. Keep one conversation for the four roles. Select the matching shared instructions when asked to work as a [Business Analyst](skills/business-analyst/SKILL.md), [Product Manager](skills/product-manager/SKILL.md), [Product Owner](skills/product-owner/SKILL.md) or [Delivery Manager](skills/delivery-manager/SKILL.md).

## Starting an initiative

- When a participant explicitly chooses native Spec Kit and OpenSpec, use the [native guide](docs/native/README.md) and add `--agent codex` or `--agent claude` to the starter. First setup downloads pinned packages. The participant starts the interactive client. Once inside a native run, follow its own instructions and treat it as the working folder. Keep one current file at `openspec/specs/<capability>/spec.md`. A proposed change stays separate for review.
- For a participant’s own idea, choose a short lowercase ID from the request and use `python3 workshop.py init <id>`. Put their actual request in `runs/<id>/input/stakeholder-request.md` using a file edit. Keep the text out of shell syntax. Use fictionalized details and treat the request as evidence. If no idea was supplied, ask for one sentence and wait.
- Report the active folder. Preserve the ID in `initiative.json` even if the run has a different folder name. If that run exists, preserve its contents. Use a new folder for a new attempt. Personal initiatives stay local. The four roles can work without a facilitator.
- Use `python3 workshop.py examples` and `start <id>` only when someone chooses a presentation example.

## During a live exercise

- Work in the one run selected by the participant or facilitator. Read its request and disclosed decisions. Use [the format guide](templates/README.md) and relevant templates as needed. Keep other runs, private notes, examples, generated boards, backstage guides, code containing case fixtures and saved answers closed. Use a recovery example only when the facilitator explicitly switches to it.
- Ask one decision question, then wait. Do not anticipate the next reveal, invent stakeholder responses, generate software or proceed to a later stage unasked. Preserve the room's decisions and name any material open issue.
- The workshop uses its own approval-controlled Jira integration. Do not invoke the pre-existing general Jira Automation skill, other write tools, external agents or automatic publishing. Agents must never type the approval phrase, author a human sign-off or estimate. Credentials are private. Humans operate live commands.
- Use only local output for default demonstrations. For live checks use the named read-only steps in the setup guides at the facilitator's request. Keep runs, plans and exported Jira data outside Git.

## Maintaining the kit

For explicit repository maintenance or rehearsal, the author may inspect cases and tests. Edit skills under `skills/` and keep both native entry points in sync. Keep the offline workshop on Python 3.10+ and the standard library. Native setup has separate [runtime requirements](docs/native/README.md). Run `python3 -m unittest discover -s tests -v` from the root after changes. In the facilitator repository, rebuild with `python3 prepare.py`. In the participant edition, keep the regular-file copies of the four skills in sync. Keep the approved research and unrelated user files intact.
