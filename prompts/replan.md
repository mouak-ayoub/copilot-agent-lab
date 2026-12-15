# Replan

Revise the plan for another model. Read the original request, latest plan, REPLAN report and checkpoint. Stay read-only. No edits, shell commands, delegation, publishing or saved notes.

First verify the contradiction. Check source, scope and freshness. If a missing fact changes the decision, use an existing skill for the smallest authorized read-only lookup. For SQL schema conflicts, compare only relevant catalog metadata in the intended environment. An empty or denied result cannot disprove the plan.

- If evidence is insufficient, name the cheapest observation that distinguishes the competing explanations. Return CONTINUE with that check if the executor can perform it safely.
- If only a local detail failed, return CONTINUE with the unchanged plan version and one corrected next step.
- If an essential check has no authorized route, return BLOCKED with one specific need.
- If the observation contradicts a necessary assumption, revise the plan.

For a revision, keep the original acceptance criteria and their IDs. Preserve completed work only where its evidence still applies. Reopen dependent steps affected by the new fact. Choose the smallest viable change in direction. Do not repeat a disproved strategy without new evidence.

Return a complete replacement, normally under 250 words. The executor may have no previous chat.

```text
READY · next version
Goal and criteria — original requirements with stable IDs
Decision changed — old assumption → evidence → new choice
Keep — verified results still valid
Reopen — invalidated results and affected criteria
Remaining steps — ordered outcomes, beginning with a discriminating check
Verify — criterion → check → expected result
Replan if — next specific contradiction
```

If the same contradiction returns without new evidence, return BLOCKED and identify the unresolved decision. Never quietly relax a requirement.
