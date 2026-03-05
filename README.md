# TickTick MCP Server

MCP (Model Context Protocol) server for [TickTick](https://ticktick.com) task manager. Allows AI assistants (Claude Code, Cursor, etc.) to manage tasks and projects via TickTick Open API.

Based on [ekkyarmandi/ticktick-mcp](https://github.com/ekkyarmandi/ticktick-mcp), extended with nested subtasks, tags, project management, and more.

## Features

### Projects
- `get_projects` — list all projects
- `project_details` — get project with all tasks and columns
- `create_project` — create project (name, color, viewMode, kind, groupId)
- `update_project` — rename, change color/view mode
- `delete_project` — delete project

### Tasks
- `get_task_details` — get single task details
- `create_task` — create task with full support:
  - Basic: title, content, priority, dates, reminders, recurrence
  - **Nested subtasks via `parentId`** (undocumented API feature)
  - Checklist items via `items`
  - Tags and kanban column placement
- `update_task` — update any task field including `parentId`, `tags`, `columnId`
- `complete_task` — mark task as completed
- `delete_task` — delete task

## Setup

### 1. Get TickTick API Token

Register your app at [TickTick Developer Center](https://developer.ticktick.com/manage), then run:

```bash
python get_token.py
```

This will open a browser for OAuth authorization and save the token.

### 2. Configure Environment

Create a `.env` file:

```
TICKTICK_API_KEY=your_access_token_here
```

### 3. Install Dependencies

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Connecting to AI Assistants

### Claude Code

```bash
claude mcp add ticktick -- /path/to/venv/bin/python /path/to/main_stdio.py
```

Or set the `TICKTICK_API_KEY` env variable in your MCP config.

### Cursor

Add to `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "ticktick": {
      "command": "/path/to/venv/bin/python",
      "args": ["/path/to/main_stdio.py"],
      "env": {
        "TICKTICK_API_KEY": "your_token"
      },
      "type": "stdio"
    }
  }
}
```

## Transport Modes

| Mode | Entry point | Use case |
|------|------------|----------|
| **stdio** | `python main_stdio.py` | Claude Code, Cursor |
| **SSE** | `python main.py` | HTTP clients, port 8000 |

## Nested Subtasks

The TickTick Open API officially documents only flat checklist `items`. However, the API also accepts `parentId` when creating/updating tasks, enabling true nested subtask hierarchies:

```python
# Create parent task
parent = create_task(project_id="...", title="Parent Task")

# Create nested subtask
child = create_task(
    project_id="...",
    title="Subtask",
    parentId=parent["id"]
)
```

This works with multiple levels of nesting.

## License

MIT — see [LICENSE](LICENSE).

## Contributing

Contributions are welcome! Feel free to submit a Pull Request.
