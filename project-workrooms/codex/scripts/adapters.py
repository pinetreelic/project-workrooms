"""Translate one text turn into each host's non-interactive CLI protocol."""
import json
import os
import re
import shutil
import subprocess
from pathlib import Path


class ProtocolError(ValueError):
    pass


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_.:-]{0,199}", value):
        raise ProtocolError("invalid session ID")
    return value


class CLI:
    prompt_argument = False
    def executable(self):
        binary = self.binary + ".exe" if os.name == "nt" else self.binary
        located = shutil.which(binary)
        if not located and os.name != "nt":
            candidate = Path.home() / ".local" / "bin" / binary
            if candidate.is_file() and os.access(candidate, os.X_OK):
                located = str(candidate)
        if not located:
            raise FileNotFoundError(self.binary)
        return located

    def turn(self, prompt, room, directory, timeout):
        if room is not None:
            identifier(room)
        command = [self.executable(), *self.arguments(room)]
        if self.prompt_argument:
            command.append(prompt)
            prompt = ""
        result = subprocess.run(command, input=prompt, text=True, encoding="utf-8",
                                cwd=directory, capture_output=True, timeout=timeout)
        if result.returncode:
            # Classify without disclosing raw stdout, prompts or credentials.
            detail = (result.stdout + "\n" + result.stderr).lower()
            reason = "unclassified CLI failure"
            for signals, label in [
                (("model_not_found","model_not_in_accessible_catalog","model is not supported"),"model unavailable in CLI; use the Codex app with the same model"),
                (("insufficient_quota","usage limit"),"usage limit"),
                (("429 too many requests","rate_limit_exceeded"),"rate limited"),
                (("not logged in","unauthorized","authentication failed"),"login required"),
                (("permission denied","operation not permitted"),"permission denied"),
                (("invalid transport","error loading config"),"configuration error")]:
                if any(signal in detail for signal in signals):
                    reason = label
                    break
            raise ProtocolError(f"{self.binary} exit {result.returncode}: {reason}")
        session, response = self.parse(result.stdout)
        identifier(session)
        if room is not None and session != room:
            raise ProtocolError("session changed on resume")
        if not isinstance(response, str) or not response.strip():
            raise ProtocolError("missing result")
        return session, response


class Codex(CLI):
    binary = "codex"

    def arguments(self, room):
        if room:
            return ["exec", "resume", "--json", "--skip-git-repo-check", room, "-"]
        return ["exec", "--json", "--sandbox", "read-only", "--skip-git-repo-check", "-"]

    def parse(self, output):
        events = [json.loads(line) for line in output.splitlines() if line.strip()]
        sessions = [e["thread_id"] for e in events if e["type"] == "thread.started"]
        messages = [e["item"]["text"] for e in events if e["type"] == "item.completed"
                    and e["item"]["type"] == "agent_message"]
        if len(sessions) != 1 or not messages or events[-1]["type"] != "turn.completed":
            raise ProtocolError("incomplete Codex stream")
        if any(e["type"] in ("turn.failed", "error") for e in events):
            raise ProtocolError("Codex stream error")
        return sessions[0], messages[-1]


ADAPTERS = {"codex": Codex}
