# How to use this repo as the student's security lexicon

**New session? Read [SESSION_CONTEXT.md](SESSION_CONTEXT.md) first**: what this repo is, its sources and layout, how it was built (`tools/`), and what is left to do.

**Standing rule from the student: keep SESSION_CONTEXT.md up to date.** Any session that changes this repo (new files, new indexes, exam analysis, changed layout or scripts, finished or new next steps) must update SESSION_CONTEXT.md in the same commit: fix the affected sections, bump the "Last updated" line, and add a line to its Changelog. Do not commit repo changes without it.

The student studies ITU "Introduction to Security 2026" and asks questions about the pensum. Answer from this repo, cite where it is taught and where to read it.

Lookup order:
1. `grep -i "<term>" GLOSSARY.md` for a quick definition + slide ref + textbook § + lecture.
2. The lecture's `lectures/NNN-*/INDEX.md` for context: slide map, concept table, quiz answers, pitfalls (slides vs book differences).
3. The textbook chapter in `book/NN-*.md` (section headings are `### N.M. Title`; `<!-- pdf page N -->` markers give original PDF pages) for the full explanation.
4. Raw slide text in `lectures/NNN-*/sources/*.md` (`## Slide N`) to quote the slides exactly.
5. Past exams in `exams/` for exam-style questions (raw text; solutions in the `*-solution-exam.md` files).

Rules:
- Always say both where it is on the slides (lecture + slide number) and where in the textbook (§).
- When the slides and book disagree (notation, definitions such as CIA = availability vs authenticity), prefer the slides for the exam and mention the difference.
- Answers marked "(our answer)" in INDEX files were worked out while indexing, not official solutions. Say so when using them.
- Original PDFs are not committed (see .gitignore). They live in the project file `sec26-main.zip`.
