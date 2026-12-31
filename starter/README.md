# Starter code

The full task is in section 5 of the [handout](../docs/cs319-mcp-workshop.pdf).

| File | What is it? | Who writes it? |
| --- | --- | --- |
| `course_site_server.py` | MCP server for the course web site. A working example: read it first. | given |
| `drive_server.py` | MCP server for Drive | **you** |
| `github_server.py` | MCP server for GitHub | **you** |
| `submission/` | Photos of your two hand-drawn diagrams and one transcript | **you** |
| `apis/` | The sources' own APIs (the Adaptees). Do not change them. | given |
| `data/` | List of the slides, saved course pages, a made-up group project | given |
| `host.py` | A small AI application that connects the Ollama model to all servers | given |
| `servers.json` | The servers that the host starts | given |
| `tests/` | Example tests for the given server | given |

uv and Ollama are not installed yet? See page 2 of the handout.

## Commands

```bash
uv run check_setup.py                # is everything installed?
uv run host.py --list                # which tools does the model see?
uv run host.py "your question"       # one question
uv run host.py                       # chat; an empty line quits
uv run pytest                        # the example tests
```

## Settings (environment variables)

| Variable | Effect |
| --- | --- |
| `WORKSHOP_MODEL=qwen3.5:9b` | Uses another Ollama model |
| `WORKSHOP_FAIL=drive`, `site` or `github` | Pretends that this source is down |
| `COURSE_SITE=live` | Reads the real course site instead of the saved pages |

In Windows PowerShell: `$env:WORKSHOP_FAIL="drive"; uv run host.py "..."`

Issues that you create in the mock GitHub are saved in `data/github/issues_local.json`. Delete that file to start over.
