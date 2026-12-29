# Generated from src/runtime/host_tool.py by tools/sync_packages.py.
"""Single-app tool, pinned to the packaged adapter. Never accepts a target product."""
import hashlib
import json
import os
from pathlib import Path
import sys
import uuid

from portable import utf8_console
from strategy import named_tasks
from workrooms import ADAPTERS, check_access, encode, execute, require, save, validate, worker_count

PLATFORM, = ADAPTERS
TOOL = {
    "name": "run_current",
    "description": "Run independent sessions inside " + PLATFORM + " only. One explicit user request. Non-sensitive text only.",
    "inputSchema": {
        "type": "object", "additionalProperties": False, "required": ["origin", "text"],
        "properties": {
            "origin": {"type": "string", "description": "Current real host session ID"},
            "text": {"type": "string", "description": "Original user task, verbatim"},
            "tasks_json": {"type": "string", "description": 'For unstructured tasks. JSON map of room IDs to turns e.g. {"A":[{"instruction":"Review data"}]}'}
        }
    }
}


def dispatch(args):
    require(isinstance(args,dict) and set(args) in ({"origin","text"},{"origin","text","tasks_json"}), "invalid arguments")
    require(all(isinstance(v, str) for v in args.values()), "invalid arguments")
    try:
        origin = str(uuid.UUID(args["origin"]))
    except ValueError:
        raise ValueError("invalid origin") from None
    text = args["text"].strip()
    require(0 < len(text) <= 12000, "invalid text")
    try:
        tasks = json.loads(args["tasks_json"]) if "tasks_json" in args else named_tasks(text)
    except json.JSONDecodeError:
        raise ValueError("invalid tasks_json") from None
    key = "request-" + hashlib.sha256(text.encode()).hexdigest()[:16]
    plan = dict(origin=origin, platform=PLATFORM, tasks=tasks, request=key)
    validate(plan)
    require(len(encode(tasks)) <= 48000, "limit")
    root = Path.cwd() / ".workroom-data" / origin / key
    adapter = ADAPTERS[PLATFORM]()
    if (root / "report.json").exists():
        require(json.loads((root / "plan.json").read_text(encoding="utf-8")) == plan, "different plan")
        return json.loads((root / "report.json").read_text(encoding="utf-8"))
    access = check_access(PLATFORM, adapter.executable())
    require(access in ("list_ok", "unchecked"), "session access")
    worker_count()  # Reject invalid concurrency before reserving a request.
    root.mkdir(mode=0o700, parents=True, exist_ok=False)
    save(root / "plan.json", plan)
    return execute(plan, root, adapter, 150)


def error_message(exc):
    if isinstance(exc, FileExistsError):
        return "Request already started. Check its saved state before retrying."
    if isinstance(exc, PermissionError):
        return "Check workspace and CLI permissions."
    if isinstance(exc, FileNotFoundError):
        return "Check the CLI executable and saved request files."
    hints = {
        "invalid origin": "Use the current session UUID for origin.",
        "invalid arguments": "Provide origin and text as strings, with optional tasks_json.",
        "invalid text": "Provide 1 to 12000 characters of text.",
        "invalid tasks_json": "Pass tasks_json as a valid JSON string.",
        "missing tasks": "Provide tasks_json with at least one room and instruction.",
        "different plan": "This request already has a plan. Review it or change the request text.",
        "session access": "Check CLI login and session access.",
        "limit": "Shorten the task plan to 48000 characters.",
        "WORKROOMS_MAX_WORKERS must be positive": "Set WORKROOMS_MAX_WORKERS to a positive integer.",
    }
    if isinstance(exc, ValueError):
        return hints.get(str(exc), "Check room names and provide a nonempty instruction for each turn.")
    return "Check the local CLI and saved request state before retrying."


def main():
    os.umask(0o077)
    utf8_console()
    for line in sys.stdin:
        try:
            req = json.loads(line)
            if not isinstance(req, dict) or "id" not in req:
                continue
            msg = dict(jsonrpc="2.0", id=req["id"])
            method = req.get("method")
            params = req.get("params", {})
            if not isinstance(params, dict) or (method == "initialize" and "protocolVersion" not in params):
                msg["error"] = dict(code=-32602, message="Invalid parameters")
            elif method == "initialize":
                msg["result"] = dict(protocolVersion=req["params"]["protocolVersion"],
                                     capabilities={"tools": {}}, serverInfo={"name": "workrooms", "version": "1.0.0"})
            elif method == "tools/list":
                msg["result"] = {"tools": [TOOL]}
            elif method == "ping":
                msg["result"] = {}
            elif method == "tools/call" and params.get("name") == TOOL["name"]:
                try:
                    report = dispatch(params.get("arguments"))
                    msg["result"] = {"content": [{"type": "text", "text": encode(report)}]}
                except Exception as exc:
                    msg["result"] = {"isError": True, "content": [{"type": "text", "text": error_message(exc)}]}
            else:
                msg["error"] = dict(code=-32601, message="Unknown method")
            print(encode(msg), flush=True)
        except (ValueError, TypeError, KeyError):
            continue


if __name__ == "__main__":
    main()
