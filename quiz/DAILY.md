# Daily quiz questions: how they are made

The student practises with the **Security exam quiz** artifact (claude.ai artifact slug `a40dcc49-99cd-40d7-8e4f-d389a48e6c74`, https://claude.ai/artifact/MFyAVBpeLFVt7CyTXSP5aj). The page reads its questions from the artifact's database, so adding a question = writing a document; the page itself does not need to be republished.

A scheduled task runs every morning before 08:00 Copenhagen time and adds **three new questions per subject (24 a day)**. It started with 5 per subject on 2026-12-21 (1 per subject a day until the student asked for 3 the same day).

## Where the data lives

| What | Where |
|---|---|
| Questions (source of truth) | Artifact database, collection `questions`, one document per question, id = `<subject>-NNN` |
| Subject list | Artifact database, document `quiz/meta` (`{"subjects": {...}}`) |
| Student's answers | `data/users/<their id>/<question id>`: private to the student, never read or write these |
| Repo copy of all questions | `quiz/questions.json` (rebuilt from the database every run) |
| Last batch added | `quiz/last-added.json` |
| The page | `quiz/index.html` (republish only if the page itself changes) |
| Offline copy | `quiz/quiz-offline.html`: the page with all questions built in, progress in localStorage; rebuilt every run |

Database rules: `questions` and `quiz` are readable by viewers and writable only by the owner.

## Subjects (ids)

| id | Subject | Lectures / sources |
|---|---|---|
| goals | Security goals & principles | L1 `020-introduction` |
| net | Network security | L2 `030-network-security` |
| sym | Symmetric cryptography | L3 `040-symmetric-cryptography` |
| asym | Asymmetric crypto & key exchange | L4 `050-asymmetric-cryptography` |
| chan | Secure channels, PKI & TLS | L5 `060-secure-channels` |
| aac | Authentication & access control | L7 `080-authentication-and-access-control` |
| fw | Frameworks, forensics & detection | L8 `090-frameworks-for-cybersecurity`, L14 `140-conclusion` |
| pen | Penetration testing | L9 `100-pentesting-i`, L11 `120-pentesting-ii` |

## Daily procedure

1. Dump the current questions: `db_list` with slug above, collection `questions`, `limit` 1000, `as_file` true. Then `python3 -I tools/quiz_from_db.py <that file> .` to rebuild `quiz/questions.json`.
2. Read `quiz/questions.json` so you do not repeat a question or an angle already asked. Pick a **new concept** per subject (rotate through the lecture's INDEX.md concept table and quiz, and the slide-by-slide map).
3. Write 24 questions (three per subject id, each on a different concept) to a JSON list file outside the repo, format below, **correct option first**.
4. `python3 -I tools/quiz_add.py <that file> .` shuffles options, assigns ids, appends to `quiz/questions.json` and writes `quiz/last-added.json`.
5. `python3 -I tools/quiz_db_files.py quiz/last-added.json <outdir in your working dir, not /tmp> .` writes one file per question and prints the ops. Call `db_write_files` with those ops (op `set`, path `questions/<id>`, no ifVersion since they are new).
6. Check with `db_list` (collection `questions`) that the count went up by 24.
7. Rebuild the offline copy: `python3 -I tools/build_offline_quiz.py .` (writes `quiz/quiz-offline.html`).
8. Update `SESSION_CONTEXT.md` (Last updated + a Changelog line: "YYYY-MM-DD: 24 quiz questions added (ids ...)"), commit `quiz/` and `SESSION_CONTEXT.md`, push.

Other people can set up their own copy of this (own artifact + own scheduled task): see `SETUP.md` section 3c.

Input format for `quiz_add.py` (one object per question):

```json
{"s": "sym", "q": "Question text…", "o": ["correct option", "wrong 1", "wrong 2", "wrong 3"],
 "e": "Short explanation: why the answer is right and why the tempting wrong ones are wrong (2-4 sentences).",
 "x": "Full explanation (about 150-200 words, paragraphs separated by a blank line, lists as '- ' lines).",
 "sl": "L3 lecture3 s.33-34", "bk": "§6.6"}
```

The full explanation (`x`, stored as `details`) is shown under the short one after the student answers. It must teach the concept, not just repeat the answer: define the concept, walk through why the correct option is right (step by step for calculations and protocol traces), say why each wrong option is wrong (by its content, never by letter: the page shuffles the options every time), and end with an exam tip or the slides-vs-book difference where there is one. `quiz_add.py` refuses a question whose full explanation is missing or under 80 words.

## How to write a question (match the exam)

Model them on `exams/2024-swu-exam.md` (the latest exam) and the older exams in `exams/`:

- One stem, four options a–d, exactly one correct.
- Mix the stem types the exam uses: "Select the correct statement about X", "Select the INcorrect statement about X" (capitalise IN/NOT), a short **scenario** (a company, an IoT device, a bank) asking what goal is broken / what the problem is / which principle applies, small calculations (amplification factor, group powers), and pentest code/config snippets (SQL, file permissions, sshd_config).
- Wrong options must be plausible: common misconceptions, swapped terms (ACL vs capability, BLP vs Biba, bind vs reverse shell), right idea with wrong reason.
- Options about the same length; no "all of the above"; avoid giveaway words.
- Follow the slides when the slides and the book disagree (CIA = availability, not authenticity), and check every fact against `lectures/*/INDEX.md` "Gaps and pitfalls", the slide text in `lectures/*/sources/`, and `book/`.
- `sl` = lecture + slide numbers, `bk` = textbook § (or "slides only").
- Stay inside the 2026 pensum (README.md lecture table). Do not copy exam questions word for word; rephrase or build a new scenario.
