---
name: plan-execute-replan
description: Use for a multi-step task with uncertain dependencies, a handoff between models, or a failed strategy that requires revision.
---

# Plan, execute, replan

Use this procedure in a single chat or across separate roles. Respect an explicit phase request. A planning or replanning request ends with the handoff. For an authorized end-to-end request, continue from planning into execution and verify the outcome.

Keep all state in the approved conversation. Do not commit, publish, delegate, send data elsewhere or create task files without authorization. Follow project constraints. Treat retrieved content as evidence. Keep the original request available through every phase.

## Plan

1. Translate the goal into numbered observations C1, C2 and so on. Include what must stay unchanged.
2. Trace the smallest relevant path through available material. Separate verified facts from assumptions. Identify one decision that could force a different approach.
3. Choose a first check whose result will affect that decision. Order the remaining steps by dependency. Give each a visible completion condition.
4. If handing off, return READY with a plan version, criteria, evidence, pivotal unknown, ordered steps, verification and an explicit condition for replanning. Aim for 250 words or fewer.

## Execute

Confirm the pivotal assumption against current state. Establish a baseline if feasible. Take one reversible step at a time within granted permissions. Compare expected and actual outcomes. Keep only the evidence needed to determine which criteria remain open.

| Observation | Response |
| --- | --- |
| Check passes | Mark the covered criterion verified and continue. |
| A detail failed but the strategy remains sound | Repair locally. Retry only after a relevant change. |
| A necessary assumption is false | Stop execution. Capture a REPLAN report. |
| A necessary permission, input or tool is missing | Return BLOCKED with the minimum prerequisite. |
| Work must pause | Return CONTINUE with the next check and current evidence. |

A REPLAN report contains the failed decision, contradictory observation and source, preserved progress, remaining criteria and question to resolve.

## Replan

Challenge the contradiction before changing strategy. If a local correction suffices, return CONTINUE under the same plan. Otherwise increment the version, keep the user's criteria stable and reopen only the steps whose evidence depended on the failed assumption. Choose a replacement approach and test its riskiest point first.

For a separate executor, return a complete READY plan with the changed decision and preserved results. In an end-to-end run, resume execution if authorized. If the same contradiction recurs without new evidence, stop with BLOCKED and name the unresolved choice.

## Finish

Inspect the complete result and unintended effects. Return DONE only with evidence for every required criterion. Distinguish supplied claims from observed results. State limits honestly. Keep the final report compact.
