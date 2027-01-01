"""GitHub MCP server: YOU write this one.

Tools (see section 5 of the handout): list_issues, read_file, create_issue
Adaptee: apis/github_api.py (a mock of our group project's repository)
"""

from mcp.server import MCPServer

from apis.github_api import GitHubApi

mcp = MCPServer("github", version="1.0.0")

# TODO 1 and 2 are recommended, not required. With them, you change only the adapter
# if the project moves to another service. Without them, your tools call GitHubApi directly.
#
# TODO 1: IssueTracker (Target): the interface your tools want to call.
# TODO 2: GitHubIssueTracker (Adapter): implements it by calling GitHubApi (Adaptee).
# TODO 3 (required): the tools. create_issue changes data, so it needs a brake (dry_run).


if __name__ == "__main__":
    mcp.run()  # stdio
