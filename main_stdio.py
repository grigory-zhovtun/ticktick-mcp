#!/usr/bin/env python3
"""
TickTick MCP Server for stdio transport (Claude Code, Cursor)
"""
from mcp.server.fastmcp import FastMCP
from tools import *

mcp = FastMCP("ticktick_mcp")

# Projects
mcp.add_tool(get_projects)
mcp.add_tool(project_details)
mcp.add_tool(create_project)
mcp.add_tool(update_project)
mcp.add_tool(delete_project)

# Tasks
mcp.add_tool(get_task_details)
mcp.add_tool(create_task)
mcp.add_tool(update_task)
mcp.add_tool(complete_task)
mcp.add_tool(delete_task)

# Project Groups (Folders) — V2 API
mcp.add_tool(get_project_groups)
mcp.add_tool(create_project_group)
mcp.add_tool(update_project_group)
mcp.add_tool(delete_project_group)


if __name__ == "__main__":
    mcp.run(transport="stdio")
