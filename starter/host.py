"""A small AI host. GIVEN: do not change it, but do read it.

It connects a local Ollama model to every MCP server in servers.json:

    1. start each server and ask it for its tools      (tools/list)
    2. give the model the user's request and the tools
    3. if the model asks for a tool, call it           (tools/call)
    4. give the result back to the model; repeat 3-4 until it answers

Usage:
    uv run host.py --list                  show what the model will see
    uv run host.py "your request"          ask one question
    uv run host.py                         chat (empty line to quit)
"""

import argparse
import asyncio
import json
import os
import sys
import time
from contextlib import AsyncExitStack
from pathlib import Path

import ollama
from mcp import Client, MCPError, StdioServerParameters

HERE = Path(__file__).parent
DEFAULT_MODEL = os.environ.get("WORKSHOP_MODEL", "qwen3.5:4b")
MAX_STEPS = 12
SYSTEM = (
    "You are a course assistant for CS319. Use the tools for every fact about the course, "
    "the slides and the project repository; never guess. Search with the tools before you ask "
    "the user to clarify. If a tool returns an error, follow "
    "what the error says. When a tool returns a preview, show it to the user and ask before "
    "you make the change. Answer briefly, in the user's language."
)


async def connect(stack: AsyncExitStack) -> tuple[dict, list]:
    """Start the servers. Returns {tool name: (client, tool)} and the tools in Ollama's format."""
    routes, for_model = {}, []
    config = json.loads((HERE / "servers.json").read_text(encoding="utf-8"))["mcpServers"]
    for server, c in config.items():
        params = StdioServerParameters(command=c["command"], args=c["args"], cwd=str(HERE),
                                       env={**os.environ, **c.get("env", {})})
        # This is the MCP client: a connection to one server. The loop makes one per server.
        client = await stack.enter_async_context(Client(params))
        tools = (await client.list_tools()).tools
        print(f"[connected] {server}: {', '.join(t.name for t in tools) or '(no tools yet)'}")
        for t in tools:
            if t.name in routes:
                sys.exit(f"Two servers both have a tool called {t.name}.")
            routes[t.name] = (client, t)
            for_model.append({"type": "function", "function": {
                "name": t.name, "description": t.description or "", "parameters": t.input_schema}})
    return routes, for_model


def approved(tool, args: dict, auto_yes: bool) -> bool:
    """The host's own brake: a person approves every call that may change data."""
    read_only = tool.annotations is not None and tool.annotations.read_only_hint
    if read_only or args.get("dry_run") is True or auto_yes:
        return True
    if "dry_run" not in args and tool.input_schema["properties"].get("dry_run", {}).get("default") is True:
        return True
    return input(f"[approve] {tool.name} will change data. Allow? (y/n) ").strip().lower() == "y"


async def answer(messages: list, routes: dict, tools: list, model: str, auto_yes: bool) -> None:
    llm = ollama.AsyncClient()
    for _ in range(MAX_STEPS):
        start = time.time()
        reply = (await llm.chat(model=model, messages=messages, tools=tools, think=False,
                                options={"temperature": 0, "num_ctx": 8192})).message
        messages.append(reply)
        print(f"[model] {time.time() - start:.1f}s")
        if not reply.tool_calls:
            print(f"\n{reply.content}\n")
            return
        for call in reply.tool_calls:
            name, args = call.function.name, dict(call.function.arguments or {})
            print(f"[call]   {name}({json.dumps(args, ensure_ascii=False)})")
            if name not in routes:
                text = f"DON'T RETRY: there is no tool called {name}."
            elif not approved(routes[name][1], args, auto_yes):
                text = "DON'T RETRY: the user did not approve this change."
            else:
                try:
                    result = await routes[name][0].call_tool(name, args)
                    text = "\n".join(c.text for c in result.content if c.type == "text")
                    text = ("ERROR: " if result.is_error else "") + text
                except MCPError as e:
                    text = f"ERROR: {e}"
            print(f"[result] {text if len(text) < 700 else text[:700] + ' ...'}")
            messages.append({"role": "tool", "tool_name": name, "content": text})
    print("[stopped] too many steps")


async def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("request", nargs="?")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--list", action="store_true", help="print the tools exactly as the model sees them")
    p.add_argument("--yes", action="store_true", help="approve every change without asking")
    a = p.parse_args()
    async with AsyncExitStack() as stack:
        routes, tools = await connect(stack)
        if a.list:
            print(json.dumps(tools, indent=2, ensure_ascii=False))
            return
        messages = [{"role": "system", "content": SYSTEM}]
        while True:
            text = a.request or input("you> ").strip()
            if not text:
                return
            if a.request:
                print(f"you> {text}")
            messages.append({"role": "user", "content": text})
            await answer(messages, routes, tools, a.model, a.yes)
            if a.request:
                return


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, EOFError):
        pass
