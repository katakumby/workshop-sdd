# Open-source acknowledgments

The workshop reuses selected structures and working practices from four MIT-licensed projects. The local role instructions and templates are standalone adaptations. No upstream CLI, plugin, default workflow or runtime is installed. Running either upstream validator against these adaptations would require translating the workshop format to that tool’s native schema.

| Project and pinned source | Material used here | Local changes | License |
| --- | --- | --- | --- |
| GitHub Spec Kit v1.5.1 · [feature template](https://github.com/github/spec-kit/blob/76b80b5f439b7413978c2b28c752a09f92918b3e/templates/spec-template.md) · [living specifications](https://github.com/github/spec-kit/blob/76b80b5f439b7413978c2b28c752a09f92918b3e/docs/how-to/persisting-specs.md) | [Capability specification](templates/specification.md) | Keep prioritized user journeys, independent tests, exceptions, requirements, entities, outcome measures and assumptions. Add decision owners and stable cross-document IDs. Stop at refinement. | [MIT · GitHub, Inc.](licenses/spec-kit.txt) |
| Fission AI OpenSpec · [spec-driven schema](https://github.com/Fission-AI/OpenSpec/blob/b63cc4fb9a9c57b3685d2189113107eefca8ffcb/schemas/spec-driven/schema.yaml) | [Change proposal](templates/change-proposal.md) | Use the four categories of change in review. Maintain the capability text in one place. Git preserves previous revisions. | [MIT · FISSION AI INC](licenses/openspec.txt) |
| PM Skills · [PRD](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/create-prd/SKILL.md) · [Why–What–Acceptance](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/wwas/SKILL.md) · [test scenarios](https://github.com/phuryn/pm-skills/blob/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef/pm-execution/skills/test-scenarios/SKILL.md) | [Product Manager](skills/product-manager/SKILL.md), [Product Owner](skills/product-owner/SKILL.md), [brief](templates/product-brief.md) and [story](templates/story.md) | Reduce the brief to a release decision. Separate the story’s purpose and scope. Add prerequisites, counterexamples and unresolved questions. Leave all estimation to people. | [MIT · Pawel Huryn](licenses/pm-skills.txt) |
| Agentic PMO · [elicitation](https://github.com/link7373/agentic-pmo/blob/9e2d4b9542f89163305a94d327f6bcbf7e87b6a2/.claude/skills/elicit-requirements/SKILL.md) · [coordination](https://github.com/link7373/agentic-pmo/blob/9e2d4b9542f89163305a94d327f6bcbf7e87b6a2/.claude/skills/coordinate-program/SKILL.md) · [capacity plan](https://github.com/link7373/agentic-pmo/blob/9e2d4b9542f89163305a94d327f6bcbf7e87b6a2/templates/capacity-plan.md) | [Business Analyst](skills/business-analyst/SKILL.md), [Delivery Manager](skills/delivery-manager/SKILL.md) and [dependency register](templates/dependencies.md) | Use one conversation, owners at both ends of a dependency and separate measures of supply and demand. Surface missing evidence and keep delivery blockers visible in refinement. | [MIT · Colin Beck](licenses/agentic-pmo.txt) |

## Reproducing the source review

Every source link above names the commit inspected. The following pins also identify the original `LICENSE` texts distributed in [licenses/](licenses/). Preserve them and this notice in redistributed copies.

- [github/spec-kit](https://github.com/github/spec-kit/tree/76b80b5f439b7413978c2b28c752a09f92918b3e) at `76b80b5f439b7413978c2b28c752a09f92918b3e`
- [Fission-AI/OpenSpec](https://github.com/Fission-AI/OpenSpec/tree/b63cc4fb9a9c57b3685d2189113107eefca8ffcb) at `b63cc4fb9a9c57b3685d2189113107eefca8ffcb`
- [phuryn/pm-skills](https://github.com/phuryn/pm-skills/tree/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef) at `9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef`
- [link7373/agentic-pmo](https://github.com/link7373/agentic-pmo/tree/9e2d4b9542f89163305a94d327f6bcbf7e87b6a2) at `9e2d4b9542f89163305a94d327f6bcbf7e87b6a2`

GitHub, Jira, ChatGPT, Codex and Claude Code are external products. Their service terms and account access are separate from these licenses.
