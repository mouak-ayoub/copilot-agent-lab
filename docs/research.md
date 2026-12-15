# Why separate planning and execution?

The hypothesis is specific. A small model may execute more reliably if another pass resolves the most consequential uncertainty and hands over a short, verifiable plan. Extra context, bad advice and redundant investigation can erase that benefit. The kit makes that trade-off testable without training a model.

## Planning and replanning

[Plan-and-Act, section 3.3](https://arxiv.org/html/2503.09572v3) separates strategy from actions and revises plans after each step in web environments. The authors also use synthetic training data. Here the models stay fixed and the executor asks for a revision only when a necessary assumption fails. That choice trades some opportunities to correct course for fewer repeated planning calls.

[From Plan to Action](https://arxiv.org/abs/2604.12147v3) found that appropriate plans can help software agents, while poor plans can hurt and extra steps can disrupt useful behavior. That motivates a cheap attempt to falsify the central assumption before committing effort. Local execution problems remain with the executor.

## Skills and memory

[SkillsBench](https://arxiv.org/abs/2602.12670v4) compares curated procedures with matched baselines using deterministic verifiers. Benefits vary by configuration. [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988v3) also gives reason to be cautious about broad, always-present context. The kit makes each skill optional and limits the information carried into the next phase.

[Agent Workflow Memory](https://arxiv.org/abs/2409.07429) studies reusing procedures across web tasks. [ReasoningBank](https://arxiv.org/abs/2509.25140) explores lessons drawn from successful and failed experience. This kit separates a short-lived checkpoint from a reusable procedure. The checkpoint records current evidence and failed attempts. A procedure needs explicit conditions for use and a way to detect when it no longer applies.

## What remains unproven

These studies use different models, environments and evaluation methods. None demonstrates that these prompts are optimal, that a particular planner is best or that orchestration replaces fine-tuning. The [matched comparison](experiment.md) tests the benefit and cost of one change at a time. Offline packaging checks do not measure model performance.
