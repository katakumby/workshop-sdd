# Follow the workshop in Codex

Use one conversation in a local copy of the workshop folder. You can participate in the business discussion without a Jira account, API token or GitHub connection. The facilitator handles any live publication.

## Before the vote

1. Open the repository root in Codex. Check that you can see `CONSTITUTION.md` and `skills/`. Use the project’s four local role instructions. Leave unrelated automation and connectors idle.
2. In Codex CLI or the IDE extension, type `$` to find the local skills or use `/skills`. If a role does not appear, use the direct file prompt below. [OpenAI’s skill guide](https://developers.openai.com/codex/skills/) describes project discovery under `.agents/skills/`, including linked skill directories.
3. After the vote, use the facilitator’s start command in the repository root. For example, if the store wins, run `python3 workshop.py start ecommerce --name live`. Use the selected slug and an unused run name. If someone already started the run, use that folder.

## One conversation

Send one prompt at a time. Replace `runs/live` if you chose a different folder.

| Moment | Prompt |
| --- | --- |
| Interview | `$business-analyst The selected scenario is [winning slug]. Use only runs/live/input/stakeholder-request.md as stakeholder evidence. Ask the most consequential question and wait.` |
| Frame the release | `$product-manager Use the sponsor’s answers in this chat. Save the brief and initiative.json in runs/live. Show one outcome, one measure and one exclusion.` |
| Test a rule | `$business-analyst Write the first capability spec in runs/live. Give the room one boundary case to challenge.` |
| After a new constraint | `$business-analyst Show the prior rule and changed example. Draft a local proposal. Wait for the reviewer’s correction.` |
| Prepare the handover | `$product-owner Use the reviewed rule. Draft the roadmap and linked backlog in runs/live. Show one complete story. Do not publish.` |
| Examine dependencies | `$delivery-manager Check the handoffs in runs/live. Explain the first two candidates for human Planning Poker and their actual blockers. Do not estimate.` |

When the facilitator announces a constraint, repeat it to the Delivery Manager and ask which customer outcome could still be protected. Finish with one open question and its owner. No role may write to Jira or make a delivery commitment.

**Fallback prompt** — “Read CONSTITUTION.md and skills/business-analyst/SKILL.md. Follow that role for runs/live. Begin with the stakeholder request alone and wait for my answer.” Substitute the relevant folder for the next role. If you have only a browser, use the [ChatGPT route](../chatgpt/README.md).
