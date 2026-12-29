"""Run each standalone package in its own process, with no real service calls."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest

if __name__ != "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "project-workrooms/codex/scripts"))
    import host_tool as host
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


class Scaling(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.enter(patch.object(host.Path, "cwd", return_value=Path(tmp.name)))
        self.enter(patch.dict(os.environ, WORKROOMS_MAX_WORKERS="2"))
        self.enter(patch.object(host, "check_access", return_value="list_ok"))
        self.enter(patch.dict(host.ADAPTERS, {host.PLATFORM: lambda: self}))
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
        return host.dispatch(dict(origin="00000000-0000-4000-8000-000000000001",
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

    def test_budget_stops_after_one_correction(self):
        self.reply = "- 인원: 10\n- 총액: 0\n- 잔액: 0\n- 잔여 좌석: 0"
        result = self.run_plan({}, "예산 100만원, 10명, 1인당 1000원, A 15석 5만원")
        self.assertEqual(result["status"], "blocked")
        self.assertEqual(self.calls, [("room-A", None), ("room-A", "room-A")])

    def test_worker_setting(self):
        os.environ["WORKROOMS_MAX_WORKERS"] = "0"
        with self.assertRaises(ValueError):
            self.run_plan({"A": 1})
        os.environ["WORKROOMS_MAX_WORKERS"] = "1"
        self.assertEqual(self.run_plan({"A": 1})["status"], "review")

    def test_explicit_plan(self):
        result = self.run_plan({"A": 2, "B": 1}, "실행실 A에서는 검토 B에서는 작성")
        self.assertEqual(result["rooms"]["A"]["latest"]["revision"], 2)
        self.assertEqual(list(host.named_tasks("실행실 A에서는 API에서 검토 B에서는 작성")), ["A","B"])

    def test_parsers(self):
        names = ["A","B","C","D","E","AA"]
        self.assertEqual(list(host.named_tasks(" ".join("실행실 "+k+"에서는 검토" for k in names))), names)
        venues = "예산 100만원, 10명, 1인당 1000원, " + ", ".join(k+" 15석 5만원" for k in names)
        self.assertEqual(list(host.venue_tasks(venues)), names)

if __name__ == "__main__":
    if len(sys.argv) == 1:
        for folder in sorted((ROOT / "project-workrooms").glob("*/scripts")):
            print(folder.parent.name, flush=True)
            subprocess.run([sys.executable, "-B", __file__, str(folder)], check=True)
    else:
        sys.path.insert(0, sys.argv.pop())
        import host_tool as host
        unittest.main()
