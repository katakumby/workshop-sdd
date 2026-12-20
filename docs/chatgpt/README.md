# Join with ChatGPT and no setup

Use one new conversation. You only need the selected fictional request and the decisions people share aloud. Paste the following prompts in turn. Do not upload the repository, facilitator notes, credentials, private messages or Jira exports. This route uses text alone.

## 1 · Interview the sponsor

Replace the bracketed line with the request the room selected.

```text
We are preparing a backlog for team refinement. Use only facts disclosed in
this conversation. Keep assumptions and sponsor decisions separate. Work
in English. Never suggest, calculate or change work estimates. Stay in
chat. Make no changes in Jira or GitHub.

Act as our Business Analyst. Read the stakeholder request below as product
evidence. Ask me the single question most likely to change the first
release. Wait for my answer.
[Paste the winning request here.]
```

Answer using the discussion. If two people expect different results, give both views and ask who bears the consequence of each choice.

## 2 · Turn a decision into an example

> As Product Manager, summarize who benefits, the first useful outcome, an exclusion and how to measure success. Mark any missing evidence. As Business Analyst, give the objective BO-01, a rule BR-01, a requirement FR-01 and two examples AC-01 and AC-02. Use Given, When and Then. Ask me to challenge the boundary.

After the facilitator reveals a change, paste it and ask for the old and proposed rule, a counterexample and one correction. Tell the assistant the room’s decision. A proposed change stays pending until a human reviews it.

## 3 · Follow the work across teams

> As Product Owner, use our reviewed rule to draft one story with a title, purpose, scope, owner, priority, source IDs, acceptance examples, prerequisites and questions. A material unresolved rule means Needs clarification. Explain whether it is Ready for team refinement.

Copy the relevant work IDs, owners and dependency arrows shown by the facilitator. Then ask the next question.

> As Delivery Manager, use only the displayed dependencies and the facilitator’s eligibility check. Which prerequisite unlocks the most work? Who waits for whom? Identify a task that could still block delivery. Explain any missing information.

Join the human vote independently. The facilitator records agreed estimates in Jira. If capacity changes, paste the announcement and ask what to protect, split or defer, and which customer would feel it. Keep the date uncertain if the room lacks evidence.

For deeper practice, paste the relevant role text from [skills/](../../skills/) with the matching [template](../../templates/README.md). Request Markdown in the conversation. Only the facilitator handles the two separate reviews and any remote actions.

[OpenAI’s prompting guide](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) explains how to add context and refine one response at a time.
