# Interactive adaptation

Choose one starting point. Keep the actual request and answers in your approved private environment.

## One conversation

1. Start a fresh private chat. Paste the [interactive prompt](../prompts/adapt.prompt.md) and append the task. The [blank brief](../templates/task.md) is optional.
2. Check the first reply. It should distinguish confirmed facts from assumptions, identify unavailable sources and ask one to three questions. No edits yet.
3. Answer the questions. Review any proposed output list, including additions and omissions. Confirm the scope explicitly when ready.
4. Review the resulting plan, especially its riskiest assumption and how the agent will verify it. Ask for revisions or approve implementation.
5. Check the result against the approved scope. For an independent check, start a fresh chat with the [review prompt](../prompts/review.md), confirmed decisions, changes and test evidence.

The prompt can run alone. For skill-aware environments, see the [setup guide](setup.md#skill-capable-tools). Keep edit and command approvals enabled.

## Separate roles

Make the [adaptation skill](../skills/adapt-from-references/SKILL.md) available to each role that needs it. Keep your existing permissions. Add the relevant instruction below to each role's request. Pass the approved plan and confirmed answers to the executor.

### Planner

Use the adaptation skill. Inspect sources read-only, state what each one governs and ask me about decisions that change the result. If scope is provisional, propose a final list for explicit approval. Wait before finalizing the handoff. Include confirmed decisions, exclusions and verification criteria in the final plan.

### Executor

Use the adaptation skill with the original request, current plan and confirmed answers. Verify the riskiest assumption first. Ask about consequential gaps before implementing affected work. Leave confirmed decisions intact.

### Replanner

Use the adaptation skill. Identify the invalidated assumption and its consequences. If a revision would change a confirmed decision, explain the trade-off, ask me and wait. Otherwise return a revised plan preserving valid evidence.

### Reviewer

Check the result against the request and confirmed decisions. Flag unapproved interpretation changes, missing outputs, accidental extras and unsupported claims. State which question or check would resolve each gap.

## Private handoff

Carry the following fields between chats. Keep them out of version control.

```text
Original request
Confirmed decisions and what each affects
Evidence, source and scope
Open questions and dependent work on hold
Current plan version and verified progress
Next check and what would change the plan
```
