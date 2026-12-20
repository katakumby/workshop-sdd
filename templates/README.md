# Build one initiative

Copy these patterns into the selected run. Replace the bracketed prompts and illustrative relationships with the room’s decisions. Preserve existing IDs whenever the wording changes. Use English and fictional data. Keep credentials, estimates, voting results and private facilitator notes out of the files.

| File in the run | Starting point | Question the room should be able to answer |
| --- | --- | --- |
| `input/stakeholder-request.md` | Selected request, copied by the start command | What exactly was requested? |
| `product-brief.md` | [Brief](product-brief.md) | Who benefits and who decided the release boundary? |
| `specs/<capability>/spec.md` | [Specification](specification.md) | Which example proves the chosen interpretation? |
| `change-proposal.md` | [Proposal](change-proposal.md) | What breaks under the new rule? |
| `initiative.json` and `roadmap.md` | [Manifest](initiative.json) and [roadmap](roadmap.md) | What is the smallest useful release? |
| `backlog/<ID>.md` | [Epic](epic.md), [Story](story.md), [Task](task.md) or [Subtask](subtask.md) | Why does the work matter? How could a person check it? |
| `dependencies.md` | [Register](dependencies.md) | Who needs what from whom? |

## Sources and decisions

Give each business objective (BO), business rule (BR), functional requirement (FR), non-functional requirement (NFR), success criterion (SC) and acceptance example (AC) its own ID. Start a definition at column one, for example `- **BR-01** A borrower may renew a book once.` Define BOs in the brief and the others in the corresponding capability spec. Use each ID once across the entire initiative. In later files, refer to it in plain text, such as `BR-01`. Use a new number for a new concept. Preserve retired IDs in the change history.

For your own exercise, run `python3 workshop.py start my-initiative` from the repository root and edit the [stakeholder request](stakeholder-request.md) copied to `runs/live/input/`. In your run’s `initiative.json`, set `"scenario": "my-initiative"`, give the initiative its own title and use three distinct release names. This route stays local. Use Alpha, Beta and Shared as fictional team names.

The three supplied examples use `bau-monitoring`, `ecommerce` or `agile-pod-wawelem`. Reserve these identifiers for their respective demonstrations.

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

Aim for 5–8 epics across the three releases and 8–12 combined M1 Stories and Tasks. Add role subtasks where the contribution needs its own handoff. Run `python3 workshop.py validate runs/live` from the repository root after replacing `runs/live` with the chosen path. Then ask a person to challenge an acceptance example and verify the dependencies. Structural validation cannot decide whether the business rule is sound.

See [sources and adaptations](../THIRD_PARTY_NOTICES.md) for the open-source material behind these patterns.

When a Story repeats a specification example, use the exact form `- AC-01 · Given …` from the Story template. The validator compares that quotation with the definition, excluding a trailing source citation such as `(FR-01)`. Keep additional counterexamples on their own lines. A person still checks that the original rule and the examples agree.
