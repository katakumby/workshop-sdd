# Build one initiative

From the repository folder, choose your own initiative ID and describe the outcome in one sentence. Replace both example values.

```bash
python3 workshop.py init library-delivery --idea "Let readers request delivery of a library book to their home."
```

- Use 1–48 lowercase letters or digits, with single hyphens between words. The three IDs `bau-monitoring`, `ecommerce` and `agile-pod-wawelem` belong to presentation examples.
- By default the run folder is `runs/<id>/`. The option `--name practice` creates `runs/practice/` while keeping the same initiative ID. Existing runs are protected.
- Omit `--idea` to fill in the [request prompts](stakeholder-request.md) inside the new run. Use `--title "Library delivery service"` to choose a display title.
- **Preserve the initialized `scenario` value** in the run’s `initiative.json`. It identifies your initiative. Keep the chosen title unless the sponsor changes it. Replace the milestone prompts with three distinct names and goals as you decide the release scope. Keep the IDs M1, M2 and M3.
- For a presentation example started with `start`, the run begins with just the request. Create its manifest from the template when defining the brief and set `scenario` to that example’s ID.

Use the remaining templates in the active run. Replace bracketed prompts and illustrative relationships with your decisions. Keep existing IDs when wording changes. Work locally in English with fictional data. Keep credentials, estimates, voting results and private facilitator notes out of the files.

## Choose the files for your run

The table gives the standard workshop paths. If you initialized with `--agent codex` or `--agent claude`, replace the specification and proposal rows with these paths. All other rows stay the same.

- Spec Kit writes the single current specification to `openspec/specs/<capability>/spec.md`. Give it `SPECIFY_FEATURE_DIRECTORY=openspec/specs/<capability>`. The [native specification](native-specification.md) illustrates the shared format. Replace every library detail with your own evidence. Keep the top-level `specs/` folder absent.
- OpenSpec's `workshop` schema writes `openspec/changes/<change>/proposal.md` and an accompanying [proposed revision](native-change.md) in `openspec/changes/<change>/specs/<capability>/spec.md`. Retain the complete block and every scenario for each modified requirement. The proposed revision stays separate until a person reviews it and requests a local update.
- Inside a native run the current folder is already the initiative. Use `python3 workshop.py validate .` after the backlog is ready. From the kit folder, see the [native walkthrough](../docs/native/README.md).

| File in the run | Starting point | Question the room should be able to answer |
| --- | --- | --- |
| `input/stakeholder-request.md` | Your idea, blank prompts or a presentation example | What exactly was requested? |
| `product-brief.md` | [Brief](product-brief.md) | Who benefits and who decided the release boundary? |
| `specs/<capability>/spec.md` | [Specification](specification.md) | Which example proves the chosen interpretation? |
| `change-proposal.md` | [Proposal](change-proposal.md) | What breaks under the new rule? |
| `initiative.json` and `roadmap.md` | [Manifest](initiative.json) and [roadmap](roadmap.md) | What is the smallest useful release? |
| `backlog/<ID>.md` | [Epic](epic.md), [Story](story.md), [Task](task.md) or [Subtask](subtask.md) | Why does the work matter? How could a person check it? |
| `dependencies.md` | [Register](dependencies.md) | Who needs what from whom? |

## Sources and decisions

Give each business objective (BO), business rule (BR), functional requirement (FR), non-functional requirement (NFR), success criterion (SC) and acceptance example (AC) its own ID. Start a definition at column one, for example `- **BR-01** A borrower may renew a book once.` Define BOs in the brief and the others in the corresponding capability spec. Use each ID once across the entire initiative. In later files, refer to it in plain text, such as `BR-01`. Use a new number for a new concept. Preserve retired IDs in the change history.

## Issue files

Name the file after the ID, such as `STORY-01.md`. Place one JSON object between the two lines of three hyphens. Use double quotes, actual arrays and no comments or trailing commas. Keep the four body headings in the supplied order for readability. No extra metadata is needed.

| Header | Meaning |
| --- | --- |
| `id`, `type`, `title` | Use EPIC, STORY, TASK or SUB with a number of at least two digits. Use the corresponding type from its template. |
| `milestone`, `parent` | M1, M2 or M3. Epics omit parent. Stories and Tasks belong to an Epic. Subtasks belong to a Story or Task in the same milestone. Only M1 is detailed. |
| `team`, `roles` | One accountable team, Alpha, Beta or Shared. List one or more contributors from Front-end, Back-end, QA, UI/UX and DevOps. |
| `priority` | Positive integer for the Product Owner’s order. The first priority is 1. This number never represents effort. |
| `status`, `questions` | Start in Draft. Material unanswered questions require **Needs clarification** and a nonempty array of questions with decision owners. For **Ready for team refinement**, use an empty array or omit it and record any nonblocking discussion in the body. |
| `requires` | Direct prerequisite IDs. If B needs A, B lists A and the register shows A → B. Use an empty array when none apply. Do not copy parentage into this list. |
| `refs` | IDs defined in the brief and specs. Include an AC reference on every refinement-ready Story. |

Aim for 5–8 epics across the three releases and 8–12 combined M1 Stories and Tasks. Add role subtasks where the contribution needs its own handoff. Run `python3 workshop.py validate runs/library-delivery` from the repository root using your actual folder. Then ask a person to challenge an acceptance example and verify the dependencies. Structural validation cannot decide whether the business rule is sound.

See [sources and adaptations](../THIRD_PARTY_NOTICES.md) for the open-source material behind these patterns.

When a Story repeats a specification example, use the exact form `- AC-01 · Given …` from the Story template. The validator compares that quotation with the definition, excluding a trailing source citation such as `(FR-01)`. Keep additional counterexamples on their own lines. A person still checks that the original rule and the examples agree.
