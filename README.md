# Agile pod Wawelem participant kit

Use AI to turn one stakeholder request into a business rule, a testable example and a backlog your team can refine. Start with one anonymized sentence. Keep customer data, confidential documents and credentials out of the exercise.

## Try it in your browser

Open [the ChatGPT prompts](docs/chatgpt/README.md) and paste your own request into a new conversation. No installation or Jira access is needed.

## Start your own initiative with Codex or Claude Code

Choose **Code** and **Download ZIP** on GitHub, then extract the archive. If you use Git, run the following commands instead.

```bash
git clone https://github.com/katakumby/workshop-sdd.git
cd workshop-sdd
```

Open the extracted or cloned folder. With Python 3.10 or later, run this command from the folder.

```bash
python3 workshop.py start my-initiative
```

Replace the prompts in `runs/live/input/stakeholder-request.md` with your request. In [Codex](docs/codex/README.md) or [Claude Code](docs/claude-code/README.md), start one conversation.

> As Business Analyst, use only runs/live/input/stakeholder-request.md as stakeholder evidence. Ask the question most likely to change the first release, then wait. Keep all work local. Never estimate.

Use the [participant guide](workshop/participant-guide.md#try-your-own-initiative) for the next steps. An existing run is never overwritten. Add `--name practice` for another run and use `runs/practice` in your prompts.

## What to keep after the session

Keep one current specification per capability. When someone changes a rule, ask the agent to find the example that fails and identify the affected stories. A person reviews the change and the delivery team owns estimates.

Explore the [four role instructions](skills/), [reusable templates](templates/README.md), [three sample requests](workshop/participant-guide.md#follow-the-rooms-vote) and [open-source credits](THIRD_PARTY_NOTICES.md). This participant edition works locally. The facilitator keeps the worked answers and live integrations separately.
