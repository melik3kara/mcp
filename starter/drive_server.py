"""Drive MCP server: YOU write this one.

Tools (see the assignment): list_slides, read_slide
Adaptee: apis/drive_api.py
"""

from mcp.server import MCPServer

from apis.drive_api import DriveApi, DriveHttpError

mcp = MCPServer("drive", version="1.0.0")

# TODO 1: SlideSource (Target): the interface your tools want to call.
# TODO 2: DriveSlideSource (Adapter): implements it by calling DriveApi (Adaptee).
# TODO 3: the tools, written with @mcp.tool(...). They call the Target only.


if __name__ == "__main__":
    mcp.run()  # stdio
