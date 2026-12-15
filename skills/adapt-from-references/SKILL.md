---
name: adapt-from-references
description: Use when an existing implementation is a guide for a new target with different requirements, output scope or assumptions. Supports planning, execution, replanning and review.
---

# Adapt from references

Follow the active role's permissions. Work privately. Do not publish, commit or modify shared data. Keep confirmed decisions in the private chat or an approved checkpoint.

## Clarify before implementation

For a new request, investigate read-only first. Summarize the target and the evidence you could verify. Ask the user one to three questions that determine correctness, starting with the decision that affects the most downstream work. If the requirements seem complete, ask for confirmation of the proposed interpretation. Stop and wait before editing.

Apply documented rules where their conditions match. Cite the source. Ask about gaps or conflicting rules. For each question, identify why the answer matters and any recommendation supported by evidence. Avoid repeating questions answered by accessible sources or prior decisions. When a source is inaccessible, request only the relevant missing information.

When the output list is guidance, propose the complete list grouped by what to keep or add. Explain omissions separately. Mark unresolved definitions. Obtain explicit approval of the proposed scope before editing. If the user changes it, confirm the revised list.

Record each answer as a decision and its affected outputs. Never turn silence, a partial answer or a recommendation into approval. Ask follow-ups until consequential ambiguity is resolved. Carry confirmed answers into the handoff so the executor can proceed without asking again.

## Plan

- Identify which source defines the target behavior, which defines required outputs, and which illustrates an implementation. Treat an example as a dependency only when the target permits it. Resolve conflicts by the authority of each source for that decision.
- State the target unit, identity, scope and invariants. Compare them with the reference. For tabular outputs, describe one row and verify the complete candidate key. Repeated values in one component can be valid. Check whether a single target record can match several reference records and what should happen when there is no match.
- Build a compact private mapping for required outputs only. Use one line per output or group with identical logic.

```text
Required output | evidence | reuse / adapt / derive / unresolved | rule | check
```

- Look for an existing skill that can resolve a decision-changing unknown. Check permissions and request the minimum evidence. SQL catalog metadata can establish declared fields and types. Use authorized tests or aggregate checks to establish actual uniqueness and coverage.
- Keep the plan short. If a user decision is still open, return BLOCKED with questions and wait. Otherwise hand off the confirmed decisions, risky mappings and a pointer to any approved private mapping. If the executor cannot access the mapping, include what it needs to proceed. Keep raw results out of shared artifacts.

## Execute

Present the plan and wait for explicit approval before editing. If the handoff already includes approval of the current plan and scope, proceed without asking again.

Verify the highest-risk assumption on the smallest meaningful path. For tabular work, establish the target population and key first. Check required key components for nulls. Test uniqueness of the full key and compare expected and actual key sets after risky joins. Total counts can hide offsetting losses and duplicates.

Implement remaining outputs in groups. Validate each group against the mapping. Never choose an arbitrary record or suppress duplicates just to make a check pass. If a necessary business rule is absent, mark it unresolved.

## Replan

Separate a local defect from a broken design assumption. For a contradiction, identify the observation, affected rule and dependent outputs. If the evidence changes the meaning, scope or a confirmed decision, show the conflict and ask the user to decide. Wait for the answer. Preserve independent evidence, revise the affected steps and rerun their checks. Missing access alone does not contradict a design.

## Review

Check the result against the original requirements. Verify all required outputs, no accidental extras, no disallowed dependency, and preservation of the target identity. Distinguish structural checks, observed behavior and unverified assumptions. Report the smallest remaining decision if blocked.
