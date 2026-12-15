# Use the kit

## Plain chat

The prompts are complete instructions. Copy the full text of the relevant file. Follow it with the original request in a clearly marked section. Use a tool-enabled environment only for work it is permitted to perform. A prompt alone cannot enforce permissions.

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

## Optional local export

From a clean checkout, preview the output with Python 3.10 or later. Choose a new folder outside the checkout. Nothing is written without `--apply`.

```sh
python export.py ../kit
python export.py ../kit --apply
```

The exporter produces three portable folders.

- `agents/` contains four `.agent.md` profiles for tools supporting Markdown profiles with YAML metadata.
- `prompts/` contains the same four prompt bodies as plain `.prompt.md` files.
- `skills/` contains the two self-contained skills.

Copy only the desired folders into the locations your tool supports. Check effective permissions before starting. The profiles request reading and searching for planning, replanning and review. Execution also requests editing and local commands. Tool names and enforcement vary. Keep approvals enabled and remove unnecessary permissions.

The exporter reads a fixed list of reusable files from this checkout. It never needs a task, memory contents, credentials or network access. It refuses to overwrite an existing destination. Review the exported text before sharing it.

## Privacy boundary

A private request and all work derived from it belong in the authorized working environment. Keep them out of this kit, public issues and version control. The repository ignore list limits accidental additions, but it cannot protect edits to tracked files. Leave the blank templates unchanged. Review service data policies before supplying real information to any model.
