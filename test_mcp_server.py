#!/usr/bin/env python3
"""
Simple test MCP server for validation.
"""

import sys
sys.path.insert(0, '.')

from mcp_arena.mcp.server import BaseMCPServer

class TestMCPServer(BaseMCPServer):
    """Simple test MCP server with basic tools."""

    def _register_tools(self):
        @self.mcp_server.tool()
        def add(a: int, b: int) -> int:
            """Add two numbers together."""
            return a + b

        @self.mcp_server.tool()
        def greet(name: str) -> str:
            """Generate a greeting for the given name."""
            return f'Hello, {name}!'

        @self.mcp_server.tool()
        def echo(message: str) -> str:
            """Echo back the message."""
            return message

if __name__ == '__main__':
    server = TestMCPServer(
        name='Test MCP Server',
        description='A simple test MCP server for validation',
        transport='stdio'
    )
    server.run()