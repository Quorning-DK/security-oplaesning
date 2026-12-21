#!/usr/bin/env python3
"""Rebuild quiz/questions.json from a db_list dump of the artifact's `questions` collection.

Usage: python3 -I tools/quiz_from_db.py <db_list as_file output> [repo]
The dump has one JSON object per line: {"id":..., "data":{...}, ...}.
The artifact database is the source of truth; this keeps the repo copy in sync.
"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quiz_add import SUBJECTS
src = sys.argv[1]
repo = sys.argv[2] if len(sys.argv) > 2 else "."
qs = []
for line in open(src):
    line = line.strip()
    if not line:
        continue
    r = json.loads(line)
    d = r.get("data")
    if not isinstance(d, dict) or not isinstance(d.get("options"), list) or len(d["options"]) != 4:
        continue
    keep = ("subject", "added", "question", "options", "answer", "explanation", "details", "slides", "book")
    qs.append({"id": r["id"], **{k: d.get(k) for k in keep}})
order = list(SUBJECTS)
qs.sort(key=lambda q: (order.index(q["subject"]) if q["subject"] in order else 99, q["id"]))
path = os.path.join(repo, "quiz", "questions.json")
json.dump({"subjects": SUBJECTS, "questions": qs}, open(path, "w"), ensure_ascii=False, indent=1)
print(f"{len(qs)} questions written to {path}")
