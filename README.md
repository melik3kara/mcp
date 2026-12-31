# CS319 workshop: From Adapter to MCP

We connect an open-source model on your own computer to three sources: lecture slides in Drive, the course web site, and a (mock) GitHub repository of a group project. An MCP server sits in front of each source and plays the role of the Adapter pattern from class.

- **Handout and task:** [docs/cs319-mcp-workshop.pdf](docs/cs319-mcp-workshop.pdf)
- **Starter code:** [starter/](starter/)

## Before the workshop

Please do this at home. You need about 10 GB of free disk space. Page 2 of the handout has the same steps and a list of common problems.

1. Install **uv**. It installs Python packages, runs Python projects, and downloads Python if you do not have it.
   - macOS and Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows (PowerShell): `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`
   - Check in a new terminal: `uv --version`
2. Install **Ollama**. It downloads open-source AI models and runs them on your own computer.
   - macOS and Windows: download it from [ollama.com/download](https://ollama.com/download) and open it once
   - Linux: `curl -fsSL https://ollama.com/install.sh | sh`
   - Check in a new terminal: `ollama -v`
3. Get the code and the model. Every line of `check_setup.py` should say OK.

```bash
git clone https://github.com/melik3kara/mcp.git
cd mcp/starter
uv sync
ollama pull qwen3.5:4b
uv run check_setup.py
uv run host.py "What percentage is the final exam?"
```

## Where the data comes from

- **Slides:** the CS319 design pattern slides in a [public Drive folder](https://drive.google.com/drive/folders/1ylA2fuIGgOjeety-vsKcYb49UFfR_Om7), one PDF per pattern.
- **Course web site:** `data/site` holds copies of three pages of the [CS319 site](https://www.cs.bilkent.edu.tr/~eraytuzun/teaching/cs319/), saved on 30 December 2026.
- **GitHub:** the group project in `data/github` is made up for this workshop.
