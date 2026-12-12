"""Create the ignored project folders without following links."""
import argparse
from pathlib import Path
import re

parser = argparse.ArgumentParser()
parser.add_argument("repo")
name = parser.parse_args().repo
if not re.fullmatch(r"[a-zA-Z0-9_.-]+", name) or name.endswith("."):
    parser.error("Expected a repository name, not a path")
root = Path(__file__).resolve().parents[1]
base = root / "local" / name
folders = [root / "local", base] + [
    base / part for part in ("_inbox", "documents", "photos", "data", "outputs")
]
for folder in folders:
    if folder.is_symlink() or folder.resolve() != folder:
        raise SystemExit("Unsafe storage path")
    folder.mkdir(exist_ok=True)
print(base)
