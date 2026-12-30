"""Is everything ready? Run: uv run check_setup.py"""

import os
import subprocess
import sys

model = os.environ.get("WORKSHOP_MODEL", "qwen3.5:4b")
ok = True


def report(good: bool, text: str, fix: str = "") -> None:
    global ok
    ok &= good
    print("[ OK ]" if good else "[FAIL]", text, "" if good else f"-> {fix}")


report(sys.version_info >= (3, 11), f"Python {sys.version.split()[0]}", "install Python 3.11 or newer")
tests = subprocess.run([sys.executable, "-m", "pytest", "-q"], capture_output=True, text=True)
report(tests.returncode == 0, "the example server answers over MCP", tests.stdout[-600:])
try:
    import ollama
    names = [m.model for m in ollama.list().models]
    report(True, "Ollama is running")
    report(model in names, f"model {model}", f"ollama pull {model}")
except Exception as e:
    report(False, "Ollama is running", f"install it from ollama.com and start it ({type(e).__name__})")
sys.exit(not ok)
