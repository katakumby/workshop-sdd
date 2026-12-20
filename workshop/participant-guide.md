# What would your team ask on Monday?

**Agile pod Wawelem · 60-minute workshop**

Choose an initiative and help turn one promise into work a team can discuss. A facilitator runs the agent. Join by speaking, using paper or following in [ChatGPT](../docs/chatgpt/README.md), [Codex](../docs/codex/README.md) or [Claude Code](../docs/claude-code/README.md). No account is necessary to vote. Use fictional information only.

## Try your own initiative

Take one request from your week and rewrite it with fictional names and data. For a browser-only exercise, use the [ChatGPT prompts](../docs/chatgpt/README.md) with that request. To keep the work in files, open the repository folder in Codex or Claude Code. With Python 3.10 or later, run the following command from that folder.

```bash
python3 workshop.py start my-initiative
```

Replace the prompts in `runs/live/input/stakeholder-request.md` with your request. If `live` already exists, add `--name practice` and use `runs/practice` throughout. Start one conversation with this prompt.

> As Business Analyst, use only runs/live/input/stakeholder-request.md as stakeholder evidence. The scenario is my-initiative. Ask me the question most likely to change the first release, then wait. Keep all work local. Never estimate.

After your answer, ask the Product Manager for a brief. Ask the Business Analyst to write one rule and test it with a normal case and an exception. Change one condition and ask which example now fails. Have the Product Owner draft a linked story and the Delivery Manager identify who is waiting for it.

For a complete exercise, follow the [file guide](../templates/README.md), then run `python3 workshop.py validate runs/live` and `python3 workshop.py handover runs/live`. The built-in team roster and capacity assumptions are fictional. This route needs no GitHub or Jira connection. Keep private information out of files and AI prompts.

## Follow the room’s vote

| Vote | Your stakeholder asks |
| --- | --- |
| [A · Inbox](../examples/bau-monitoring/input/stakeholder-request.md) | “Monitor our team inbox, identify incidents and create a Jira issue for the responsible role.” |
| [B · Store](../examples/ecommerce/input/stakeholder-request.md) | “Sell personalized premium water bottles online and let customers track their orders.” |
| [C · Events](../examples/agile-pod-wawelem/input/stakeholder-request.md) | “Manage registrations and cancellations, then automatically offer empty seats to people on the waiting list.” |

## Make two decisions with your neighbors

**First, challenge a business rule.** Take a minute to find two reasonable interpretations of the request. Whose experience changes? Ask the sponsor one question. Agree on a rule and test it at the boundary.

> Given ______, when ______, then a person can observe ______.  
> We chose this because ______. The person who can change this decision is ______.

When a new constraint arrives, read the same example again. Which words have to change? A person reviews the final business revision. A separate review covers the exact proposed Jira changes.

**Then, protect one outcome under pressure.** Find the prerequisite, its supplier and the team waiting for it. Decide what to protect, split or defer. Explain who pays the cost and which piece of evidence could change your mind.

> We will protect ______, defer or split ______, and ask ______ to check ______.

## Join refinement

Read one story. Can you explain its purpose, scope, team, priority, source rule, example, dependencies and remaining questions? A delivery blocker can be known while the story is ready for discussion. If an unresolved business rule changes the answer, name the decision owner and leave the item in **Needs clarification**.

For Planning Poker, agree a scale with the people doing the work. Vote privately and reveal together. Ask what different assumptions explain the spread. Vote again once if useful. A human records consensus in Jira. Leave the field blank when people disagree. AI never estimates work. A vote has no effect on delivery status.

**Take away one habit.** Next time a requirement changes, ask someone to show the example that changed and the team waiting on it.
