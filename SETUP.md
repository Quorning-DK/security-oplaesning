# Setup guide: use this repo to study for Introduction to Security 2026

This repo turns the ITU course **Introduction to Security 2026** into a searchable study kit: every lecture's slides as text, the course textbook split by chapter, a glossary of ~550 terms, past exams, and an exam-style multiple-choice quiz. It was built with Claude, and works best with Claude, but you can use most of it with no setup at all.

> The repo contains text extracted from course material (slides, textbook, exams). Share it only with people taking the course.

There are three ways to use it, from no setup to full setup:

| | What you get | What you need |
|---|---|---|
| **1. Offline quiz** | All current quiz questions in one file, on any device | A browser |
| **2. Read the repo** | Glossary, lecture indexes, textbook, exams | A browser or text editor |
| **3. Your own Claude setup** | Ask Claude questions about the pensum, your own quiz page that syncs between phone and laptop, new questions every morning | A Claude account with Claude Code (Pro or higher) |

---

## 1. Offline quiz (no setup)

Open **[quiz/quiz-offline.html](quiz/quiz-offline.html)** in a browser. On GitHub, download the file (the "Download raw file" button) and open it; on your phone, save it and open it with the browser.

It is the same page as the online quiz, with every question built in:

- Choose **All subjects** (questions in a random order, mixed) or one subject (newest first).
- Choose **To practise** (questions you haven't answered yet plus the ones you got wrong last time, marked "Missed before", until you get them right), **Missed** (only the ones you got wrong) or **All**.
- Tap an option, or press A–D / 1–4 on a keyboard. The options are shuffled every time, so you can't memorise "it's C".
- After answering you see whether you were right, a short explanation, a **full explanation** (the concept, why the right option is right, why each wrong one is wrong, an exam tip), and where to read it: lecture + slide number and textbook section.
- **Skip** moves on without answering, **Next question** (or Enter) continues after answering.
- The bottom of the page shows your progress per subject.

Your answers are saved in that browser only. The file is a snapshot: to get newer questions, download it again from the repo (the daily job rebuilds it), or rebuild it yourself with `python3 tools/build_offline_quiz.py`.

The questions are written by Claude from the slides and textbook and checked against them, but they are **not official**. If one looks wrong, check the referenced slide.

## 2. Read the repo (no setup)

Start with [README.md](README.md), which has the lecture schedule and reading list. Then:

| To… | Open |
|---|---|
| Look up a term fast | [GLOSSARY.md](GLOSSARY.md): definition, slide, textbook §, lecture |
| Study one lecture | `lectures/NNN-*/INDEX.md`: slide-by-slide map to the textbook, concept table, the lecture quiz with answers, and **Gaps and pitfalls** (where the slides and book disagree, common exam traps) |
| Read the textbook | [book/INDEX.md](book/INDEX.md), one file per chapter |
| Quote a slide exactly | `lectures/NNN-*/sources/*.md` (`## Slide N`) |
| Practise old exams | `exams/` (solutions in `*-solution-exam.md`) |
| See all quiz questions as data | [quiz/questions.json](quiz/questions.json) |

Two things worth knowing for the exam: the course's CIA triad is Confidentiality, Integrity, **Availability** (the textbook uses Authenticity), and many topics are **slides only** (group theory, AES internals, TLS sub-protocols, access-control models, ATT&CK/Diamond/forensics, pentest methodology). The lecture INDEX files say which.

## 3. Your own Claude setup

### 3a. Get your own copy of the repo

The original repo is private, so ask its owner to add you, or to send you a zip. Then make **your own private repo** on GitHub and push the contents to it (or fork it, if you were added to the original). Your own copy is what Claude will work in, and where your daily questions get saved.

### 3b. Ask Claude about the pensum

1. Go to [claude.ai/code](https://claude.ai/code), connect GitHub, and start a session on your repo. (Or a Claude project with the repo attached, or Claude Code in a terminal inside the repo.)
2. Claude reads [CLAUDE.md](CLAUDE.md) automatically. It tells Claude to answer from the repo and to always say where a topic is on the slides and in the textbook.
3. Ask things like "What's the difference between Bell-LaPadula and Biba?", "Explain CBC bit flipping with the slide reference", or "Give me the 2018 exam question on TLS and explain the answer".

### 3c. Your own quiz page and daily questions

The quiz page is a Claude **artifact** (a small web page saved in your Claude account) with a database for the questions and your answers, so it syncs between your laptop and phone. A **scheduled task** adds new questions every morning. Both are tied to an account, so you need your own.

**Use the page in this repo, unchanged.** [quiz/index.html](quiz/index.html) is the exact page the original quiz runs (same file, same version). Do not let Claude write or "improve" its own page: that is how you end up with a different, worse quiz. You start with your own empty progress; nobody else's answers are copied.

In a Claude Code session on your repo (on the branch that has `quiz/index.html`), paste this:

```text
Set up my own copy of the daily security quiz from this repo. Do NOT write, redesign or edit
the quiz page: publish quiz/index.html byte for byte as it is in the repo.
1. Read SETUP.md, SESSION_CONTEXT.md and quiz/DAILY.md.
2. Create a new artifact by publishing the file quiz/index.html unchanged (publish_files with
   as "index.html", title "Security exam quiz"). Then declare exactly these capabilities:
   {"db": {"rules": [{"path": "questions", "read": "view", "write": "owner"},
                     {"path": "quiz", "read": "view", "write": "owner"},
                     {"path": "data/users/{self}", "write": "interact"}]}, "user": {}}
3. Load all questions from quiz/questions.json into its database: run
   python3 -I tools/quiz_db_files.py quiz/questions.json <a folder in your working dir> .
   and write the files with db_write_files, op "set", paths questions/<id> (at most 50 per call),
   plus meta.json to the path quiz/meta. Check with db_list that the count matches
   quiz/questions.json.
4. Open the page and check it shows the subjects, questions with four shuffled options, and the
   short and full explanation after answering. If not, fix the data, not the page.
5. Replace the old artifact slug and URL in quiz/DAILY.md and SESSION_CONTEXT.md with my new ones.
6. Create a scheduled task that runs every day at 07:43 Europe/Copenhagen in a fresh session, with
   push notifications, which follows quiz/DAILY.md to add 3 new questions per subject (24 a day),
   each with a short and a full explanation, and pushes them to this repo.
7. Commit, and give me the link to my quiz page.
```

Change the time, the number of questions or the subjects in that text if you want something else. Open the quiz link on your phone (signed in to the Claude app or claude.ai) and add it to your home screen.

If you skip step 5, your quiz still works with the questions you loaded; you can ask Claude to "add N new quiz questions following quiz/DAILY.md" whenever you like.

## How it was built (if you want to change it)

- `tools/`: scripts that extracted the PDFs, built the glossary, and manage the quiz (`quiz_add.py` adds questions, `quiz_db_files.py` prepares them for the artifact database, `quiz_from_db.py` syncs the database back to `quiz/questions.json`, `build_offline_quiz.py` builds the offline file).
- [quiz/DAILY.md](quiz/DAILY.md): the subjects, the daily procedure, and the rules for writing exam-style questions.
- [SESSION_CONTEXT.md](SESSION_CONTEXT.md): the full briefing Claude reads, including what is still not done.
