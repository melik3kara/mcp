"""ADAPTEE 2: the CS319 course web site. Do not change this file.

There is no API here at all: you ask for a page and you get HTML that was
written for people.

Default: the pages saved in data/site, so the workshop works offline.
Live site: set COURSE_SITE=live.
"""

import os
from pathlib import Path

import httpx

DATA = Path(__file__).parent.parent / "data" / "site"
BASE = "https://www.cs.bilkent.edu.tr/~eraytuzun/teaching/cs319/"


class PageNotFound(LookupError):
    """The site has no such page."""


class SiteDown(ConnectionError):
    """The site did not answer. The same request may work later."""


class CourseSite:
    def download(self, page: str) -> str:
        """Raw HTML of one page, for example download("grading")."""
        if os.environ.get("WORKSHOP_FAIL") == "site":
            raise SiteDown("timed out")
        if os.environ.get("COURSE_SITE") != "live":
            path = DATA / f"{page}.html"
            if not path.is_file():
                raise PageNotFound(page)
            return path.read_text(encoding="utf-8")
        try:
            r = httpx.get(BASE + page, timeout=20, follow_redirects=True)
        except httpx.TransportError as e:
            raise SiteDown(type(e).__name__) from None
        if r.status_code == 404:
            raise PageNotFound(page)
        if r.status_code != 200:
            raise SiteDown(f"HTTP {r.status_code}")
        return r.text
