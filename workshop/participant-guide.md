# What would your team ask on Monday?

**Agile pod Wawelem · 60-minute workshop**

Turn one request into a promise your team can test. Use your own idea, or [follow the live workshop](#follow-the-rooms-vote). Use fictional names and data. Keep credentials and internal documents private.

## Try your own initiative

Start with one sentence about a problem or a desired outcome. With only a browser, paste it into the [ChatGPT prompts](../docs/chatgpt/README.md). To work in files, open the repository folder in [Codex](../docs/codex/README.md) or [Claude Code](../docs/claude-code/README.md). Use one conversation for all four roles.

**Using Spec Kit and OpenSpec?** Follow the [native setup and prompts](../docs/native/README.md) before the event. Use that guide for the specification and proposed change. The steps below use the Python-only route.

**Ask the agent to start for you.** Replace the quoted sentence with your own idea.

> Start a local initiative for this request — “Let readers request delivery of a library book to their home.” Choose a short ID based on my idea and use the workshop init command. Tell me the folder you created. As Business Analyst, ask the question most likely to change the first release, then wait. Keep all work local. Never estimate.

**Or start it yourself.** With Python 3.10 or later, run the following command from the repository folder. Replace both `library-delivery` and the quoted request.

```bash
python3 workshop.py init library-delivery --idea "Let readers request delivery of a library book to their home."
```

This creates `runs/library-delivery/input/stakeholder-request.md` and `runs/library-delivery/initiative.json`. Omit `--idea` to fill in the request privately in the file. To try a second version without overwriting the first, add `--name practice` and use `runs/practice` in your prompts.

> As Business Analyst, use only runs/library-delivery/input/stakeholder-request.md as stakeholder evidence. Ask the question most likely to change the first release, then wait. Keep all work local. Never estimate.

**After the first question**, answer as the sponsor. Ask the Product Manager to describe the smallest useful release. Ask the Business Analyst to write one rule, an ordinary example and an exception. Change one condition and see which example fails. Have the Product Owner draft a linked story and the Delivery Manager identify who is waiting for it.

For a complete exercise, follow the [file guide](../templates/README.md). Once the specifications, roadmap, work items and dependencies exist, check the handover using your own folder.

```bash
python3 workshop.py validate runs/library-delivery
python3 workshop.py handover runs/library-delivery
```

The exercise uses fictional teams and capacity assumptions. Your initiative stays local and requires no Jira or GitHub connection.

## Follow the room’s vote

The three requests below are optional presentation examples. The facilitator runs the agent. Join by speaking, using paper or following on your laptop. If the store wins, for example, run `python3 workshop.py start ecommerce --name live` and use `runs/live` for the group exercise. Leave your own initiative in its original folder.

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
