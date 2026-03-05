#!/usr/bin/env python3
"""
TickTick MCP Server — SSE transport (for web-based clients)
"""
from mcp.server.fastmcp import FastMCP
from mcp.server.sse import SseServerTransport
from starlette.applications import Starlette
from starlette.routing import Mount, Route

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

tp = SseServerTransport("/messages/")


async def handle_sse(request):
    async with tp.connect_sse(request.scope, request.receive, request._send) as streams:
        await mcp._mcp_server.run(
            streams[0],
            streams[1],
            mcp._mcp_server.create_initialization_options(),
        )


app = Starlette(
    routes=[
        Route("/sse", endpoint=handle_sse),
        Mount("/messages/", app=tp.handle_post_message),
    ]
)

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
