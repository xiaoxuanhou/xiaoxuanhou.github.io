#!/usr/bin/env python3
"""Create a local draft; never writes into posts/ or performs publication."""
from argparse import ArgumentParser
from datetime import date
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = {
    "foundations": "Foundations",
    "learning-to-decide": "Learning to Decide",
    "what-doesnt-work": "What Doesn't Work",
    "intelligence-at-scale": "Intelligence at Scale",
}
p = ArgumentParser(description=__doc__)
p.add_argument("slug", help="lowercase, hyphenated article slug")
p.add_argument("--category", choices=CATEGORIES, required=True)
p.add_argument("--title", required=True)
args = p.parse_args()
if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", args.slug):
    p.error("slug must contain only lowercase letters, digits, and hyphens")
dest = ROOT / "drafts" / args.slug / "index.qmd"
if dest.exists():
    p.error(f"draft already exists: {dest.relative_to(ROOT)}")
dest.parent.mkdir(parents=True, exist_ok=True)
template = (ROOT / "templates" / "post.qmd").read_text(encoding="utf-8")
template = template.replace('"Replace with your article title"', json.dumps(args.title))
template = template.replace('"YYYY-MM-DD"', json.dumps(date.today().isoformat()))
template = template.replace('["Foundations"]', json.dumps([CATEGORIES[args.category]]))
dest.write_text(template, encoding="utf-8")
print(f"Created private local draft: {dest.relative_to(ROOT)}")
print("When reviewed, move only approved material into posts/" + args.category + "/" + args.slug + "/ and change draft: false.")
