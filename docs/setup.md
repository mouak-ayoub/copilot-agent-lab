# Use the kit

## Plain chat

The prompts are complete instructions. Copy the full text of the relevant file. Follow it with the original request in a clearly marked section. Use a tool-enabled environment only for work it is permitted to perform. A prompt alone cannot enforce permissions.

For adapting a reference in one conversation, start with the [interactive guide](interactive.md). For separate chats, use the following roles.

| Chat | Paste | Attach privately |
| --- | --- | --- |
| 1 | [Plan](../prompts/plan.md) | Original request and the minimum context needed to plan |
| 2 | [Execute](../prompts/execute.md) | Original request, final plan and verified checkpoint if resuming |
| 3, only on REPLAN | [Replan](../prompts/replan.md) | Original request, latest plan and failure report |
| Optional independent review | [Review](../prompts/review.md) | Original request, candidate result and check evidence |

Give the executor the complete replacement plan after a revision. Keep a single authoritative version. When the replanner returns CONTINUE, retain the current plan and follow the corrected next step.

Reuse a chat while its context is still accurate. Start a fresh one for a deliberate handoff, independent review or a context that has become unreliable. A [checkpoint](../templates/state.md) should point to evidence instead of repeating a long history.

## Skill-capable tools

Copy [plan-execute-replan](../skills/plan-execute-replan) intact into an approved skill directory. Keep its `SKILL.md` name. Request a specific phase or an end-to-end run. Add [working-memory](../skills/working-memory) when the work spans sessions or several steps depend on earlier evidence. Verify which instructions the tool actually loaded. Avoid pasting the same content twice.

When adapting an existing implementation, add [adapt-from-references](../skills/adapt-from-references) alongside the other skills. Keep each folder intact and preserve any existing skills. This workflow pauses for clarification and plan approval before implementation.

For table comparisons, copy [reconcile-tables](../skills/reconcile-tables) with its [worked example](../skills/reconcile-tables/references/example.md). In a text-only interface, give the agent the skill instructions and attach the example when requesting a notebook. The agent writes the notebook for your task. Keep configured copies and results in your private environment.

## Use an existing skill

Leave specialized skills installed in their approved environment. The workflow chooses a skill by the question it can answer. A skill supplies the procedure. Its underlying tool and access permissions must already be available to the active role.

For example, when a decision depends on a SQL schema, use an existing catalog skill to inspect the relevant table and fields. Request only the metadata needed to decide, such as a column's type or nullability. Keep table names, raw results and connection details private. A declared schema alone cannot establish what values occur in the data.

| What the lookup establishes | Next step |
| --- | --- |
| Current evidence supports the assumption | Continue and carry the scoped observation into the handoff. |
| Reliable evidence contradicts a necessary assumption | Replan the affected steps and recheck dependent results. |
| Access is denied, results are empty or the environment differs | Keep the fact unknown. Try an approved alternative or hand off the check to a role with access. If essential work cannot proceed, return `BLOCKED`. |

If both the planner and executor can see the same evidence, reuse it while it is current. Repeat a lookup only when its scope, freshness or reliability is in doubt.

## Optional local export

From a clean checkout, preview the output with Python 3.10 or later. Choose a new folder outside the checkout. Nothing is written without `--apply`.

```sh
python export.py ../kit
python export.py ../kit --apply
```

The exporter produces three portable folders.

- `agents/` contains four `.agent.md` profiles for tools supporting Markdown profiles with YAML metadata.
- `prompts/` contains the four role prompts plus `adapt.prompt.md` for one interactive conversation.
- `skills/` contains four skills, including the table reconciliation example.

Copy only the desired folders into the locations your tool supports. Check effective permissions before starting. The profiles request reading and searching for planning, replanning and review. Execution also requests editing and local commands. Tool names and enforcement vary. Keep approvals enabled and remove unnecessary permissions.

### Enable a specific read-only lookup

For hosts that accept `server/tool` identifiers, use `--lookup` to add one exact tool to a selected profile. Replace the illustrative ID below with an approved read-only tool from your environment. Use the tool ID, which can differ from the skill name.

```sh
python export.py ../kit-with-lookup --lookup plan=catalog/describe_table --lookup execute=catalog/describe_table
```

Inspect the preview and repeat with `--apply` to write the files. Each option applies to one role (`plan`, `execute`, `replan` or `review`). Other profiles keep their default tools. Wildcards are rejected. For other naming conventions, configure the equivalent tool in the host.

The exporter writes tool names into local profiles only. It cannot grant permissions, verify that a tool is read-only or run a lookup. Check the actual tool's capabilities and access controls before using it. Keep customized profiles outside this repository.

The exporter reads a fixed list of reusable files from this checkout. It never needs a task, memory contents, credentials or network access. It refuses to overwrite an existing destination. Review the exported text before sharing it.

## Privacy boundary

A private request and all work derived from it belong in the authorized working environment. Keep them out of this kit, public issues and version control. The repository ignore list limits accidental additions, but it cannot protect edits to tracked files. Leave the blank templates unchanged. Review service data policies before supplying real information to any model.
