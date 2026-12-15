# Is planning worth the extra step?

Choose one acceptance rubric and a fixed executor. Keep inputs, starting state, permissions, tool versions, stopping rules and review policy identical. Keep existing domain skills and lookup access constant. Record any change in the underlying evidence between runs. Run each condition in a fresh workspace and conversation. Compare independently verified outcomes before considering efficiency.

| Run | Planner | Executor | Added skill | Question |
| --- | --- | --- | --- | --- |
| A | None | E | None | Can the executor finish directly? |
| B | E | E | None | Does a separate plan help with the same model? |
| C | P | E | None | Does a different planner help this executor? |
| D | P | E | Working memory | Does explicit state management help on a longer task? |

Use the same executor prompt in every run. Direct execution can include internal planning. Run B measures the whole extra planning stage, including the handoff and repeated context. For D keep the same phase prompts as C and add only the memory skill. Record whether it actually ran. Do not mix the end-to-end skill into that comparison.

## Scoring

Define success and the limit on retries before starting. Count a pass only when every required criterion has evidence and there are no disallowed side effects. Include failed and blocked attempts. Check results with an independent test or review where feasible.

Keep only a private scorecard with anonymous run IDs, outcome, total usage if known, elapsed time, human corrections, strategy revisions and avoidable changes. Include all stages in the totals. Divide total measured usage by accepted results across matched runs. If usage is missing or there are no accepted results, leave the ratio unknown.

## Diagnose the difference

| Observation | Next adjustment to test |
| --- | --- |
| The executor rediscovers a constraint | Add the verified constraint and its location to the handoff. |
| A wrong plan survives contradictory evidence | Put the discriminating check before the first change. |
| Replanning repeats the same failure | Carry forward what the failure ruled out. |
| Stale memory overrides current evidence | Invalidate dependent entries when their assumptions change. |
| A longer workflow gives the same result at higher cost | Use direct execution for comparable low-risk tasks. |

Rotate run order across independent repetitions. Avoid showing earlier solutions or grading feedback to later runs. A single task helps debug the workflow. Establishing a general preference requires multiple matched tasks.
