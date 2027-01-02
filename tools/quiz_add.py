#!/usr/bin/env python3
"""Add quiz questions to quiz/questions.json.

Usage: python3 -I tools/quiz_add.py <new.json> [repo]

<new.json> is a JSON list of objects with keys:
  s (subject id), q (question), o (4 options, the CORRECT one FIRST),
  e (short explanation, 2-4 sentences), x (full explanation, about 150-200 words, paragraphs
  separated by blank lines), sl (slide ref), bk (textbook ref), and optional d (date added, YYYY-MM-DD).
The script shuffles the options (seeded by the question id, so it is reproducible),
assigns ids <subject>-NNN, and appends to quiz/questions.json.
"""
import json, random, sys, os, datetime

SUBJECTS = {
    "goals": "Security goals & principles",
    "net": "Network security",
    "sym": "Symmetric cryptography",
    "asym": "Asymmetric crypto & key exchange",
    "chan": "Secure channels, PKI & TLS",
    "aac": "Authentication & access control",
    "fw": "Frameworks, forensics & detection",
    "pen": "Penetration testing",
}

def main():
    new = json.load(open(sys.argv[1]))
    repo = sys.argv[2] if len(sys.argv) > 2 else "."
    path = os.path.join(repo, "quiz", "questions.json")
    data = json.load(open(path)) if os.path.exists(path) else {"subjects": SUBJECTS, "questions": []}
    data["subjects"] = SUBJECTS
    qs = data["questions"]
    seen = {q["question"].strip().lower() for q in qs}
    today = datetime.date.today().isoformat()
    added = []
    for n in new:
        s = n["s"]
        assert s in SUBJECTS, s
        assert len(n["o"]) == 4, n["q"]
        assert len(n.get("x", "").split()) >= 80, "missing or too short full explanation (x): " + n["q"][:60]
        if n["q"].strip().lower() in seen:
            print("skip duplicate:", n["q"][:60]); continue
        num = 1 + sum(1 for q in qs if q["subject"] == s)
        qid = f"{s}-{num:03d}"
        rng = random.Random(qid)
        order = list(range(4)); rng.shuffle(order)
        opts = [n["o"][i] for i in order]
        q = {"id": qid, "subject": s, "added": n.get("d", today), "question": n["q"],
             "options": opts, "answer": order.index(0), "explanation": n["e"], "details": n["x"],
             "slides": n["sl"], "book": n["bk"]}
        qs.append(q); seen.add(n["q"].strip().lower()); added.append(q)
    json.dump(data, open(path, "w"), ensure_ascii=False, indent=1)
    json.dump(added, open(os.path.join(repo, "quiz", "last-added.json"), "w"), ensure_ascii=False, indent=1)
    print(f"added {len(added)}; total {len(qs)}; answer positions:", [q["answer"] for q in added])

if __name__ == "__main__":
    main()
