"""Example tests that go THROUGH THE MCP PROTOCOL. Write yours for the other servers the same way.

The client starts the server as a separate program and talks to it over stdio,
exactly as an AI host does.
"""

import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import Client, StdioServerParameters

ROOT = Path(__file__).parent.parent


def call(server: str, tool: str, args: dict, **env):
    async def go():
        params = StdioServerParameters(command=sys.executable, args=[str(ROOT / server)],
                                       cwd=str(ROOT), env={**os.environ, **env})
        async with Client(params) as client:
            return await client.call_tool(tool, args)
    return asyncio.run(go())


def test_reads_a_section():
    result = call("course_site_server.py", "get_syllabus", {"section": "grading"})
    assert not result.is_error
    data = json.loads(result.content[0].text)
    assert "Midterm" in data["text"]
    assert "<" not in data["text"]  # the HTML stays inside the adapter


def test_schema_rejects_an_unknown_section():
    assert call("course_site_server.py", "get_syllabus", {"section": "weather"}).is_error


def test_a_dead_site_is_a_retryable_error():
    result = call("course_site_server.py", "get_syllabus", {"section": "grading"}, WORKSHOP_FAIL="site")
    assert result.is_error
    assert "RETRY LATER" in result.content[0].text
