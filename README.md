# Introduction to Security 2026 (ITU) — study index

A searchable, Markdown copy of the whole course (slides, textbook, exercises, past exams), with every lecture mapped to the textbook sections that explain it. Built so Claude can answer questions fast, but it works for reading too.

**Sharing with classmates? Start with [SETUP.md](SETUP.md)**: offline quiz, how to read the repo, and how to get your own Claude quiz with daily questions.

## Where things are

| Path | What |
|---|---|
| [SESSION_CONTEXT.md](SESSION_CONTEXT.md) | Briefing for new Claude sessions: what the repo is, how it was built, next steps |
| `tools/` | Scripts and the subagent prompt used to build the index |
| [GLOSSARY.md](GLOSSARY.md) | ~550 terms A–Z: definition, slide, textbook §, lecture |
| [book/INDEX.md](book/INDEX.md) | Berkeley CS161 textbook, one file per chapter (0–39) with section list and PDF pages |
| [book/COVERAGE.md](book/COVERAGE.md) | Reverse map: textbook chapter → lectures that use it |
| `lectures/NNN-*/INDEX.md` | Per lecture: pensum overview, slide-by-slide → book map, concept table, reading/exercises, quiz answers, gaps & pitfalls |
| `lectures/NNN-*/terms.tsv` | The lecture's glossary (source for GLOSSARY.md) |
| `lectures/NNN-*/sources/*.md` | Raw text of every PDF in that lecture folder, per slide/page |
| `lectures/NNN-*/course-README.md` | The original course page for the lecture |
| [stallings/exercises.md](stallings/exercises.md) | Stallings & Brown exercises (ch. 1, 2, 4, 23) |
| [quiz/](quiz/DAILY.md) | Daily exam-style multiple-choice quiz: questions, the quiz page, how new ones are added each morning |
| `exams/` | Past exams 2015–2019 (with solutions where available) + 2024 SWU exam, raw text. Not analysed yet. |

## Lectures and pensum

| # | Date | Topic | Index | Required reading |
|---|---|---|---|---|
| 0 | – | Linux basics | [010](lectures/010-linux-basics/INDEX.md) | MIT Missing Semester (shell) |
| 1 | 25/08 | Introduction | [020](lectures/020-introduction/INDEX.md) | Book ch. 1 |
| 2 | 01/09 | Network security | [030](lectures/030-network-security/INDEX.md) | Book ch. 25, 26, 27, 30, 32.1–32.4, 34, 35; Riser spoofing paper |
| 3 | 08/09 | Symmetric cryptography | [040](lectures/040-symmetric-cryptography/INDEX.md) | Book ch. 5, 6.2–6.4, 6.6 (ECB/CBC/CTR), 6.8, 6.9, 7, 8.1–8.3, 8.5, 8.6; Stallings AES |
| 4 | 15/09 | Asymmetric cryptography | [050](lectures/050-asymmetric-cryptography/INDEX.md) | Book 10.1–10.3, 10.6, 11.1, 11.4, 12.1; ElGamal (B02); group theory |
| 5 | 22/09 | Secure channels | [060](lectures/060-secure-channels/INDEX.md) | Book ch. 13 (not 13.8), ch. 31; "PKI is not dead" |
| 6 | 29/09 | Hand-in workshop | – | (no folder in sec26-main) |
| 7 | 06/10 | Authentication & access control | [080](lectures/080-authentication-and-access-control/INDEX.md) | Stallings §3.1, §4.1–4.6 (book ch. 14 for passwords) |
| 8 | 20/10 | Frameworks for cybersecurity | [090](lectures/090-frameworks-for-cybersecurity/INDEX.md) | Diamond Model §3–8, MITRE ATT&CK, NIST forensics review §4, book ch. 36 |
| 9 | 27/10 | Penetration testing I | [100](lectures/100-pentesting-i/INDEX.md) | Book ch. 17–22; OWASP Top 10 |
| 10 | 03/11 | Pentest project workshop | [110](lectures/110-pentest-project-workshop/INDEX.md) | – |
| 11 | 10/11 | Penetration testing II | [120](lectures/120-pentesting-ii/INDEX.md) | – (extra: nmap OS detection, ZMap) |
| 12 | 17/11 | Invited lecture 1 | – | (no folder in sec26-main) |
| 13 | 24/11 | Mini-project presentations | [130](lectures/130-mini-project-presentations/INDEX.md) | – |
| 14 | 01/12 | Invited lecture 2: forensics & IR | [140](lectures/140-conclusion/INDEX.md) | – |

[000-about](lectures/000-about/INDEX.md) holds the textbook and the Stallings exercises.

**Textbook parts not on the pensum** (no lecture or reading uses them): ch. 2–4 memory safety (only touched in pentesting), 15–16 case studies/Bitcoin, 23–24 UI attacks/CAPTCHAs, 28 WPA2, 33 DNSSEC (only mentioned), 37, 39 Tor.

**Big topics that are slides-only** (not in the Berkeley book): group theory and DDH (L4), AES internals (L3), OCSP/X.509/TLS sub-protocols (L5), access-control models DAC/MAC/RBAC/ABAC, Bell-LaPadula, Biba (L7, Stallings ch. 4), Diamond Model / ATT&CK / kill chain / forensics (L8, L14), pentest methodology, hardening, Metasploit, privilege escalation (L9–L11). See each lecture's "Gaps and pitfalls".
