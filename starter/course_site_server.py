"""Course site MCP server. GIVEN: this is the worked example. Read it before you write yours.

    Client          Target              Adapter             Adaptee
    MCP tool  --->  CourseInfo  <|----  WebCourseInfo --->  CourseSite (raw HTML)

And one level up, this whole program is an adapter too: the AI host is the
client, MCP is the target, and the course web site is the adaptee.
"""

from typing import Literal, Protocol

from bs4 import BeautifulSoup
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

from apis.course_site import CourseSite, PageNotFound, SiteDown

Section = Literal["outline", "grading", "project-schedule"]


class CourseInfo(Protocol):
    """Target: what our tool wants to call."""

    def section_text(self, section: str) -> str: ...


class WebCourseInfo:
    """Adapter: turns "download a page of HTML" into "give me the text of a section"."""

    def __init__(self, site: CourseSite):
        self._site = site

    def section_text(self, section: str) -> str:
        soup = BeautifulSoup(self._site.download(section), "html.parser")
        main = soup.find("main") or soup.body or soup
        for junk in main.find_all(["header", "section", "script", "style"]):  # menus, Prev/Next
            junk.decompose()
        lines = []
        for tag in main.find_all(["h1", "p", "li", "tr"]):
            cells = tag.find_all(["td", "th"]) if tag.name == "tr" else [tag]
            text = " | ".join(" ".join(c.get_text(" ").split()) for c in cells)
            if text and text not in lines:
                lines.append(text)
        return "\n".join(lines)


mcp = MCPServer("course-site", version="1.0.0")
course: CourseInfo = WebCourseInfo(CourseSite())


@mcp.tool(annotations=ToolAnnotations(read_only_hint=True))
def get_syllabus(section: Section) -> dict:
    """Read one section of the official CS319 course web site.

    outline: topics and book chapters, WITHOUT weeks or dates.
    grading: exam and project weights.
    project-schedule: which chapter or event is in which week.
    """
    try:
        return {"section": section, "text": course.section_text(section)}
    except PageNotFound:
        raise ToolError(f"DON'T RETRY: the site has no '{section}' page.") from None
    except SiteDown as e:
        raise ToolError(f"RETRY LATER: the course site did not answer ({e}). "
                        "Tell the user; do not guess the content.") from None


if __name__ == "__main__":
    mcp.run()  # stdio
