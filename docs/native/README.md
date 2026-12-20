# Use Spec Kit and OpenSpec with your own idea

Spec Kit helps you write the first specification. OpenSpec shows how a proposed change would affect that same specification. The four workshop roles use the result to prepare a backlog for team refinement.

## Set up before the session

- Python 3.11+ with either `uv` or the standard `venv`, `pip` and `ensurepip` tools
- Node.js 22.20+, npm 9+ and internet access for the first install
- Codex CLI or Claude Code, installed and signed in for the conversation. Setup itself needs no agent or Jira credentials.

From the kit folder, run **one** of these commands. Replace the ID and sentence with your own fictional initiative.

**Codex**

```bash
python3 workshop.py init library-delivery --agent codex --idea "Let readers request a library book at home."
```

**Claude Code**

```bash
python3 workshop.py init library-delivery --agent claude --idea "Let readers request a library book at home."
```

To prepare before the vote, you can run `python3 workshop.py native-install` without creating an initiative. This also restores missing tools after moving a checkout. The normal `init` and `start` commands with `--agent` perform setup automatically.

The kit installs `specify-cli==1.5.1` and `@fission-ai/openspec@2.4.1` once per checkout in `.workshop/` and initializes both inside each run. Add `--title "Library delivery"` for a display name or `--name practice` for a fresh attempt in `runs/practice`. Existing runs are protected.

**Following the presentation?** If the store wins, use `python3 workshop.py start ecommerce --agent codex --name live` or substitute `claude`. Use `runs/live` below and tell the Product Manager to create the manifest with the ID `ecommerce`. Disclose only the facts the facilitator shares.

**Offline option.** Omit `--agent` for the [standard workshop](../../templates/README.md) with Python 3.10 or later. This route uses the workshop templates and four roles without installing either framework.

## Check the run and open your agent

Run both commands yourself from the kit folder. Substitute your actual run folder throughout.

```bash
python3 workshop.py native-check runs/library-delivery
python3 workshop.py agent runs/library-delivery
```

The first command checks Spec Kit integration and runs strict OpenSpec validation. An empty result is expected before the interview. The second opens the selected CLI inside the run with both tools available. Keep one conversation. All paths in it start at the run folder.

Spec Kit already has the current `CONSTITUTION.md` at `.specify/memory/constitution.md`. Skip constitution generation. Changes require human review.

## Send one prompt at a time

Use the prompts below in Codex. In Claude Code, replace the leading `$` with `/`, for example `/speckit-specify`. Wait for each response and decide what to accept before going on.

1. **Interview** — `$business-analyst Read input/stakeholder-request.md. Ask the one question that could most change the first release, then wait.`
2. **Scope** — `$product-manager Use my answers to write product-brief.md and update initiative.json. Show one objective, how we could measure it and one exclusion.`
3. **First specification** — `$speckit-specify SPECIFY_FEATURE_DIRECTORY=openspec/specs/library-delivery Use the agreed brief and decisions to specify the first journey. Follow the workshop template, preserve source IDs and show a boundary example. Leave material decisions open for me.`
4. **Clarify** — `$speckit-clarify Challenge the boundary in the current specification. Ask one question and wait. Preserve workshop IDs and OpenSpec headings when recording my answer.`
5. **Propose a change** — `$openspec-propose Use the workshop schema. The sponsor now requests [your change]. Compare the previous and proposed rule, show an example whose result changes and identify affected teams. Leave the baseline unchanged and stop for review.`

Replace `library-delivery` in the specification path with your initiative ID, even when the run has a different name. For a second capability use a short name such as `SPECIFY_FEATURE_DIRECTORY=openspec/specs/delivery`. Spec Kit stores the active path in `.specify/feature.json` for clarification. Each capability has one current file at `openspec/specs/<capability>/spec.md`. Avoid a conflicting top-level `specs/` folder.

## Review before handover

The local `workshop` schema produces two documents per proposed change to one capability.

- `openspec/changes/<change>/proposal.md` explains the decision and its impact.
- `openspec/changes/<change>/specs/<capability>/spec.md` shows the proposed requirement changes.

Ask what happens to the same person under each rule. Request corrections, repeat `native-check` from the kit folder and confirm it checked the expected specification and change. **Keep the current specification unchanged until a person reviews the exact revision and requests the local update.** Then ask the Business Analyst to update the agreed rule and examples. Stop at review even if an upstream tool offers to implement or archive. Personal exercises stay local. Live GitHub review and human approval of an exact Jira batch are separate decisions.

6. **Backlog** — `$product-owner Use the reviewed specification to prepare the roadmap, linked backlog and dependencies. Show one complete story. Flag unresolved rules for clarification.`
7. **Handover** — `$delivery-manager Check the handoffs. Show who is waiting and which two to five stories we should discuss first in Planning Poker. Leave all estimates to people.`

Once the backlog is complete, run `python3 workshop.py validate runs/library-delivery` from the kit folder or `python3 workshop.py validate .` inside the run. The checks cover structure and links. People decide whether the examples are right and the work is **Ready for team refinement**.

## If setup stops

- Check `python3 --version`, `node --version` and `npm --version`. If Python lacks the tools to create an environment, install [uv](https://docs.astral.sh/uv/getting-started/installation/) or use a Python distribution with `venv` and `ensurepip`.
- Check access to PyPI and the npm registry. Retry the original command if setup stopped before the run was created. To keep an existing run, use a fresh folder with `--name practice`.
- If a check fails, compare the named specification or change with the examples in [the file guide](../../templates/README.md). For duplicate specifications, compare the two files and ask the owner which content to keep.
- The workshop checks the [Spec Kit integration](https://github.github.io/spec-kit/integrations/codex.html) and runs [OpenSpec strict validation](https://openspec.dev/docs/cli). A clean check does not grant human approval.

Maintainers can run `python3 -m unittest discover -s tests -v` offline. Set `WORKSHOP_NATIVE_TEST=1` for the same command to install both tools in a temporary kit and exercise both integrations, a proposed change, backlog checks and an invalid revision. This test never launches a paid agent or connects to Jira.
