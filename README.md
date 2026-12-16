# Plan, Execute, Replan

A small set of prompts and skills for **small language models** working on multi-step tasks. One model can fill every role. You can also use a different model for each stage. The only required interface is a chat.

The planner identifies what could make a strategy fail. The executor checks it and works toward observable results. The replanner changes course when evidence invalidates the plan.

## Start here when adapting an existing implementation

1. Open a private chat. Paste [the interactive prompt](prompts/adapt.prompt.md) and append your request. Use the [blank task brief](templates/task.md) if helpful.
2. The agent investigates read-only, summarizes the evidence and asks you questions. Resolve open decisions and approve the proposed scope.
3. Review the plan before allowing edits. After approval, the agent implements and verifies in stages. If new evidence would change a confirmed decision, it asks you again.

The prompt works on its own. See the [interactive guide](docs/interactive.md) to use the [adaptation skill](skills/adapt-from-references/SKILL.md) with separate roles.

## Plan and execute in separate chats

1. **Plan.** Paste [the planner prompt](prompts/plan.md) and your original request into a private chat. Add only relevant, permitted context. Keep the short plan.
2. **Execute.** In a fresh chat paste [the executor prompt](prompts/execute.md), your original request and the plan. Let the executor verify one outcome at a time.
3. **Replan only if needed.** If the executor returns `REPLAN`, give [the replanner](prompts/replan.md) the request, current plan and failure report. Pass the complete revised plan and verified progress back to the executor.

For a small, clear change, start with the executor and the request alone. For a single continuing chat, use [the workflow skill](skills/plan-execute-replan/SKILL.md) instead of copying separate prompts.

| Signal | What to do next |
| --- | --- |
| `READY` | Give the executor the original request and plan. |
| `CONTINUE` | Resume at the next unchecked step with the latest state. |
| `REPLAN` | Revisit the one decision contradicted by evidence. |
| `BLOCKED` | Resolve the named missing input, permission or capability. |
| `DONE` | Inspect the evidence for each criterion. Optionally [review independently](prompts/review.md). |

## Use skills you already have

When a decision depends on an unknown fact, use a relevant existing skill to check it. For example, an approved SQL catalog skill can confirm a table's columns and types without reading any rows. Keep the decisive observation and its source in the private handoff. If the evidence contradicts the plan, revise the affected steps.

The kit works without a database connection. See [using existing skills and tools](docs/setup.md#use-an-existing-skill) for optional, role-specific setup.

## Compare two tables

Use [reconcile-tables](skills/reconcile-tables/SKILL.md) to investigate differences in tabular data. The agent chooses the comparison method and can generate a notebook for your question. The [worked example](skills/reconcile-tables/references/example.md) shows why the same data can give a perfect match on shared keys and a discrepancy in the overall total.

> Compare the two snapshots for the last complete day. Show type changes first, then missing keys on each side, matches and differences per column, and up to five examples per differing column.

Keep the whole skill folder together. Supply table names and business rules privately.

## What should survive a chat?

Keep the **original request** intact. Keep the **current plan** short. Keep only facts that change the next action in [working memory](templates/state.md). The [memory skill](skills/working-memory/SKILL.md) explains when to refresh, invalidate or discard an entry. Use [a procedure card](templates/procedure.md) only for a technique that has worked repeatedly under known conditions.

These files are blank forms. Fill them in a private chat or an approved local location **outside this repository**. Never contribute task descriptions, filled plans, memory, code excerpts, logs, usage records or client information. The prompts request no automatic saving or publishing.

## Optional tools

- [Portable setup](docs/setup.md) — paste the text, copy a skill folder or generate agent profiles locally.
- [Experiment guide](docs/experiment.md) — compare direct execution, planning, a different planner and an added skill.
- [Research notes](docs/research.md) — evidence for the design and limits of the approach.

The workflow requires no training, weight updates, background service or model API key. The optional exporter uses only the Python standard library.
