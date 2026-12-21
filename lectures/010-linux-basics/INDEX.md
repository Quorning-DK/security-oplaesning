# Lecture 0 (folder 010): Linux Basics (date not given)

A self-study / practical session, **not** a lecture with slides. It prepares you for the hands-on parts of the course (network labs, crypto tooling, pentesting) by making you comfortable in a Linux/bash shell. The folder contains only the course README and one exercise sheet.

- **Files**:
  - [sources/exercises-1.md](sources/exercises-1.md) — exercise sheet `exercises (1).pdf` (4 pages): shell basics, permissions/`chmod`, shebang, `ls` flags, pipes/redirection, directory trees, `cp`, `vim`/`nano`, `grep | wc` data wrangling. No solutions are provided.
  - [course-README.md](course-README.md) — course page: links to MIT "Missing Semester" tutorials and a YouTube video.

## Overview of the pensum
- Navigate the filesystem: `pwd`, `cd`, `ls`, `mkdir` (`-p` for nested trees), absolute vs. relative paths, `/tmp`, `~`.
- Create/copy/edit files: `touch`, `cp` (several files in one command, e.g. `cp file*.txt dest/`), `nano`/`vim` (`:q!` quits vim without saving).
- Use `man <cmd>` to look up programs and flags.
- Read Unix **permission bits** in `ls -l` output (`-rwxr-xr--`: type, owner/group/other × r/w/x) and change them with `chmod` (e.g. `chmod +x semester`, octal `755`/`644`).
- Why `./semester` fails without the x bit but `sh semester` works (the interpreter only needs **read** permission on the file).
- The **shebang** line `#!/bin/sh` tells the kernel which interpreter runs an executable script.
- Bash quoting: `!` is special even in double quotes; single quotes are literal (`echo '#!/bin/sh' > file`).
- Pipes `|` and redirection `>` / `>>`; e.g. `ls -l semester | cut -d' ' -f6-8 > ~/last-modified.txt` (or `stat -c %y`).
- `ls -laht --color` (all, long, human-readable, sorted by time, colour).
- Basic data wrangling: `grep -c e /usr/share/dict/words` or `grep e … | wc -l`.
- Security relevance (exam-level): permissions are the OS's **access control** mechanism; running as `root` violates **least privilege** — this connects to the Access Control lecture (080) and Stallings ch. 4.

## Slide-by-slide map
No slides in this session. Map of the exercise sheet instead:

| Pages | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1 (ex. 1.1–1.6) | Shell basics: `mkdir`, `touch`, `man`, writing a script, executing it, `sh` interpreter | not in textbook — MIT Missing Semester "The Shell" | Permission-bit question (1.5) is the security hook |
| 2 (ex. 1.7–1.8) | `chmod`, shebang | not in textbook — Missing Semester; Wikipedia "Shebang (Unix)"; Unix permissions: Stallings ch. 4 (§4.4, exercises 4.5–4.7) | |
| 2 (ex. 2.1–2.2) | `ls` flags, pipes and redirection | not in textbook — Missing Semester "Shell Tools and Scripting" | |
| 2–4 (ex. 3.1–3.4) | Directory trees, `cp`, text editors, `grep`/`wc` | not in textbook — slides only/Missing Semester | Prompt `root@kali` hints at Kali Linux used later in pentesting |

## Concept → where to read
| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Shell / terminal, `pwd`, `cd`, paths | - | not in textbook | exercises-1 p.1, 3; Missing Semester "shell" |
| `man` pages | - | not in textbook | exercises-1 ex. 1.2, 1.7 |
| `touch`, `mkdir -p`, `cp` | - | not in textbook | exercises-1 ex. 1.3, 3.1, 3.2 |
| Bash quoting (single vs double quotes, `!`) | - | not in textbook | exercises-1 ex. 1.4 |
| Permission bits r/w/x, owner/group/other | - | not in textbook (Stallings ch. 4 §4.4, see [exercises 4.5–4.7](../../stallings/exercises.md)) | exercises-1 ex. 1.5, 2.1 sample output |
| `chmod` (symbolic & octal) | - | not in textbook | exercises-1 ex. 1.7–1.8 |
| Shebang `#!` | - | not in textbook | exercises-1 ex. 1.8 |
| Interpreter vs. executing a file | - | not in textbook | exercises-1 ex. 1.6 |
| Pipes `|` and redirection `>` | - | not in textbook | exercises-1 ex. 2.2 |
| `ls -a -l -h -t --color` | - | not in textbook | exercises-1 ex. 2.1 |
| `grep`, `wc`, `cat` | - | not in textbook | exercises-1 ex. 3.4 |
| `vim` / `nano` | - | not in textbook | exercises-1 ex. 3.3 |
| root user / superuser | - | [§1.6 Least privilege](../../book/01-security-principles.md); [§3.1](../../book/03-memory-safety-vulnerabilities.md) (web server running as root → attacker gets root) | exercises-1 p.3 (`root@kali` prompt) |
| Privileged ports (<1024 only root can bind) | - | [§30.2](../../book/30-tcp-and-udp-transport-layer.md) | - |
| Command-line tools used later (`dig`) | - | [§32.4](../../book/32-dns.md), [§33.6](../../book/33-dnssec.md) | - |
| WSL2 / VM for Windows users | - | not in textbook | course-README |

## Assigned reading and exercises
- **Required reading**: none from the textbook. Tutorials (MIT Missing Semester 2020):
  - [The Shell](https://missing.csail.mit.edu/2020/course-shell/) — skip exercise 10.
  - [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/) — skip exercise 2 onwards.
  - [Command-line Environment](https://missing.csail.mit.edu/2020/command-line/) — skip "Terminal Multiplexers", "Aliases" and the exercises.
- **Video**: https://www.youtube.com/watch?v=_fntjriRe48
- **Exercises**: [sources/exercises-1.md](sources/exercises-1.md) (sections 1 Shell, 2 Shell tools, 3 Extra). No Stallings problems are assigned. **No solutions** are in `sources/`. Short reference answers (our answers):
  - 1.1/1.3: `mkdir /tmp/missing; touch /tmp/missing/semester`
  - 1.4: `echo '#!/bin/sh' > semester; echo xeyes >> semester`
  - 1.5: fails with "Permission denied" — file is `-rw-r--r--` (no x bit).
  - 1.6: `sh semester` works because `sh` is the program being executed; it only needs to *read* the file.
  - 1.8: `chmod +x semester` (or `chmod 755`); the kernel reads the `#!/bin/sh` shebang to pick the interpreter.
  - 2.1: `ls -laht --color=auto`
  - 2.2: e.g. `stat -c %y semester > ~/last-modified.txt` or `ls -l semester | cut -d' ' -f6-8 > ~/last-modified.txt`
  - 3.1: `mkdir -p answers/number1 answers/number2/number2.{1,2} answers/number3/number3.1/number3.1.{1,2} answers/number3/number3.{2,3}`
  - 3.2: `cp file*.txt answers/number3/number3.1/number3.1.1/`
  - 3.3: `nano answers/number3/number3.1/number3.1.1/file1.txt` (note: sheet says "answers folder" but file1.txt was copied into number3.1.1)
  - 3.4: `grep -c e /usr/share/dict/words` (or `grep e /usr/share/dict/words | wc -l`)
- **Related (optional) Stallings problems** for Unix permissions, from the Access Control chapter ([stallings/exercises.md](../../stallings/exercises.md), ch. 4):
  - 4.5 — "consider a file with protection mode 644 (octal) contained in a directory with protection mode 730. How might the file be compromised?"
  - 4.6 — advantages/disadvantages of default permissions (owner full; group/other none, r-x, etc.).
  - 4.7 — web server needing search (x) access to users' home dirs for `public_html`.

## Quiz
No quiz in this folder.

## Gaps and pitfalls
- **Entire session is outside the CS161 textbook**: the book never teaches shell usage, Unix file permissions, `chmod` or shebangs. Use Missing Semester and Stallings ch. 4 (Unix file access control) instead.
- Permission strings: first char is file type (`-` file, `d` dir); then 3 triplets owner/group/other. Octal: r=4, w=2, x=1 (e.g. 644 = `rw-r--r--`, 755 = `rwxr-xr-x`).
- On **directories** x means "search/traverse" and w means create/delete entries — so a writable directory lets someone delete/replace a file they cannot write (Stallings 4.5 trap).
- `sh script` vs `./script`: the x bit is not a security boundary against someone who can read the file.
- The prompts show `root@kali` — working as root is convenient in labs but contradicts least privilege ([§1.6](../../book/01-security-principles.md)).
- Exercise PDF extraction has spaced-out characters in the sample outputs (`a n sw e rs`); the real names are `answers`, `number3.1.1`, `file1.txt`.
