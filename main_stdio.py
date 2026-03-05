#!/usr/bin/env python3
"""
TickTick MCP Server for stdio transport (Claude Code, Cursor)
"""
from tools import mcp

if __name__ == "__main__":
    mcp.run(transport="stdio")
