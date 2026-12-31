"""ADAPTEE 1: a Google Drive folder with the CS319 design pattern slides. Do not change this file.

The folder is real and public:
https://drive.google.com/drive/folders/1ylA2fuIGgOjeety-vsKcYb49UFfR_Om7

Its interface follows the Google Drive v3 API: camelCase JSON, opaque file ids,
PDF content as raw bytes, and an exception for every HTTP error.

Listing a folder through the real API needs a key, so the list is a saved copy
(data/drive/files.json). File contents come from Drive the first time and from
data/drive/cache after that, so the workshop also works offline.
"""

import json
import os
from pathlib import Path

import httpx

DATA = Path(__file__).parent.parent / "data" / "drive"
CACHE = DATA / "cache"
DOWNLOAD = "https://drive.usercontent.google.com/download"


class DriveHttpError(Exception):
    """status 404: no such file. 429 or 503: temporary, the same call may work later."""

    def __init__(self, status: int, reason: str):
        super().__init__(f"<HttpError {status} \"{reason}\">")
        self.status = status
        self.reason = reason


class DriveApi:
    def files_list(self, name_contains: str = "") -> dict:
        """Files in the folder: {"kind": ..., "files": [{"id", "name", "mimeType", ...}]}"""
        self._maybe_fail()
        hits = [f for f in self._files() if name_contains.lower() in f["name"].lower()]
        return {"kind": "drive#fileList", "incompleteSearch": False, "files": hits}

    def files_get_media(self, fileId: str) -> bytes:
        """The content of one file: the raw bytes of a PDF."""
        self._maybe_fail()
        if fileId not in [f["id"] for f in self._files()]:
            raise DriveHttpError(404, f"File not found: {fileId}.")
        cached = CACHE / f"{fileId}.pdf"
        if not cached.exists():
            content = self._download(fileId)
            CACHE.mkdir(exist_ok=True)
            cached.write_bytes(content)
        return cached.read_bytes()

    @staticmethod
    def _files() -> list[dict]:
        return json.loads((DATA / "files.json").read_text(encoding="utf-8"))

    @staticmethod
    def _download(file_id: str) -> bytes:
        try:
            r = httpx.get(DOWNLOAD, params={"id": file_id, "export": "download"},
                          timeout=30, follow_redirects=True)
        except httpx.TransportError as e:
            raise DriveHttpError(503, f"network problem: {type(e).__name__}") from None
        if r.status_code != 200:
            raise DriveHttpError(r.status_code, r.reason_phrase)
        if not r.content.startswith(b"%PDF"):
            raise DriveHttpError(503, "Drive did not return the file")
        return r.content

    @staticmethod
    def _maybe_fail():
        """WORKSHOP_FAIL=drive makes every call fail, so you can see how your errors work."""
        if os.environ.get("WORKSHOP_FAIL") == "drive":
            raise DriveHttpError(503, "Service Unavailable")
