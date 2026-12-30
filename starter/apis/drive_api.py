"""ADAPTEE 1: a Google Drive folder with the lecture slides. Do not change this file.

Its interface follows the Google Drive v3 REST API: camelCase JSON, opaque file
ids, a query language, and an exception for every HTTP error.

Default: a simulated folder in data/drive, so nobody needs a Google account.
Real folder: share it as "anyone with the link", then set GOOGLE_API_KEY and
DRIVE_FOLDER_ID. The two methods below then call the real API.
"""

import json
import os
from pathlib import Path

import httpx

DATA = Path(__file__).parent.parent / "data" / "drive"
BASE = "https://www.googleapis.com/drive/v3/files"


class DriveHttpError(Exception):
    """404: no such file. 429 or 503: temporary, the same call may work later."""

    def __init__(self, status: int, reason: str):
        super().__init__(f"<HttpError {status} \"{reason}\">")
        self.status = status
        self.reason = reason


class DriveApi:
    def __init__(self):
        self._key = os.environ.get("GOOGLE_API_KEY")
        self._folder = os.environ.get("DRIVE_FOLDER_ID")
        self._live = bool(self._key and self._folder)

    def files_list(self, name_contains: str = "") -> dict:
        """Files in the folder: {"kind": ..., "files": [{"id", "name", "mimeType", ...}]}"""
        self._maybe_fail()
        if not self._live:
            files = json.loads((DATA / "files.json").read_text(encoding="utf-8"))
            hits = [f for f in files if name_contains.lower() in f["name"].lower()]
            return {"kind": "drive#fileList", "incompleteSearch": False, "files": hits}
        q = f"'{self._folder}' in parents and trashed = false"
        if name_contains:
            safe = name_contains.replace("\\", "\\\\").replace("'", "\\'")
            q += f" and name contains '{safe}'"
        fields = "kind,incompleteSearch,files(id,name,mimeType,modifiedTime,size,webViewLink)"
        return self._get(BASE, q=q, fields=fields).json()

    def files_export(self, fileId: str, mimeType: str = "text/plain") -> bytes:
        """The content of one Google Slides or Docs file, as plain text bytes."""
        self._maybe_fail()
        if not self._live:
            files = json.loads((DATA / "files.json").read_text(encoding="utf-8"))
            for f in files:
                if f["id"] == fileId:
                    return (DATA / f["localFile"]).read_bytes()
            raise DriveHttpError(404, f"File not found: {fileId}.")
        return self._get(f"{BASE}/{fileId}/export", mimeType=mimeType).content

    def _get(self, url: str, **params) -> httpx.Response:
        try:
            r = httpx.get(url, params={**params, "key": self._key}, timeout=20)
        except httpx.TransportError as e:
            raise DriveHttpError(503, f"network problem: {type(e).__name__}") from None
        if r.status_code != 200:
            raise DriveHttpError(r.status_code, r.reason_phrase)
        return r

    @staticmethod
    def _maybe_fail():
        """WORKSHOP_FAIL=drive makes every call fail, for the failure transcript."""
        if os.environ.get("WORKSHOP_FAIL") == "drive":
            raise DriveHttpError(503, "Service Unavailable")
