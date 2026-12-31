"""ADAPTEE 3: the group project's GitHub repository (mock). Do not change this file.

This is not the real GitHub: the project, its issues and its files are made up
and live in data/github. The interface follows the GitHub REST API, though:

  - every call returns a pair (status_code, json_body); errors are ordinary
    return values, not exceptions
  - issue objects carry many fields that an assistant does not need
  - file contents come base64-encoded

Issues that you create are saved in data/github/issues_local.json. Delete that
file to start over.
"""

import base64
import json
import os
from pathlib import Path

DATA = Path(__file__).parent.parent / "data" / "github"
LOCAL = DATA / "issues_local.json"
RATE_LIMITED = (403, {"message": "API rate limit exceeded", "retry_after_seconds": 42})


class GitHubApi:
    def get_issues(self, state: str = "open") -> tuple[int, list | dict]:
        """GET /repos/{repo}/issues?state=open|closed|all"""
        if self._failing():
            return RATE_LIMITED
        return 200, [i for i in self._issues() if state in ("all", i["state"])]

    def get_tree(self) -> tuple[int, dict]:
        """GET /repos/{repo}/git/trees/main?recursive=1: the paths of all files"""
        if self._failing():
            return RATE_LIMITED
        root = DATA / "repo"
        paths = sorted(p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file())
        return 200, {"sha": "4f1c2ab", "truncated": False,
                     "tree": [{"path": p, "type": "blob", "mode": "100644"} for p in paths]}

    def get_contents(self, path: str) -> tuple[int, dict]:
        """GET /repos/{repo}/contents/{path}. "content" is base64. 404 if there is no such file."""
        if self._failing():
            return RATE_LIMITED
        if path not in [f["path"] for f in self.get_tree()[1]["tree"]]:
            return 404, {"message": "Not Found"}
        raw = (DATA / "repo" / path).read_bytes()
        return 200, {"type": "file", "path": path, "size": len(raw), "encoding": "base64",
                     "content": base64.b64encode(raw).decode()}

    def post_issue(self, payload: dict) -> tuple[int, dict]:
        """POST /repos/{repo}/issues with {"title", "body"}. 201 when created, 422 if invalid."""
        if self._failing():
            return RATE_LIMITED
        if not payload.get("title"):
            return 422, {"message": "Validation Failed", "errors": [{"field": "title", "code": "missing_field"}]}
        number = max(i["number"] for i in self._issues()) + 1
        issue = {
            "id": 9_000_000 + number, "node_id": f"I_kw{number:06d}", "number": number,
            "state": "open", "title": payload["title"], "body": payload.get("body", ""),
            "user": {"login": "course-assistant", "type": "Bot"}, "labels": [], "comments": 0,
            "html_url": f"https://github.example/cs319-group/campus-market/issues/{number}",
        }
        saved = json.loads(LOCAL.read_text(encoding="utf-8")) if LOCAL.exists() else []
        LOCAL.write_text(json.dumps(saved + [issue], indent=2, ensure_ascii=False), encoding="utf-8")
        return 201, issue

    @staticmethod
    def _issues() -> list[dict]:
        issues = json.loads((DATA / "issues.json").read_text(encoding="utf-8"))
        if LOCAL.exists():
            issues += json.loads(LOCAL.read_text(encoding="utf-8"))
        return issues

    @staticmethod
    def _failing() -> bool:
        """WORKSHOP_FAIL=github makes every call fail, so you can see how your errors work."""
        return os.environ.get("WORKSHOP_FAIL") == "github"
