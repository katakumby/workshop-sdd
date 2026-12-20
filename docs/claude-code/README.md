# Follow the workshop in Claude Code

Start Claude Code in the repository root, where `CLAUDE.md` and `skills/` are visible. Use one conversation throughout the exercise. The [Claude Code skill guide](https://code.claude.com/docs/en/skills) covers project skills in `.claude/skills/`, linked skill folders and explicit slash commands. The four workshop roles use the same source instructions as Codex.

1. After the vote, use the selected run. If you are starting your own copy, run `python3 workshop.py start ecommerce --name live` from the repository root, replacing `ecommerce` with the winning slug. Choose an unused run name.
2. Check the slash menu for the following commands. Use the workshop copy if two roles share a name.
3. Send each line separately at the corresponding stage. Give answers only as the room reveals them.

```text
/business-analyst The selected scenario is [winning slug]. Use runs/live/input/stakeholder-request.md as the only stakeholder evidence. Ask one high-impact question and wait.
/product-manager Save our agreed outcome, first release and exclusions in the brief and initiative.json under runs/live. Show the measure.
/business-analyst Save a capability specification with a normal case and a boundary. Ask which interpretation is wrong.
```

When a new constraint arrives, give it to the Business Analyst. Ask for the old and new wording and one failing example. Request the room’s correction before moving on.

```text
/product-owner Prepare the three releases and a linked backlog in runs/live. Explain one story and hold any unresolved rule for clarification.
/delivery-manager Validate runs/live. Which two clear stories unlock the most work? Show actual blockers and waiting teams. Leave all estimation to people.
```

Pass along any later capacity change when announced. Ask for two realistic choices, their impact and the remaining uncertainty. Keep all work local. A business review and a review of the exact Jira changes are separate human decisions.

**If discovery fails**, give the direct instruction “Read CONSTITUTION.md and skills/product-owner/SKILL.md. Use that role on runs/live and stay local.” Replace the role as needed. For a participation route without a local setup, use the [ChatGPT guide](../chatgpt/README.md).
