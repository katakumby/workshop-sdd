# Start with your own initiative

Turn a stakeholder request into a rule, a testable example and a backlog your team can refine. Use your own idea in one sentence. Replace confidential information with fictional details.

**Using ChatGPT in a browser?** Open the [ChatGPT prompts](docs/chatgpt/README.md) and paste your request. You can do the exercise entirely in chat.

## Start in Codex or Claude Code

Download and extract the GitHub ZIP or clone the repository. Open the folder in [Codex](docs/codex/README.md) or [Claude Code](docs/claude-code/README.md). With Python 3.10 or later installed, you can start by asking the agent directly. Replace the quoted sentence with your idea.

> Start a local initiative for “Let readers request delivery of a library book to their home.” Choose a short ID, initialize the files and tell me which folder you created. Act as Business Analyst. Ask the question most likely to change the first release, then wait. Never estimate or publish.

### Or use the terminal

Run this from the repository folder. Replace both the ID and the request.

```bash
python3 workshop.py init library-delivery --idea "Let readers request delivery of a library book to their home."
```

This creates two files in `runs/library-delivery/`.

- `input/stakeholder-request.md` contains your idea. Omit `--idea` if you prefer filling it in privately.
- `initiative.json` keeps your ID and title. The Product Manager fills in the three release goals with you.

Choose a new ID for each initiative. To retry the same idea in a separate folder, add `--name practice`. Existing work is protected. The files in `runs/` stay local and are ignored by Git.

## Continue the conversation

1. Ask the **Business Analyst** to interview you about the request, one question at a time.
2. Ask the **Product Manager** to define the first useful release. Test a rule with the analyst and change one condition.
3. Ask the **Product Owner** to turn the revised specification into work the team can refine.
4. Ask the **Delivery Manager** to trace the dependencies and identify which stories to discuss first. People own all estimates.

Follow the [participant guide](workshop/participant-guide.md#try-your-own-initiative) for the next prompts and the [file guide](templates/README.md) for validation and handover.

## Optional presentation examples

Following the Agile pod Wawelem workshop? Run `python3 workshop.py examples` to list the [sample requests](workshop/participant-guide.md#follow-the-rooms-vote). For the online store, run `python3 workshop.py start ecommerce --name live`. You can start your own initiative even if the examples folder is absent.

The participant kit runs locally. The facilitator keeps the worked answers and live integrations separately. See the [four role instructions](skills/) and [open-source credits](THIRD_PARTY_NOTICES.md).
