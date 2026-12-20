# Use your own idea in Codex

**To use Spec Kit and OpenSpec**, follow the [native setup and prompts](../native/README.md) with `--agent codex`. Launch Codex with `python3 workshop.py agent runs/library-delivery` from the kit folder. The conversation then works inside the selected run.

## Standard workshop without framework installation

Open the repository folder in Codex. Check that you can see `CONSTITUTION.md` and `skills/`. Use one conversation for the whole exercise. Keep the work local and use fictional information. You need no Jira account, API token or GitHub connection.

## Start with one sentence

Replace the quoted request with your idea. If you already have a run, skip setup and tell Codex which folder to use.

> Please initialize a local workshop initiative for “Let readers request delivery of a library book to their home.” Choose a short ID from my request, run the workshop init command and tell me the folder you created. Then act as Business Analyst. Ask the question most likely to change the first release and wait for me. Never estimate or publish.

To create the files yourself, run this command from the repository folder using Python 3.10 or later. Give your idea its own ID and request.

```bash
python3 workshop.py init library-delivery --idea "Let readers request delivery of a library book to their home."
```

This creates a request and an initial `initiative.json` in `runs/library-delivery/`. Omit `--idea` to fill in the request file yourself. Follow the [file guide](../../templates/README.md) to choose a different folder or title.

## Work with the four roles

In Codex CLI or the IDE extension, type `$` to find the local skills or use `/skills`. [OpenAI’s skill guide](https://developers.openai.com/codex/skills/) describes discovery under `.agents/skills/`. Send one prompt at a time. Use your actual folder in every prompt. Skip the first row if the agent has already started the interview.

| Moment | Prompt |
| --- | --- |
| Interview | `$business-analyst Use only runs/library-delivery/input/stakeholder-request.md as stakeholder evidence. Ask the most consequential question and wait.` |
| Frame the release | `$product-manager Use my answers to write the brief in runs/library-delivery. Keep the initiative ID and chosen title. Fill in the release goals in initiative.json. Show one outcome, one measure and one exclusion.` |
| Test a rule | `$business-analyst Write the first capability spec in runs/library-delivery. Give me one boundary case to challenge.` |
| Change a condition | `$business-analyst A new constraint is [your change]. Compare the old and proposed rule, show an example that fails and wait for my correction.` |
| Prepare the handover | `$product-owner Use the reviewed rule. Draft the roadmap and linked backlog in runs/library-delivery. Show one complete story. Do not publish.` |
| Examine dependencies | `$delivery-manager Check the handoffs in runs/library-delivery. Explain which clear stories to discuss first and who is waiting. Do not estimate.` |

If a role does not appear, tell Codex “Read CONSTITUTION.md and skills/business-analyst/SKILL.md. Follow that role for runs/library-delivery. Begin with the stakeholder request alone and wait for my answer.” Substitute the relevant skill file for each role.

## Following the presentation instead?

Use the facilitator’s selected example. If the store wins, run `python3 workshop.py start ecommerce --name live`. Use `runs/live` in the prompts, tell the Product Manager the selected example ID and ask it to create the manifest with the first brief. Reveal information only when the facilitator shares it. The [participant guide](../../workshop/participant-guide.md#follow-the-rooms-vote) lists all three requests.

If you have only a browser, use the [ChatGPT route](../chatgpt/README.md).
