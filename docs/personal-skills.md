# Create a personal skill

Start with `adapt-from-references`. Test it in the app where you work before adding the other two skills. Personal setup leaves project files and CI workflows untouched.

## 1. Fill in the form

Open **Customize → Skills → Add → Create skill**. If the form offers a scope, choose **Personal** or **User**. Labels vary by app.

Open [adapt-from-references/SKILL.md](../skills/adapt-from-references/SKILL.md) in the **Raw** view to preserve the Markdown. Use these values in the form.

| Field | Value |
| --- | --- |
| Name | `adapt-from-references` |
| Description | Use when an existing implementation is a guide for a new target with different requirements, output scope or assumptions. Supports planning, execution, replanning and review. |
| Argument hint | Describe the target implementation and its references. |
| Instructions | Copy from `# Adapt from references` through the end of the file, including the heading. Skip the metadata between the two `---` lines. |

Keep the instructions reusable. Put the actual request, private references and your answers in the task chat.

## 2. Choose how to invoke it

Under **Additional settings**, enable both options for the first test.

| Setting | What it does |
| --- | --- |
| Allow automatic invocation | Lets the agent choose the skill when a request matches its description. |
| Available as a slash command | Lets you select `/adapt-from-references` explicitly in chat. |

Choose **Create skill** and look for the name under **Installed**. For manual use only, turn off automatic invocation and leave the slash command enabled.

## 3. Check discovery and behavior

1. In a fresh private chat, type `/adapt-from-references` and select it from the suggestions. If you also use an IDE, look under **Agent Customizations → Skills → User** there and try the command in a new IDE chat.
2. Send this example with the skill selected.

   > Adapt a weekly report for a new audience. The old report contains a summary and a detailed breakdown. The new audience only needs part of it. Use only this example. Do not run commands or edit files.

3. Expect the agent to identify the missing decision, ask one to three questions and wait. For example, it could ask which sections to retain. If it starts writing the report immediately, check which skill loaded before using it on a real task.

Personal scope can span projects within one app. Discovery in a second app depends on where it reads skills. If the skill is missing, check that app's supported personal skill location and any restrictions. If it uses a separate location, create the skill there with the same form or [copy the complete skill folder](setup.md#skill-capable-tools). Keep the metadata intact when copying a file. Avoid installing duplicate copies in a shared location.

## 4. Add other skills when needed

Repeat the form steps using the `name` and `description` from each file's metadata. Copy the instructions starting at the first heading.

| Skill | When to use it | Suggested argument hint |
| --- | --- | --- |
| [plan-execute-replan](../skills/plan-execute-replan/SKILL.md) | A task has several dependent steps or new evidence changes the plan. | Describe the goal, constraints and any verified progress. |
| [working-memory](../skills/working-memory/SKILL.md) | You need a short checkpoint to pause, resume or hand off work. | Specify what to preserve or provide the last checkpoint. |

For a real task, follow the [interactive workflow](interactive.md). Confirm the scope, review the plan and explicitly approve implementation before edits begin.
