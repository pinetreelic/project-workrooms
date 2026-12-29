"""Run each standalone package with isolated imports, with no real service calls."""
import importlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def load_package(product):
    folder = ROOT / "project-workrooms" / product / "scripts"
    with patch.object(sys, "path", [str(folder), *sys.path]), patch.dict(sys.modules):
        for name in ("host_tool", "adapters", "portable", "strategy", "workrooms"):
            sys.modules.pop(name, None)
        return importlib.import_module("host_tool")


class Scaling:
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.enter(patch.object(self.host.Path, "cwd", return_value=Path(tmp.name)))
        self.enter(patch.dict(os.environ, WORKROOMS_MAX_WORKERS="2"))
        self.enter(patch.object(self.host, "check_access", return_value="list_ok"))
        self.enter(patch.dict(self.host.ADAPTERS, {self.host.PLATFORM: lambda: self}))
        self.calls = []
        self.lock = threading.Lock()
        self.active = self.peak = 0
        self.reply = None
        self.barrier = None

    def enter(self, mock):
        mock.start()
        self.addCleanup(mock.stop)

    def executable(self):
        return "mock"

    def turn(self, prompt, room, directory, timeout):
        with self.lock:
            self.calls.append((directory.name, room))
            self.active += 1
            self.peak = max(self.peak, self.active)
        if self.barrier and room is None and (self.barrier.parties == 5 or directory.name != "room-E"):
            self.barrier.wait(timeout=5)
        time.sleep(0.01)
        with self.lock:
            self.active -= 1
        return directory.name, self.reply or prompt.splitlines()[-1]

    def run_plan(self, counts, text="test"):
        tasks = {k: [dict(instruction=f"{k}-{i}") for i in range(n)] for k,n in counts.items()}
        return self.host.dispatch(dict(origin="00000000-0000-4000-8000-000000000001",
                                  text=text, tasks_json=json.dumps(tasks)))

    def test_parallel_and_resume(self):
        self.barrier = threading.Barrier(2)
        counts = {k: 2 if k != "E" else 1 for k in "ABCDE"}
        report = self.run_plan(counts)
        self.assertEqual(report["status"], "review")
        self.assertEqual(self.peak, 2)
        self.assertEqual(len(self.calls), 9)
        self.assertTrue(all(s is None for _,s in self.calls[:5]))
        self.assertTrue(all(k == s for k,s in self.calls[5:]))
        self.assertEqual(self.run_plan(counts), report)
        self.assertEqual(len(self.calls), 9)

    def test_more_than_eight_in_one_room(self):
        self.assertEqual(self.run_plan({"A": 12})["status"], "review")
        self.assertEqual(len(self.calls), 12)

    def test_stall(self):
        self.reply = "unchanged"
        report = self.run_plan({"A": 10})
        self.assertEqual(report["status"], "blocked")
        self.assertIn("no progress", report["rooms"]["A"]["status"])
        self.assertEqual(len(self.calls), 3)

    def test_failure_stops_queue(self):
        self.reply = "BLOCKED: unavailable"
        report = self.run_plan(dict.fromkeys("ABCDE", 2))
        self.assertEqual(report["status"], "blocked")
        self.assertEqual(len(self.calls), 2)
        self.assertEqual(report["rooms"]["E"]["status"], "waiting")

    def test_five_at_once_when_configured(self):
        os.environ["WORKROOMS_MAX_WORKERS"] = "5"
        self.barrier = threading.Barrier(5)
        self.assertEqual(self.run_plan(dict.fromkeys("ABCDE", 1))["status"], "review")
        self.assertEqual(self.peak, 5)

    def test_mcp_input_errors(self):
        args = dict(origin="00000000-0000-4000-8000-000000000001", text="private-example")
        cases = [(dict(args, origin="bad"), "UUID"), (dict(args, tasks_json="{}"), "room"),
                 (dict(args, tasks_json="{"), "valid JSON")]
        requests = [dict(id=i, method="tools/call", params=dict(name="run_current", arguments=a))
                    for i, (a, _) in enumerate(cases)]
        proc = subprocess.run([sys.executable, "-B", self.host.__file__],
                              input="".join(json.dumps(r) + "\n" for r in requests),
                              text=True, capture_output=True, check=True, timeout=10)
        self.assertNotIn(args["text"], proc.stdout)
        replies = proc.stdout.splitlines()
        self.assertEqual(len(replies), len(cases))
        for line, (_, hint) in zip(replies, cases):
            result = json.loads(line)["result"]
            self.assertTrue(result["isError"])
            self.assertIn(hint, result["content"][0]["text"])

    def test_plain_text(self):
        self.reply = "First line\nSecond line"
        result = self.run_plan({"A": 1}, "Review the interface")
        self.assertEqual(result["rooms"]["A"]["latest"]["result"], self.reply)

    def test_implicit_plan(self):
        result = self.host.dispatch(dict(origin="00000000-0000-4000-8000-000000000001",
                                         text="실행실 A에서는 설계 B에서는 검토"))
        self.assertEqual(set(result["rooms"]), {"A", "B"})

    def test_worker_setting(self):
        os.environ["WORKROOMS_MAX_WORKERS"] = "0"
        with self.assertRaises(ValueError):
            self.run_plan({"A": 1})
        os.environ["WORKROOMS_MAX_WORKERS"] = "1"
        self.assertEqual(self.run_plan({"A": 1})["status"], "review")

    def test_explicit_plan(self):
        result = self.run_plan({"A": 2, "B": 1}, "실행실 A에서는 검토 B에서는 작성")
        self.assertEqual(result["rooms"]["A"]["latest"]["revision"], 2)
        self.assertEqual(list(self.host.named_tasks("실행실 A에서는 API에서 검토 B에서는 작성")), ["A","B"])

    def test_parsers(self):
        names = ["A","B","C","D","E","AA"]
        self.assertEqual(list(self.host.named_tasks(" ".join("실행실 "+k+"에서는 검토" for k in names))), names)


class TestCodex(Scaling, unittest.TestCase):
    host = load_package("codex")


class TestAntigravity(Scaling, unittest.TestCase):
    host = load_package("antigravity")


class TestClaudeCode(Scaling, unittest.TestCase):
    host = load_package("claude-code")


if __name__ == "__main__":
    unittest.main()
