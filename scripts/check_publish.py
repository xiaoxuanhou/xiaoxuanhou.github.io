#!/usr/bin/env python3
"""Reject tracked private drafts and articles not explicitly cleared for publishing."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
errors = []
git = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
# Ignore parent repositories: validate tracking only if this directory is a Git root.
if git.returncode == 0 and Path(git.stdout.strip()).resolve() == ROOT:
    tracked = subprocess.check_output(["git", "-C", str(ROOT), "ls-files", "-z"]).decode().split("\0")
    for name in filter(None, tracked):
        if name.startswith(("drafts/", "private-notes/")) or ".private." in name or name.split("/")[-1].startswith(".env"):
            errors.append(f"Private file tracked by Git: {name}")
for path in (ROOT / "posts").rglob("*"):
    # Review every source document in the publication tree. Supporting images and data
    # still require manual confidentiality review; this check is intentionally not a DLP tool.
    if path.suffix.lower() in {".md", ".ipynb"}:
        errors.append(f"Use approved .qmd instead of unexpected source format: {path.relative_to(ROOT)}")
    if path.suffix.lower() != ".qmd":
        continue
    relative = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8-sig")
    front = re.match(r"\A---\s*\n(.*?)\n---\s*\n", text, flags=re.S)
    if not front:
        errors.append(f"{relative}: missing YAML front matter")
        continue
    fm = front.group(1)
    if not re.search(r"(?m)^draft:\s*false\s*(?:#.*)?$", fm):
        errors.append(f"{relative}: draft must be explicitly set to false after review")
    for key in ("title", "description", "date", "categories"):
        if not re.search(rf"(?m)^{key}:\s*\S", fm):
            errors.append(f"{relative}: missing {key}")
    if re.search(r"YYYY-MM-DD|Replace with your article title|One precise sentence", fm):
        errors.append(f"{relative}: remove template placeholders")
    if len(relative.parts) < 4 or relative.parts[1] not in {"foundations", "learning-to-decide", "what-doesnt-work", "intelligence-at-scale"} or path.name != "index.qmd":
        errors.append(f"{relative}: use posts/<category>/<slug>/index.qmd")
if errors:
    print("Publication blocked:")
    print("\n".join(f"- {error}" for error in errors))
    sys.exit(1)
print("Publication boundary check passed. No unapproved article files detected.")
