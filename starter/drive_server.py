"""Drive MCP server: YOU write this one.

Tools (see section 5 of the handout): list_slides, read_slide
Adaptee: apis/drive_api.py
Helper:  apis/pdf_text.py turns the bytes of a PDF into text
"""

from mcp.server import MCPServer

from apis.drive_api import DriveApi, DriveHttpError
from apis.pdf_text import pdf_to_text

mcp = MCPServer("drive", version="1.0.0")

# TODO 1 and 2 are recommended, not required. With them, you change only the adapter
# if the slides move to another place. Without them, your tools call DriveApi directly.
#
# TODO 1: SlideSource (Target): the interface your tools want to call.
# TODO 2: DriveSlideSource (Adapter): implements it by calling DriveApi (Adaptee).
# TODO 3 (required): the tools, written with @mcp.tool(...).


if __name__ == "__main__":
    mcp.run()  # stdio
