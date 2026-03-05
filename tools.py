import httpx
from mcp.server.fastmcp import FastMCP
from config import TICKTICK_API_BASE, HEADERS

mcp = FastMCP("ticktick")

TIMEOUT = 15.0


def _build_payload(**fields: object) -> dict:
    """Build API payload, skipping None values."""
    return {k: v for k, v in fields.items() if v is not None}


# ── Projects ─────────────────────────────────────────────────────────────────


@mcp.tool()
async def get_projects():
    """
    Returns a list of projects from TickTick.
    """
    url = f"{TICKTICK_API_BASE}/project"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, headers=HEADERS)
        return response.json()


@mcp.tool()
async def project_details(project_id: str):
    """
    Returns details of a specific project in TickTick.
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}/data"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, headers=HEADERS)
        return response.json()


@mcp.tool()
async def create_project(
    project_name: str,
    color: str | None = None,
    viewMode: str | None = None,
    kind: str | None = None,
    sortOrder: int | None = None,
    groupId: str | None = None,
):
    """
    Creates a new project in TickTick.

    Args:
        project_name: Name of the project (required).
        color: Color hex code (e.g., "#F18181").
        viewMode: View mode — "list", "kanban", or "timeline".
        kind: Project kind — "TASK" or "NOTE".
        sortOrder: Sort order value.
        groupId: Parent group identifier.
    """
    url = f"{TICKTICK_API_BASE}/project"
    payload = _build_payload(
        name=project_name,
        color=color,
        viewMode=viewMode,
        kind=kind,
        sortOrder=sortOrder,
        groupId=groupId,
    )
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(url, headers=HEADERS, json=payload)
        return response.json()


@mcp.tool()
async def update_project(
    project_id: str,
    name: str | None = None,
    color: str | None = None,
    viewMode: str | None = None,
    kind: str | None = None,
    sortOrder: int | None = None,
):
    """
    Updates a project in TickTick.

    Args:
        project_id: Project identifier (required).
        name: New project name.
        color: Color hex code (e.g., "#F18181").
        viewMode: View mode — "list", "kanban", or "timeline".
        kind: Project kind — "TASK" or "NOTE".
        sortOrder: Sort order value.
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}"
    payload = _build_payload(
        name=name,
        color=color,
        viewMode=viewMode,
        kind=kind,
        sortOrder=sortOrder,
    )
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(url, headers=HEADERS, json=payload)
        return response.json()


@mcp.tool()
async def delete_project(project_id: str):
    """
    Deletes a project in TickTick.

    Args:
        project_id: Project identifier (required).
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        await client.delete(url, headers=HEADERS)
        return {"message": "Project deleted"}


# ── Tasks ────────────────────────────────────────────────────────────────────


@mcp.tool()
async def get_task_details(project_id: str, task_id: str):
    """
    Returns details of a specific task in TickTick.
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}/task/{task_id}"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, headers=HEADERS)
        return response.json()


@mcp.tool()
async def create_task(
    project_id: str,
    title: str,
    content: str | None = None,
    desc: str | None = None,
    isAllDay: bool | None = None,
    startDate: str | None = None,
    dueDate: str | None = None,
    timeZone: str | None = None,
    reminders: list | None = None,
    repeatFlag: str | None = None,
    priority: int | None = 0,
    sortOrder: int | None = None,
    items: list | None = None,
    parentId: str | None = None,
    tags: list[str] | None = None,
    columnId: str | None = None,
):
    """
    Creates a new task in TickTick.

    Args:
        project_id: ID of the project the task belongs to (required).
        title: Task title (required).
        content: Task content (markdown supported).
        desc: Description of checklist.
        isAllDay: All-day event flag.
        startDate: Start date/time (e.g., "2019-11-13T03:00:00+0000").
        dueDate: Due date/time (e.g., "2019-11-13T03:00:00+0000").
        timeZone: Time zone for the dates (e.g., "Asia/Tashkent").
        reminders: List of reminders (e.g., ["TRIGGER:PT0S"]).
        repeatFlag: Recurrence rules (e.g., "RRULE:FREQ=WEEKLY;INTERVAL=1;BYDAY=MO").
        priority: Task priority (0=None, 1=Low, 3=Medium, 5=High).
        sortOrder: Sort order value.
        items: List of checklist subtasks (dicts with 'title', 'status', etc.).
        parentId: ID of parent task to create a nested subtask.
        tags: List of tag names (e.g., ["work", "urgent"]).
        columnId: ID of kanban column to place the task in.
    """
    url = f"{TICKTICK_API_BASE}/task"
    payload = _build_payload(
        projectId=project_id,
        title=title,
        content=content,
        desc=desc,
        isAllDay=isAllDay,
        startDate=startDate,
        dueDate=dueDate,
        timeZone=timeZone,
        reminders=reminders,
        repeatFlag=repeatFlag,
        priority=priority,
        sortOrder=sortOrder,
        items=items,
        parentId=parentId,
        tags=tags,
        columnId=columnId,
    )
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(url, headers=HEADERS, json=payload)
        return response.json()


@mcp.tool()
async def update_task(
    task_id: str,
    project_id: str,
    title: str | None = None,
    content: str | None = None,
    desc: str | None = None,
    isAllDay: bool | None = None,
    startDate: str | None = None,
    dueDate: str | None = None,
    timeZone: str | None = None,
    reminders: list | None = None,
    repeatFlag: str | None = None,
    priority: int | None = None,
    sortOrder: int | None = None,
    items: list | None = None,
    parentId: str | None = None,
    tags: list[str] | None = None,
    columnId: str | None = None,
):
    """
    Updates a task in TickTick.

    Args:
        task_id: Task identifier (required).
        project_id: Project ID (required).
        title: Task title.
        content: Task content (markdown supported).
        desc: Description of checklist.
        isAllDay: All-day event flag.
        startDate: Start date/time (e.g., "2019-11-13T03:00:00+0000").
        dueDate: Due date/time (e.g., "2019-11-13T03:00:00+0000").
        timeZone: Time zone for the dates (e.g., "Asia/Tashkent").
        reminders: List of reminders (e.g., ["TRIGGER:PT0S"]).
        repeatFlag: Recurrence rules.
        priority: Task priority (0=None, 1=Low, 3=Medium, 5=High).
        sortOrder: Sort order value.
        items: List of checklist subtasks (dicts with 'title', 'status', etc.).
        parentId: ID of parent task to make this a nested subtask.
        tags: List of tag names (e.g., ["work", "urgent"]).
        columnId: ID of kanban column to move the task to.
    """
    url = f"{TICKTICK_API_BASE}/task/{task_id}"
    payload = {"id": task_id, "projectId": project_id}
    optional = _build_payload(
        title=title,
        content=content,
        desc=desc,
        isAllDay=isAllDay,
        startDate=startDate,
        dueDate=dueDate,
        timeZone=timeZone,
        reminders=reminders,
        repeatFlag=repeatFlag,
        priority=priority,
        sortOrder=sortOrder,
        items=items,
        parentId=parentId,
        tags=tags,
        columnId=columnId,
    )
    payload.update(optional)
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(url, headers=HEADERS, json=payload)
        return response.json()


@mcp.tool()
async def complete_task(project_id: str, task_id: str):
    """
    Completes a task in TickTick.
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}/task/{task_id}/complete"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        await client.post(url, headers=HEADERS)
        return {"message": "Task completed"}


@mcp.tool()
async def delete_task(project_id: str, task_id: str):
    """
    Deletes a task in TickTick.
    """
    url = f"{TICKTICK_API_BASE}/project/{project_id}/task/{task_id}"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        await client.delete(url, headers=HEADERS)
        return {"message": "Task deleted"}
