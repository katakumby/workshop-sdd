# Use your own idea in Claude Code

**To use Spec Kit and OpenSpec**, follow the [native setup and prompts](../native/README.md) with `--agent claude`. Launch Claude Code with `python3 workshop.py agent runs/library-delivery` from the kit folder. The conversation then works inside the selected run.

## Standard workshop without framework installation

Start Claude Code in the repository folder, where `CLAUDE.md` and `skills/` are visible. Use one conversation and fictional information. The exercise works locally without Jira or GitHub.

## Start with one sentence

Replace the quoted request with your idea. If you already have a run, skip setup and tell Claude Code which folder to use.

> Please initialize a local workshop initiative for “Let readers request delivery of a library book to their home.” Choose a short ID from my request, run the workshop init command and tell me which folder you created. Then act as Business Analyst. Ask the question most likely to change the first release and wait for me. Never estimate or publish.

To create the files yourself, run this command from the repository folder with Python 3.10 or later. Replace both the ID and the request.

```bash
python3 workshop.py init library-delivery --idea "Let readers request delivery of a library book to their home."
```

This creates a request and an initial `initiative.json` in `runs/library-delivery/`. Omit `--idea` to complete the request file yourself. The [file guide](../../templates/README.md) explains how to choose a different folder or title.

## Work with the four roles

Check the slash menu for the workshop roles. The [Claude Code skill guide](https://code.claude.com/docs/en/skills) covers project skills in `.claude/skills/`. Send each line separately, replacing `runs/library-delivery` with the actual run folder. Skip the interview prompt if it has already begun.

```text
/business-analyst Use runs/library-delivery/input/stakeholder-request.md as the only stakeholder evidence. Ask one high-impact question and wait.
/product-manager Save the brief in runs/library-delivery. Keep the initiative ID and chosen title. Fill in the release goals in initiative.json. Show one outcome, one measure and one exclusion.
/business-analyst Save a capability specification with a normal case and a boundary. Ask which interpretation is wrong.
```

Introduce a change of your own. Ask the Business Analyst to show the old and proposed rule and one failing example. Correct the wording before moving on.

```text
/product-owner Prepare three releases and a linked backlog in runs/library-delivery. Explain one story and hold any unresolved rule for clarification.
/delivery-manager Validate runs/library-delivery. Which clear stories unlock the most work? Show actual blockers and waiting teams. Leave all estimation to people.
```

If a role does not appear, tell Claude Code “Read CONSTITUTION.md and skills/business-analyst/SKILL.md. Use that role on runs/library-delivery and stay local.” Replace the role as needed.

## Following the presentation instead?

Use the facilitator’s selected example. If the store wins, run `python3 workshop.py start ecommerce --name live`. Substitute `runs/live` throughout and tell the Product Manager to create the manifest with the selected example ID. Give answers only as the room reveals them. Find the [three example requests](../../workshop/participant-guide.md#follow-the-rooms-vote) in the participant guide.

If you have only a browser, use the [ChatGPT guide](../chatgpt/README.md).
