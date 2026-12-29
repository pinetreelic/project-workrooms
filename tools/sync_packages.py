"""Generate standalone CLI files while keeping existing install paths stable."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = ("codex", "antigravity", "claude-code")
HEADER = "# Generated from src/runtime/{name} by tools/sync_packages.py.\n"


def sync(check=False):
    stale = []
    for source in sorted((ROOT / "src/runtime").glob("*.py")):
        content = HEADER.format(name=source.name) + source.read_text(encoding="utf-8")
        for product in PRODUCTS:
            dest = ROOT / "project-workrooms" / product / "scripts" / source.name
            if dest.is_file() and dest.read_text(encoding="utf-8") == content:
                continue
            stale.append(dest.relative_to(ROOT))
            if not check:
                dest.write_text(content, encoding="utf-8")
    if check and stale:
        raise SystemExit("Run python3 tools/sync_packages.py to refresh " + ", ".join(map(str, stale)))
    print(f"Packages checked: {len(PRODUCTS)}. Files updated: {len(stale)}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on out-of-date packages")
    sync(parser.parse_args().check)
