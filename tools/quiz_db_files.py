#!/usr/bin/env python3
"""Write one JSON file per quiz question (for the artifact database), plus quiz/meta.

Usage: python3 -I tools/quiz_db_files.py <questions.json or last-added.json> <outdir> [repo]
Each file <outdir>/<id>.json is the document body for path questions/<id>;
<outdir>/meta.json is the body for quiz/meta (the subject list).
"""
import json, sys, os
src, out = sys.argv[1], sys.argv[2]
repo = sys.argv[3] if len(sys.argv) > 3 else "."
os.makedirs(out, exist_ok=True)
data = json.load(open(src))
qs = data["questions"] if isinstance(data, dict) else data
for q in qs:
    body = {k: v for k, v in q.items() if k != "id"}
    json.dump(body, open(os.path.join(out, q["id"] + ".json"), "w"), ensure_ascii=False)
subjects = json.load(open(os.path.join(repo, "quiz", "questions.json")))["subjects"]
json.dump({"subjects": subjects}, open(os.path.join(out, "meta.json"), "w"), ensure_ascii=False)
print(json.dumps([{"op": "set", "path": "questions/" + q["id"], "file_path": os.path.abspath(os.path.join(out, q["id"] + ".json"))} for q in qs]))
