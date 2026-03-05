#!/usr/bin/env python3
"""
TickTick MCP Server for stdio transport (Cursor compatibility)
"""
from mcp.server.fastmcp import FastMCP

# Import all tools (this will register them with the mcp instance in tools.py, but we'll add them to our own instance)
from tools import *

# Create MCP server
mcp = FastMCP("ticktick_mcp")

# Register all tools
mcp.add_tool(get_projects)
mcp.add_tool(project_details)
mcp.add_tool(get_task_details)
mcp.add_tool(create_project)
mcp.add_tool(update_project)
mcp.add_tool(delete_project)
mcp.add_tool(create_task)
mcp.add_tool(update_task)
mcp.add_tool(complete_task)
mcp.add_tool(delete_task)


if __name__ == "__main__":
    # Run the MCP server over stdio (for Cursor)
    mcp.run(transport="stdio")
