"""Check the local packages without starting model sessions or changing settings."""
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent / "project-workrooms"
CONFIGS = {
    "codex": ".codex/config.toml",
    "antigravity": ".agents/mcp_config.json",
    "claude-code": ".mcp.json",
}
ARGS = ["-B", "-X", "utf8", "scripts/host_tool.py"]


def check(product, config):
    folder = ROOT / product
    base = ".claude" if product == "claude-code" else ".agents"
    skill = folder / base / "skills/project-workrooms/SKILL.md"
    if not re.search(r"^name: project-workrooms$", skill.read_text(encoding="utf-8"), re.M):
        raise ValueError(f"Check skill name in {skill}")
    raw = (folder / config).read_text(encoding="utf-8")
    if product == "codex":
        # Only check the exact simple format shipped here, not arbitrary TOML.
        if not raw.startswith("[mcp_servers.workrooms]\n"):
            raise ValueError("Missing workrooms section")
        server = {}
        for line in raw.splitlines()[1:]:
            key, _, value = line.partition("=")
            if key.strip() in ("command", "args"):
                server[key.strip()] = json.loads(value)
    else:
        server = json.loads(raw)["mcpServers"]["workrooms"]
    if server.get("command") != "python3" or server.get("args") != ARGS:
        raise ValueError(f"Unexpected launch command in {config}")
    requests = [
        dict(id=1, method="initialize", params=dict(protocolVersion="2024-11-05",
             capabilities={}, clientInfo=dict(name="clone-check", version="1"))),
        dict(method="notifications/initialized"),
        dict(id=2, method="tools/list", params={}),
    ]
    data = "".join(json.dumps(dict(item, jsonrpc="2.0")) + "\n" for item in requests)
    proc = subprocess.run(["python3", *ARGS], cwd=folder, input=data, encoding="utf-8",
                          stdout=subprocess.PIPE, timeout=15, check=True)
    init, listing = map(json.loads, proc.stdout.splitlines())
    if init["id"] != 1 or init["result"]["serverInfo"]["name"] != "workrooms":
        raise ValueError("Initialization failed")
    if listing["id"] != 2 or "run_current" not in [t["name"] for t in listing["result"]["tools"]]:
        raise ValueError("Missing run_current tool")


if __name__ == "__main__":
    if sys.version_info < (3, 9):
        sys.exit("Python 3.9+ required")
    failed = False
    for name, path in CONFIGS.items():
        try:
            check(name, path)
            print(f"OK {name} (skill, config, local tool)")
        except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
            print(f"FAIL {name}: {exc}", file=sys.stderr)
            failed = True
    sys.exit(int(failed))
