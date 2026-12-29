#!/usr/bin/env python3
"""Build quiz/quiz-offline.html: the quiz page with all questions built in.

Usage (from the repo root): python3 -I tools/build_offline_quiz.py [repo]
The result is one HTML file that works in any browser, offline, with no Claude
account. Progress is kept in the browser's localStorage (per device).
"""
import json, sys, os, datetime
repo = sys.argv[1] if len(sys.argv) > 1 else "."
page = open(os.path.join(repo, "quiz", "index.html"), encoding="utf-8").read()
data = json.load(open(os.path.join(repo, "quiz", "questions.json"), encoding="utf-8"))
data["built"] = datetime.date.today().isoformat()
blob = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
marker = "<script>\n{\nconst $=id=>"
assert marker in page, "quiz/index.html changed: update the marker in build_offline_quiz.py"
page = page.replace(marker, "<script>window.QUIZ_DATA=" + blob + ";</script>\n" + marker, 1)
page = page.replace("<title>Security exam quiz</title>", "<title>Security exam quiz (offline)</title>", 1)
out = os.path.join(repo, "quiz", "quiz-offline.html")
open(out, "w", encoding="utf-8").write(page)
print(f"wrote {out} with {len(data['questions'])} questions")
