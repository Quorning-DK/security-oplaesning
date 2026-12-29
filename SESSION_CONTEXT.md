# Session context — read this first

This file briefs a new Claude session on what this repo is, how it was built, and how to work in it. `CLAUDE.md` (auto-loaded) points here.

**Last updated:** 2026-12-29. **Keep this file current:** every commit that changes the repo must also update this file (sections + Changelog below).

## What this repo is

A study environment for the ITU course **Introduction to Security 2026**. The student wants Claude to act as their **lexicon**: they ask questions about the pensum and Claude answers from this repo, citing where a topic is taught (lecture + slide) and where to read it (textbook §).

Everything here is Markdown text extracted from the course material, plus indexes written on top of it. The original PDFs are **not** committed (`.gitignore` excludes `*.pdf`, `*.zip`); they are in the project file `/mnt/project-files/sec26-main.zip` (the course repo `sec26-main`), which also contains the textbook and exams.

## Sources

| Source | Where in repo | Notes |
|---|---|---|
| Course slides + lecture PDFs (`sec26-main/NNN-*/`) | `lectures/NNN-*/sources/*.md` | One `## Slide N` / `## Page N` section per PDF page. Image-only slides show "_(no extractable text)_". |
| Course page per lecture (`README.md`) | `lectures/NNN-*/course-README.md` | Reading list, exercises, links. |
| Textbook: UC Berkeley CS161 *Computer Security* notes (199-page PDF, https://textbook.cs161.org/) | `book/NN-*.md`, chapters 0–39 | Headings `### N.M. Title`; `<!-- pdf page N -->` markers. |
| Stallings & Brown, *Computer Security: Principles and Practice* 4th ed. — **exercises excerpt only** (ch. 1, 2, 4, 23) | `stallings/exercises.md` | Some Stallings sections live in lecture folders (080: `aut.md` §3.1, `ac.md` §4.1–4.6; 040: `aes.md`). |
| Past exams 2015–2019 (+ solutions) and 2024 SWU exam | `exams/*.md` | Raw text only. **Not analysed yet.** |

## Indexes (built on top of the sources)

- `README.md` — lecture schedule, dates, required reading, slides-only topics, textbook parts outside the pensum.
- `GLOSSARY.md` — ~550 terms A–Z: definition | slide ref | textbook § | lecture. Generated from all `lectures/*/terms.tsv`.
- `book/INDEX.md` — chapter list with section titles and PDF page ranges.
- `book/COVERAGE.md` — textbook chapter → lectures that reference it.
- `lectures/NNN-*/INDEX.md` — per lecture: pensum overview, slide-by-slide → book map, concept → where-to-read table, assigned reading/exercises, quiz with answers, gaps & pitfalls.
- `lectures/NNN-*/terms.tsv` — per-lecture glossary (term, definition, slide ref, textbook ref; tab-separated, no header).

## Daily quiz (exam-style practice)

- The student practises in the **Security exam quiz** artifact (https://claude.ai/artifact/MFyAVBpeLFVt7CyTXSP5aj, slug `a40dcc49-99cd-40d7-8e4f-d389a48e6c74`), which works on phone too. One multiple-choice question per card, 4 options like the exam; after answering it shows the answer, a short explanation, a full explanation (~150-200 words), and slide + textbook refs. The student's answers are saved per account. "All subjects" is shuffled each visit, and the four options are shuffled every time a question is shown; a single subject shows newest first.
- 8 subjects (ids `goals net sym asym chan aac fw pen`, see `quiz/DAILY.md`). Started 2026-12-21 with 5 per subject (40).
- A scheduled task ("Daily security quiz questions", every day 07:43 Europe/Copenhagen) adds 3 new questions per subject (24 a day) and pushes a phone notification. Procedure and writing rules: `quiz/DAILY.md`.
- Questions live in the artifact's database (source of truth). `quiz/questions.json` is the repo copy, `quiz/index.html` the page. Scripts: `tools/quiz_add.py`, `tools/quiz_db_files.py`, `tools/quiz_from_db.py`, `tools/build_offline_quiz.py`.
- Offline copy for anyone without the artifact: `quiz/quiz-offline.html` (all questions built in, progress in the browser). `SETUP.md` is the guide for sharing the repo with classmates.

## Lecture folders

| Folder | Lecture | Content |
|---|---|---|
| 000-about | – | Textbook + Stallings exercises only (no slides) |
| 010-linux-basics | L0 | Exercise sheet |
| 020-introduction | L1 25/08 | Slides `intro26`, quiz, Stallings 1.1/1.5 solutions |
| 030-network-security | L2 01/09 | Slides, quiz, Riser spoofing paper |
| 040-symmetric-cryptography | L3 08/09 | Slides `lecture3`, AES reading, RFC 9771, quiz, solutions |
| 050-asymmetric-cryptography | L4 15/09 | Slides, ElGamal paper B02, quiz, solutions |
| 060-secure-channels | L5 22/09 | Slides `lecture4`, PKI-is-not-dead, protocol narrations paper, quiz, solutions |
| 080-authentication-and-access-control | L7 06/10 | Slides `aac24`, Stallings §3.1 & §4.1–4.6, solutions |
| 090-frameworks-for-cybersecurity | L8 20/10 | Slides `Frameworks` (other deck is an older copy, slide no. −1) |
| 100-pentesting-i | L9 27/10 | Slides `SEC22_1` |
| 110-pentest-project-workshop | L10 03/11 | Course page only |
| 120-pentesting-ii | L11 10/11 | Slides `SEC22_2`, quiz |
| 130-mini-project-presentations | L13 24/11 | Course page only |
| 140-conclusion | L14 01/12 | Course page only (invited lecture: digital forensics) |

Lectures 6 (070 hand-in workshop) and 12 (125 invited lecture 1) are on the schedule but have no folder in `sec26-main`.

## How to answer the student

1. `grep -i "<term>" GLOSSARY.md` → quick definition + refs.
2. Open the lecture `INDEX.md` for context and pitfalls.
3. Read the textbook section in `book/` for the full explanation.
4. Quote slides from `lectures/*/sources/*.md` when exact wording matters.
5. For exam practice, use `exams/` (solutions in `*-solution-exam.md`).

Rules:
- Cite both: lecture + slide number **and** textbook §.
- When slides and book disagree, prefer the slides for the exam and say so (e.g. CIA: course = Availability, book §5.6 = Authenticity).
- Answers marked "(our answer)" were worked out during indexing, not official — say so.
- Many topics are **slides-only** (group theory/DDH, AES internals, OCSP/X.509/TLS sub-protocols, DAC/MAC/RBAC/ABAC/Bell-LaPadula/Biba, Diamond Model/ATT&CK/kill chain/forensics, pentest methodology/hardening/Metasploit/privesc). Answer from the slides and Stallings readings, not the book.
- Answer in the language the student writes in (they may write Danish or English).

## How it was built (to rebuild or extend)

Scripts in `tools/` (run with `python3 -I`, needs `pdftotext`/`pdfinfo` from poppler):
- `build_book.py <textbook.pdf> <unused> <repo>` — splits the textbook into `book/` using a hard-coded chapter→start-page table.
- `extract_lectures.py <sec26-main dir> <repo>` — writes `lectures/*/sources/*.md` and `course-README.md`.
- `merge_glossary.py` (run from repo root) — rebuilds `GLOSSARY.md` and `book/COVERAGE.md` from `terms.tsv` and `INDEX.md` files.
- `lecture_agent_prompt.txt` — the prompt used for the one-subagent-per-lecture indexing (`__L__` = folder name).

To add new material: unzip `sec26-main.zip` to a temp dir, re-run the extract script, index the new lecture with the prompt, then re-run `merge_glossary.py`.

## Status and possible next steps

- Done (2026-12-21): textbook split, all lectures indexed, glossary, coverage map.
- Done (2026-12-21): daily quiz artifact + scheduled task (see "Daily quiz").
- Not done: past-exam analysis (map each exam question to lecture/book section, find recurring topics). The student said "for now" lectures only, so ask before starting it.
- Git: the repo was empty, so `claude/project-thread-e8wox3` is the default branch.

## Changelog

- 2026-12-29: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-027 to -029; 232 in total). Built on the 2026-12-28 branch.
- 2026-12-28: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-024 to -026; 208 in total). Built on the 2026-12-27 branch. Python cache files removed from git and ignored.
- 2026-12-27: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-021 to -023; 184 in total). Built on the 2026-12-26 batch's branch.
- 2026-12-26: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-018 to -020; 160 in total). Merged the earlier daily batches' branch into this one.
- 2026-12-25: Quiz page: the "Not answered" pile is now "To practise" and also holds questions answered wrong last time (marked "Missed before") until answered right. Repo copy synced from the database (136 questions) and offline quiz rebuilt.
- 2026-12-25: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-015 to -017; 136 in total).
- 2026-12-24: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-012 to -014; 112 in total).
- 2026-12-23: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-009 to -011; 88 in total).
- 2026-12-22: 24 quiz questions added (ids goals/net/sym/asym/chan/aac/fw/pen-006 to -008; 64 in total). Fixed `tools/quiz_add.py`, whose duplicate check crashed when `quiz/questions.json` already had questions.
- 2026-12-21: `SETUP.md` added (guide for classmates: offline quiz, reading the repo, own Claude quiz + daily task). Offline quiz `quiz/quiz-offline.html` built by `tools/build_offline_quiz.py` (the page uses built-in `window.QUIZ_DATA` when present); daily procedure now rebuilds it.
- 2026-12-21: Quiz page shuffles the answer options every time a question is shown (letters A-D follow the shown order).
- 2026-12-21: Every quiz question now has a full explanation (`details`, ~150-200 words) shown after answering; written for the 40 existing questions, required by `tools/quiz_add.py` and `quiz/DAILY.md` for new ones.
- 2026-12-21: Quiz page: "All subjects" shows questions in a random order (new shuffle each visit); Skip no longer bounces between two questions.
- 2026-12-21: Daily quiz task changed from 1 to 3 new questions per subject (24 a day), at the student's request; `quiz/DAILY.md`, page note and task prompt updated.
- 2026-12-21: Daily quiz added: `quiz/` (page, 40 questions, DAILY.md procedure), `tools/quiz_*.py`, quiz artifact with database, daily scheduled task.
- 2026-12-21: Repo created. Textbook split into `book/`, lecture PDFs extracted, 13 lectures indexed (one subagent each), `GLOSSARY.md`, `book/COVERAGE.md`, `README.md`, `CLAUDE.md`, this file and `tools/` added. Rule added: keep this file up to date.
