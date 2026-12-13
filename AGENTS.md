
<!-- BACKLOG.MD MCP GUIDELINES START -->
<!-- backlog.md-instructions-version: 1.57.4 -->

DO NOT start sessions by doing a blind ls -R

<CRITICAL_INSTRUCTION>

## BACKLOG WORKFLOW INSTRUCTIONS

This project uses Backlog.md MCP for all task and project management activities.

**CRITICAL GUIDANCE**

- If your client supports MCP resources, read `backlog://workflow/overview` to understand when and how to use Backlog for this project.
- If your client only supports tools or the above request fails, call `backlog.get_backlog_instructions()` to load the tool-oriented overview. Use the `instruction` selector when you need `task-creation`, `task-execution`, or `task-finalization`.

- **First time working here?** Read the overview resource IMMEDIATELY to learn the workflow
- **Already familiar?** You should have the overview cached ("## Backlog.md Overview (MCP)")
- **When to read it**: BEFORE creating tasks, or when you're unsure whether to track work

These guides cover:
- Decision framework for when to create tasks
- Search-first workflow to avoid duplicates
- Links to detailed guides for task creation, execution, and finalization
- MCP tools reference

You MUST read the overview resource to understand the complete workflow. The information is NOT summarized here.

</CRITICAL_INSTRUCTION>

<!-- BACKLOG.MD MCP GUIDELINES END -->

## Pi + Backlog.md Integration

This project uses Pi with Backlog.md MCP through Code Mode.

### MCP Tool Invocation

All Backlog MCP tools must be invoked through the `tools` namespace in Code Mode.

Example:

```javascript
const result = await tools.mcp__backlog__task_list({});
return result;
```

Never assume `backlog` is a globally available object.

Never call entries in `ALL_TOOLS` directly. They are tool descriptors, not callable functions.

If unsure about a tool:
1. Use `searchTools("backlog")` to discover available tools.
2. Inspect the tool description and input schema.
3. Invoke it using `tools.<exact_tool_name>(args)`.

Do not repeatedly guess invocation syntax.

### Operating Guidelines

- Follow the Backlog.md workflow instructions above.
- Use MCP tools rather than editing ticket Markdown files directly.
- Search existing tickets before creating new ones.
- Read individual tickets before modifying them.
- Keep tool calls focused; avoid loading the entire backlog unnecessarily.
- Report ticket IDs and operation results accurately.
- Never claim an operation succeeded unless the tool confirms success.
- If a tool fails, inspect the actual error before retrying.

### Context Efficiency

This project may use local language models with limited context windows.

- Prefer targeted searches over listing everything.
- Avoid unnecessarily repeating workflow instructions.
- Avoid loading large documents unless required.
- Avoid running ls -R and opt for single level commands

## Future Instruction Note
- When adding notes to AGENTS.md, only include relevant future instructions.
- Exclude conversation fragments and context‑specific details.
- Keep notes concise and focused on tool usage guidelines.
