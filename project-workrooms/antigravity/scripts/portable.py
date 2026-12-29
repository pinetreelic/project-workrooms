# Generated from src/runtime/portable.py by tools/sync_packages.py.
"""File and console support shared by the skill's Python entry points."""
import os
import re
import sys
from contextlib import contextmanager


def utf8_console():
    for stream in (sys.stdout, sys.stdin, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")


def safe_component(name):
    if (not isinstance(name, str) or len(name) > 96 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", name)
            or name.endswith(".") or re.fullmatch(r"CON|PRN|AUX|NUL|COM[0-9]|LPT[0-9]",
                                                   name.split(".")[0], re.I)):
        raise ValueError("Invalid portable folder name")
    return name


@contextmanager
def exclusive_lock(path):
    with path.open("a+b") as stream:
        if os.name == "nt":
            import msvcrt
            if os.fstat(stream.fileno()).st_size == 0:
                stream.write(b"0")
                stream.flush()
            stream.seek(0)
            try:
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            except OSError as exc:
                raise BlockingIOError("request lock unavailable") from exc
            try:
                yield
            finally:
                stream.seek(0)
                msvcrt.locking(stream.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
            yield
