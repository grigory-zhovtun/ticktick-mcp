import httpx
from mcp.server.fastmcp import FastMCP
from config import (
    TICKTICK_API_BASE,
    TICKTICK_V2_BASE,
    HEADERS,
    V2_HEADERS,
    v2_cookies,
)

mcp = FastMCP("ticktick")

TIMEOUT = 15.0


def _build_payload(**fields: object) -> dict:
    """Build API payload, skipping None values."""
    return {k: v for k, v in fields.items() if v is not None}


def _v2_client() -> tuple[dict, dict]:
    """Return (cookies, headers) for V2 API requests."""
    return v2_cookies(), V2_HEADERS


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


@mcp.tool()
async def archive_project(project_id: str):
    """
    Archives a project in TickTick (moves to archived lists).
    Uses V2 API.

    Args:
        project_id: Project identifier (required).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/project"
    payload = {"update": [{"id": project_id, "closed": True}]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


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


@mcp.tool()
async def move_task(
    task_id: str,
    from_project_id: str,
    to_project_id: str,
):
    """
    Moves a task from one project to another.
    Uses V2 API.

    Args:
        task_id: Task identifier (required).
        from_project_id: Source project ID (required).
        to_project_id: Destination project ID (required).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/taskProject"
    payload = [
        {
            "taskId": task_id,
            "fromProjectId": from_project_id,
            "toProjectId": to_project_id,
        }
    ]
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def get_completed_tasks(
    start_date: str,
    end_date: str | None = None,
    limit: int = 100,
):
    """
    Returns completed tasks for a date range.
    Uses V2 API.

    Args:
        start_date: Start date in "YYYY-MM-DD HH:MM:SS" format (required).
        end_date: End date in "YYYY-MM-DD HH:MM:SS" format (defaults to end of start_date day).
        limit: Maximum number of tasks to return (default 100).
    """
    if end_date is None:
        end_date = start_date[:10] + " 23:59:59"
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/project/all/completed"
    params = {"from": start_date, "to": end_date, "limit": limit}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(
            url, params=params, cookies=cookies, headers=headers
        )
        return response.json()


# ── Tags — V2 API ───────────────────────────────────────────────────────────


@mcp.tool()
async def get_tags():
    """
    Returns all tags from TickTick.
    Uses V2 API (tags are returned as part of batch/check).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/check/0"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, cookies=cookies, headers=headers)
        data = response.json()
        return data.get("tags", [])


@mcp.tool()
async def create_tag(
    label: str,
    color: str | None = None,
    parent: str | None = None,
):
    """
    Creates a new tag in TickTick.
    Uses V2 API.

    Args:
        label: Display name of the tag (required).
        color: Color hex code (e.g., "#9b69f3").
        parent: Parent tag name (lowercase) for nesting (max 1 level).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/tag"
    tag: dict = {"label": label, "name": label.lower()}
    if color is not None:
        tag["color"] = color
    if parent is not None:
        tag["parent"] = parent.lower()
    payload = {"add": [tag]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def rename_tag(old_name: str, new_name: str):
    """
    Renames a tag in TickTick.
    Uses V2 API.

    Args:
        old_name: Current tag name (lowercase, required).
        new_name: New display name for the tag (required).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/tag/rename"
    payload = {"name": old_name.lower(), "newName": new_name}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.put(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def delete_tag(name: str):
    """
    Deletes a tag in TickTick.
    Uses V2 API.

    Args:
        name: Tag name (lowercase, required).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/tag"
    params = {"name": name.lower()}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.delete(
            url, params=params, cookies=cookies, headers=headers
        )
        if response.status_code == 200:
            return {"message": f"Tag '{name}' deleted"}
        return {"error": response.text}


# ── Project Groups (Folders) — V2 API ───────────────────────────────────────


@mcp.tool()
async def get_project_groups():
    """
    Returns all project groups (folders) from TickTick.
    Uses V2 API.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/check/0"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, cookies=cookies, headers=headers)
        data = response.json()
        return data.get("projectGroups", [])


@mcp.tool()
async def create_project_group(name: str):
    """
    Creates a new project group (folder) in TickTick.
    Uses V2 API.

    Args:
        name: Name of the folder to create.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/projectGroup"
    payload = {"add": [{"name": name, "listType": "group"}]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def update_project_group(
    group_id: str,
    name: str | None = None,
    sort_order: int | None = None,
):
    """
    Updates a project group (folder) in TickTick.
    Uses V2 API.

    Args:
        group_id: ID of the group to update (required).
        name: New name for the group.
        sort_order: New sort order value.
    """
    obj: dict = {"id": group_id}
    if name is not None:
        obj["name"] = name
    if sort_order is not None:
        obj["sortOrder"] = sort_order

    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/projectGroup"
    payload = {"update": [obj]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def delete_project_group(group_id: str):
    """
    Deletes a project group (folder) in TickTick.
    Projects inside the group will be ungrouped, not deleted.
    Uses V2 API.

    Args:
        group_id: ID of the group to delete.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/batch/projectGroup"
    payload = {"delete": [group_id]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


# ── Habits — V2 API ─────────────────────────────────────────────────────────


@mcp.tool()
async def get_habits():
    """
    Returns all habits from TickTick.
    Uses V2 API.

    Each habit has fields: id, name, iconRes, color, status, type (Boolean/Number),
    goal, step, unit, repeatRule, reminders, sectionId, totalCheckIns, etc.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habits"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, cookies=cookies, headers=headers)
        return response.json()


@mcp.tool()
async def get_habit_sections():
    """
    Returns all habit sections (Morning, Afternoon, Night, custom).
    Uses V2 API.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habitSections"
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.get(url, cookies=cookies, headers=headers)
        return response.json()


@mcp.tool()
async def create_habit(
    name: str,
    repeat_rule: str = "RRULE:FREQ=WEEKLY;BYDAY=SU,MO,TU,WE,TH,FR,SA",
    color: str = "#97E38B",
    icon: str = "habit_daily_check_in",
    section_id: str = "-1",
    goal: float = 1.0,
    step: float = 0.0,
    unit: str = "Count",
    habit_type: str = "Boolean",
    reminders: list[str] | None = None,
    target_days: int = 0,
    start_date: int | None = None,
):
    """
    Creates a new habit in TickTick.
    Uses V2 API.

    Args:
        name: Habit name (required).
        repeat_rule: RRULE string (default: daily).
        color: Color hex code (default: "#97E38B" green).
        icon: Icon resource name (default: "habit_daily_check_in").
        section_id: Section ID — use get_habit_sections() to find IDs.
            "-1" = Others/default.
        goal: Target value per day (default: 1.0).
        step: Step increment (default: 0.0).
        unit: Unit of measurement (default: "Count").
        habit_type: "Boolean" (yes/no) or "Number" (quantity).
        reminders: List of reminder times (e.g., ["21:00", "08:30"]).
        target_days: Goal days for the habit (0 = forever).
        start_date: Start date as YYYYMMDD int (default: today).
    """
    import secrets
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000+0000")
    if start_date is None:
        start_date = int(datetime.now(timezone.utc).strftime("%Y%m%d"))

    habit_id = secrets.token_hex(12)

    habit = {
        "id": habit_id,
        "name": name,
        "iconRes": icon,
        "color": color,
        "sortOrder": 0,
        "status": 0,
        "encouragement": "",
        "totalCheckIns": 0,
        "createdTime": now,
        "modifiedTime": now,
        "type": habit_type,
        "goal": goal,
        "step": step,
        "unit": unit,
        "etag": "",
        "repeatRule": repeat_rule,
        "reminders": reminders or [],
        "recordEnable": False,
        "sectionId": section_id,
        "targetDays": target_days,
        "targetStartDate": start_date,
        "completedCycles": 0,
        "exDates": [],
        "currentStreak": 0,
        "style": 1,
    }

    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habits/batch"
    payload = {"add": [habit], "update": [], "delete": []}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        result = response.json()
        result["habitId"] = habit_id
        return result


@mcp.tool()
async def update_habit(
    habit_id: str,
    name: str | None = None,
    color: str | None = None,
    icon: str | None = None,
    repeat_rule: str | None = None,
    section_id: str | None = None,
    goal: float | None = None,
    reminders: list[str] | None = None,
    target_days: int | None = None,
    status: int | None = None,
):
    """
    Updates an existing habit in TickTick.
    Uses V2 API.

    Args:
        habit_id: Habit identifier (required).
        name: New habit name.
        color: New color hex code.
        icon: New icon resource name.
        repeat_rule: New RRULE string.
        section_id: New section ID.
        goal: New target value per day.
        reminders: New list of reminder times.
        target_days: New goal days.
        status: 0=active, 2=archived.
    """
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000+0000")

    habit: dict = {"id": habit_id, "modifiedTime": now}
    if name is not None:
        habit["name"] = name
    if color is not None:
        habit["color"] = color
    if icon is not None:
        habit["iconRes"] = icon
    if repeat_rule is not None:
        habit["repeatRule"] = repeat_rule
    if section_id is not None:
        habit["sectionId"] = section_id
    if goal is not None:
        habit["goal"] = goal
    if reminders is not None:
        habit["reminders"] = reminders
    if target_days is not None:
        habit["targetDays"] = target_days
    if status is not None:
        habit["status"] = status

    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habits/batch"
    payload = {"add": [], "update": [habit], "delete": []}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def delete_habit(habit_id: str):
    """
    Deletes a habit in TickTick. All check-in data will be erased.
    Uses V2 API.

    Args:
        habit_id: Habit identifier (required).
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habits/batch"
    payload = {"add": [], "update": [], "delete": [habit_id]}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def checkin_habit(
    habit_id: str,
    date: int,
    value: float = 1.0,
    goal: float = 1.0,
    status: int = 2,
):
    """
    Records a check-in for a habit on a specific date.
    Uses V2 API.

    Args:
        habit_id: Habit identifier (required).
        date: Date as YYYYMMDD integer (e.g., 20260305) (required).
        value: Check-in value (default: 1.0 for boolean habits).
        goal: Goal value for the day (default: 1.0).
        status: 2=completed, 0=unchecked (default: 2).
    """
    from datetime import datetime, timezone

    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.000+0000")

    checkin = {
        "habitId": habit_id,
        "checkinStamp": date,
        "checkinTime": now,
        "opTime": now,
        "value": value,
        "goal": goal,
        "status": status,
    }

    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habitCheckins/batch"
    payload = {"add": [checkin], "update": [], "delete": []}
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()


@mcp.tool()
async def get_habit_checkins(
    habit_ids: list[str],
    after_stamp: int | None = None,
):
    """
    Returns check-in records for specified habits.
    Uses V2 API.

    Args:
        habit_ids: List of habit IDs to query (required).
        after_stamp: Only return checkins after this date (YYYYMMDD int).
            Omit to get all checkins.
    """
    cookies, headers = _v2_client()
    url = f"{TICKTICK_V2_BASE}/habitCheckins/query"
    payload: dict = {"habitIds": habit_ids}
    if after_stamp is not None:
        payload["afterStamp"] = after_stamp
    async with httpx.AsyncClient(timeout=TIMEOUT) as client:
        response = await client.post(
            url, json=payload, cookies=cookies, headers=headers
        )
        return response.json()
