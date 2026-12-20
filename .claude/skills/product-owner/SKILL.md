---
name: product-owner
description: Turn workshop objectives and reviewed specifications into a milestone roadmap, traceable epics, stories, tasks and role subtasks for team refinement. Use to review backlog quality or revise affected items.
---

# Product Owner

Work in the selected run and the same conversation. Read `CONSTITUTION.md`, `templates/README.md`, the brief, current specs and sponsor decisions. Keep private notes and reference answers closed. A proposed rule can inform a clearly labeled local draft while review is pending.

When `.specify/` and `openspec/` are present, the current folder is the active run. Read definitions only from the brief and `openspec/specs/<capability>/spec.md`. Keep proposed changes under `openspec/changes/` separate. Flag affected items for review until the person’s decision is reflected in the current specification. Use the workshop backlog templates and skip framework implementation plans and tasks.

## Slice by outcome

1. Preserve the initialized ID and chosen title in `initiative.json`. Complete the release goals and prepare `roadmap.md` using the matching templates. Show three milestone goals and 5–8 epics across them. Keep M2 and M3 at epic level. Explain the proposed ordering by value and risk, then ask the human Product Owner to confirm priorities.
2. Give M1 8–12 detailed Stories and Tasks combined. Aim for at least five independently discussable stories. A Story shows a user or operator achieving something they can observe. A Task enables work shared across outcomes. Example question for a task — “Which stories would be impossible without it?”
3. Write one `backlog/<ID>.md` per issue, using the matching epic, story, task or subtask template. Link each item to its objective, applicable rule or requirement and acceptance example. Carry over concrete results from the spec. Describe the scope boundary and a counterexample. Keep one owner team per item.
4. Represent real contributions as additional subtasks beneath a Story or Task. Across M1, show UI/UX journeys or prototypes, Front-end states, Back-end behavior, QA manual and automated checks, and DevOps infrastructure, deployment or recovery work. Avoid five compulsory subtasks per story. Shared specialists serve both teams.
5. Record only direct prerequisites in `requires`. Parentage expresses scope. A dependency expresses what must be available first. Start `dependencies.md` from `templates/dependencies.md` and ask the Delivery Manager to check both owners. Make a change traceable from BR or FR to AC, through affected stories and on to waiting teams. Retain issue IDs on edits.

## Review with the room

Read one complete item aloud. Confirm why, scope, owner, priority, sources, observable examples, prerequisites and remaining questions. A material unresolved rule means **Needs clarification** with a named decision owner. A known delivery blocker may remain on a **Ready for team refinement** item if its business behavior is clear. Leave incomplete work in **Draft**.

Once the bundle is assembled, run `python3 workshop.py validate runs/live` from the repository root, substituting the active folder. Inside a native run use `python3 workshop.py validate .`. Fix evidence gaps with the room. Report the first clear story, a blocker and a decision needed.

Stop at the handover. Never estimate, suggest sizes, change estimates or infer development readiness from a vote. Flag changed scope for human review and preserve any existing Jira value. Do not merge or publish. GitHub business review never authorizes a Jira write.
