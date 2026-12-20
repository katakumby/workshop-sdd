# Join with ChatGPT and no setup

Start a new conversation with one sentence about your idea. Replace any sensitive details with fictional ones. To follow the presentation, use the [selected example request](../../workshop/participant-guide.md#follow-the-rooms-vote) instead. Paste the following prompts in turn. Do not upload the repository, facilitator notes, credentials, private messages or Jira exports. This route uses text alone.

## 1 · Interview the sponsor

Replace the last line with your own stakeholder request.

```text
We are preparing a backlog for team refinement. Use only facts disclosed in
this conversation. Keep assumptions and sponsor decisions separate. Work
in English. Never suggest, calculate or change work estimates. Stay in
chat. Make no changes in Jira or GitHub.

Act as our Business Analyst. Read the stakeholder request below as product
evidence. Ask me the single question most likely to change the first
release. Wait for my answer.
Let readers request delivery of a library book to their home.
```

Answer as the sponsor or use the facts disclosed in the room. If two people expect different results, give both views and ask who bears the consequence of each choice.

## 2 · Turn a decision into an example

> As Product Manager, summarize who benefits, the first useful outcome, an exclusion and how to measure success. Mark any missing evidence. As Business Analyst, give the objective BO-01, a rule BR-01, a requirement FR-01 and two examples AC-01 and AC-02. Use Given, When and Then. Ask me to challenge the boundary.

Introduce a new condition or use the facilitator’s change. For the library example, suppose a reader must show their library card in person. Ask for the old and proposed rule, a counterexample and one correction. Tell the assistant what you decide. A proposed change stays pending until a human reviews it.

## 3 · Follow the work across teams

> As Product Owner, use our reviewed rule to draft one story with a title, purpose, scope, owner, priority, source IDs, acceptance examples, prerequisites and questions. A material unresolved rule means Needs clarification. Explain whether it is Ready for team refinement.

Give the assistant any known prerequisites and owners. If you have only one story, ask what information the team still needs.

> As Delivery Manager, use only the dependencies and owners we have established. Which prerequisite unlocks the most work? Who waits for whom? Identify a task that could still block delivery. Explain any missing information.

If capacity changes, describe the constraint and ask what to protect, split or defer, and which customer would feel it. Leave dates open when evidence is missing. During the presentation, people vote independently. Only a human records agreed estimates in Jira.

For deeper practice, paste the relevant role text from [skills/](../../skills/) with the matching [template](../../templates/README.md). Request Markdown in the conversation. Only the facilitator handles the two separate reviews and any remote actions.

[OpenAI’s prompting guide](https://help.openai.com/en/articles/10032626-prompt-engineering-best-practices-for-chatgpt) explains how to add context and refine one response at a time.
