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
            raise ProtocolError(f"{self.binary} exit {result.returncode}, check login, model and quota")
        session, response = self.parse(result.stdout)
        identifier(session)
        if room is not None and session != room:
            raise ProtocolError("session changed on resume")
        if not isinstance(response, str) or not response.strip():
            raise ProtocolError("missing result")
        return session, response


def result_envelope(output):
    data = json.loads(output)
    if data.get("is_error") or data.get("subtype", "success") != "success":
        raise ProtocolError("unsuccessful result")
    if data.get("type", "result") != "result" or data.get("error"):
        raise ProtocolError("unexpected response")
    return data["session_id"], data["result"]


class ClaudeCode(CLI):
    binary = "claude"
    parse = staticmethod(result_envelope)

    def arguments(self, room):
        return (["--resume", room] if room else []) + [
            "--output-format", "json", "--tools", "", "--permission-mode", "dontAsk", "-p"]


ADAPTERS = {"claude-code": ClaudeCode}
