# Lecture 1: Introduction: security model, goals and principles (25/08)

- **Files**:
  - [sources/intro26.md](sources/intro26.md): the main slide deck (`intro26.pdf`, 56 slides). It covers course practicalities, adversaries, threat landscape, security assumptions, security goals (CIA+) and design principles (Saltzer & Schroeder style).
  - [sources/intro-quiz.md](sources/intro-quiz.md): the in-class quiz (`intro_quiz.pdf`, 12 pages with 7 questions; the rest are leaderboard pages).
  - [sources/exercises-1.md](sources/exercises-1.md): command-line warm-up exercises (`exercises (1).pdf`, taken from MIT "Missing Semester"). They cover shell, touch, chmod, the shebang line, ls flags, pipes and redirection, directories, cp, vim/nano and grep/wc. These are not security theory.
  - [sources/solutions-stallings-brown.md](sources/solutions-stallings-brown.md): official solutions to Stallings & Brown Problems 1.1 and 1.5.
  - [course-README.md](course-README.md): the course page (reading list, exercises, extra reading).

## Overview of the pensum

- **What security is**: the protection of computer systems *against an adversary*. Always ask "secure against whom, protecting what?" (s.19-22).
- **Adversary types**: vandals, activists (hacktivists), criminals and states. They differ in motivation, resources and capability. Know your threat model ([§1.1](../../book/01-security-principles.md)).
- **Threat landscape**: the top initial access vector in 2025 is **exploits** (Google: 32 %; IBM: exploiting public-facing applications 40 %, valid accounts 32 %). The Danish SAMSIK 2025 assessment rates espionage VERY HIGH, crime VERY HIGH, activism HIGH, destructive attacks MEDIUM and terrorism NONE (s.28-32).
- **Security assumptions**: each technical or non-technical assumption is a potential vulnerability. Examples are Stuxnet crossing an air gap and strict password policies that users work around (s.33-38).
- **Security goals**: Confidentiality, Integrity, Availability (CIA). Know which attack violates each one: eavesdropping/MITM → C; masquerading, tampering and replay → I; DoS/DDoS → A (s.40-42).
- **Extended goals**: authentication, access control, privacy, non-repudiation, accountability and verifiability (s.44).
- **Security is hard and asymmetric**: the defender must stop every attack, while the attacker needs only one that works. There is no perfect security, so security is measured by the *resources the adversary needs* ([§1.3](../../book/01-security-principles.md)).
- **The 8 design principles from the slides** (s.47-54): economy of mechanism, open design (Kerckhoffs/Shannon), minimum exposure (attack surface), least privilege, fail-safe defaults, complete mediation, no single point of failure (defence in depth / separation of duties), psychological acceptability. Be able to *name, define and give an example* of each, and to apply them, e.g. Stallings 1.5 (fail-safe) and the multi-step authentication exercise.
- **Wrap-up rule of thumb** (s.56): assume a strong adversary (state-sponsored), make as few assumptions as possible, and aim for as many goals and principles as possible.

## Slide-by-slide map

Main deck: `intro26` ([sources/intro26.md](sources/intro26.md)).

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1-4 | Title and plan (questions to ask about any system: what is protected, from whom, which assumptions and trade-offs) | [§1.1](../../book/01-security-principles.md) (threat model) | The 7 "plan" questions on s.3 are a useful checklist for exam essay answers |
| 5-17 | Course practicalities: contents, no textbook ("mainly online"), learning activities, mandatory mid-project (individual) and final project (group), written exam, communication, 12 h/week, extra activities (ITU hacking club, DM i cybersikkerhed) | not in textbook | Slides only. s.14: "learn and use the vocabulary: adversary, party, resource, trust" |
| 18-22 | Security model: "Is this system secure?", cybersecurity = protecting computer systems **from an adversary** | [§1.1](../../book/01-security-principles.md) | |
| 23-27 | Who is the adversary? Vandals, activists, criminals, states | [§1.1](../../book/01-security-principles.md) (attackers motivated by money, politics, fun; governments) | Slides are pictures; the book lists the same motivations |
| 28-31 | Threat statistics: top initial access vectors '24/'25 (Google, IBM) and growth of vulnerabilities (IBM) | not in textbook (Google/Mandiant M-Trends, IBM X-Force reports) | Image slides. 2025: Exploit 32 % (Google), public-facing app exploit 40 % (IBM). Phishing fell from 25 % to 9 % (IBM) |
| 32 | Danish threat assessment 2025 (SAMSIK) | not in textbook (samsik.dk report) | Quiz question: lowest threat = cyber terrorism (NONE) |
| 33-38 | Security assumptions: every assumption is a potential vulnerability. Stuxnet (air gap failed). Password policy (16 chars, classes, 3-month rotation, no paste): "assumptions will be broken!" | [§1.1](../../book/01-security-principles.md) (old assumptions become invalid), [§1.2](../../book/01-security-principles.md) (human factors), [§14.1](../../book/14-passwords.md) | Stuxnet is only in extra reading (Kushner, Zetter) |
| 39-42 | Security goals: Confidentiality (eavesdropping, MITM), Integrity (masquerading, tampering, replay; Babington plot 1586), Availability (DoS/DDoS; Gatwick drone 2018) | [§5.6](../../book/05-introduction-to-cryptography.md) (C, I, authenticity); [§5.4](../../book/05-introduction-to-cryptography.md) (Eve/Mallory); [§5.9](../../book/05-introduction-to-cryptography.md) (replay); [§13.1](../../book/13-certificates.md) (MITM); [§34.1](../../book/34-denial-of-service-dos.md) (DoS) | The book defines C/I/**Authenticity** for crypto. **Availability** is only covered implicitly via DoS (ch. 34) |
| 43-44 | Which goals? Extended list: authentication, access control, privacy, non-repudiation, accountability, verifiability | partial: [§5.6](../../book/05-introduction-to-cryptography.md) (authenticity, deniability), [§12.1](../../book/12-digital-signatures.md) (signatures), [§1.8](../../book/01-security-principles.md) (access control), [§39.1](../../book/39-anonymity-and-tor.md) (anonymity/privacy) | Stallings ch. 1 (CIA triad, accountability, authenticity) |
| 45 | Security is impossibly hard: defender vs attacker asymmetry. No perfect security; measured in adversary resources | [§1.3](../../book/01-security-principles.md) (security is economics, weakest link, conservative design) | |
| 46-47 | Principles: **Economy of mechanism** ("keep it simple") | [§1.12](../../book/01-security-principles.md) (KISS, small TCB) | The book has no section with this name |
| 48 | **Open design** = Kerckhoffs' principle; the adversary knows the system (Shannon). DRM hard case (Sony rootkit 2005) | [§1.9](../../book/01-security-principles.md) (Shannon's Maxim, security through obscurity), [§5.8](../../book/05-introduction-to-cryptography.md) | |
| 49 | **Minimum exposure**: minimise the attack surface (turn off what you don't need, limit info, limit window of opportunity) | not in textbook as a principle (Stallings ch. 1 "attack surface") | Slides only |
| 50 | **Least privilege** | [§1.6](../../book/01-security-principles.md) | |
| 51 | **Fail-safe defaults**: start in and return to a secure state; allowlist vs denylist; firewall port allowlist | [§1.10](../../book/01-security-principles.md), [§35.2](../../book/35-firewalls.md) (default-deny/whitelist) | Stallings Problem 1.5 |
| 52 | **Complete mediation**: every access monitored. Maginot line; raw disk access bypasses OS access control (use crypto) | [§1.8](../../book/01-security-principles.md) (reference monitor), [§1.13](../../book/01-security-principles.md) (TOCTTOU = failure of mediation) | |
| 53 | **No single point of failure**: redundant mechanisms = defence in depth; separation of duties | [§1.5](../../book/01-security-principles.md), [§1.7](../../book/01-security-principles.md) | |
| 54 | **Psychological acceptability**: usable security, otherwise users circumvent it | [§1.2](../../book/01-security-principles.md) (human factors) | |
| 55-56 | Which goals? Wrap-up: adversary = state-sponsored; assumptions as few as possible; goals and principles as many as possible | [§1.1](../../book/01-security-principles.md), [§1.3](../../book/01-security-principles.md) | |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Security model / "secure against whom?" | intro26 s.18-22 | [§1.1](../../book/01-security-principles.md) | |
| Threat model | s.3, 18-27 | [§1.1](../../book/01-security-principles.md) | |
| Adversary types (vandals, activists, criminals, states) | s.23-27 | [§1.1](../../book/01-security-principles.md) | quiz p.4 |
| Initial access vectors (exploit, phishing, valid credentials) | s.28-30 | not in textbook (Google/IBM reports); phishing: [ch. 23 "23.3 Phishing"](../../book/23-ui-attacks-clickjacking.md), [§14.1](../../book/14-passwords.md) | quiz p.3 |
| Danish threat assessment (SAMSIK 2025) | s.32 | not in textbook | quiz p.4 |
| Security assumptions as vulnerabilities | s.33-38 | [§1.1](../../book/01-security-principles.md) (assumptions in old code) | quiz p.10 |
| Stuxnet | s.35-36 | not in textbook (extra reading: Kushner, Zetter) | course-README |
| Password policy / human factors | s.37-38 | [§1.2](../../book/01-security-principles.md), [§14.1](../../book/14-passwords.md) | quiz p.11 |
| Confidentiality | s.40 | [§5.6](../../book/05-introduction-to-cryptography.md) | Stallings 1.1 solution |
| Eavesdropping (passive attacker, Eve) | s.40 | [§5.4](../../book/05-introduction-to-cryptography.md), [§14.2](../../book/14-passwords.md) | |
| Man-in-the-middle | s.40 | [§13.1](../../book/13-certificates.md) | |
| Integrity | s.41 | [§5.6](../../book/05-introduction-to-cryptography.md), [§8.1](../../book/08-message-authentication-codes-macs.md) | Stallings 1.1 solution |
| Masquerading / tampering / replay | s.41 | [§5.4](../../book/05-introduction-to-cryptography.md) (Mallory), [§5.9](../../book/05-introduction-to-cryptography.md) (replay), [§31.2](../../book/31-tls.md) | |
| Availability, DoS/DDoS | s.42 | [§34.1](../../book/34-denial-of-service-dos.md), [§34.4](../../book/34-denial-of-service-dos.md) | quiz p.8 |
| Authenticity / authentication | s.44 | [§5.6](../../book/05-introduction-to-cryptography.md), [§14.10](../../book/14-passwords.md) | README multi-step auth exercise |
| Access control | s.44, 52 | [§1.8](../../book/01-security-principles.md) | Stallings 1.5 |
| Non-repudiation | s.44 | [§12.1](../../book/12-digital-signatures.md) (signatures); contrast deniability [§5.6](../../book/05-introduction-to-cryptography.md) | |
| Privacy / anonymity | s.44 | [§39.1](../../book/39-anonymity-and-tor.md) | |
| Accountability, verifiability | s.44 | not in textbook (Stallings ch. 1) | |
| No perfect security / security is economics | s.45 | [§1.3](../../book/01-security-principles.md) | |
| Economy of mechanism (KISS) | s.47 | [§1.12](../../book/01-security-principles.md) (KISS, small TCB) | |
| Open design / Kerckhoffs' principle | s.48 | [§1.9](../../book/01-security-principles.md), [§5.8](../../book/05-introduction-to-cryptography.md) | |
| Shannon's maxim / security through obscurity | s.48 | [§1.9](../../book/01-security-principles.md) | |
| Minimum exposure / attack surface | s.49 | not in textbook (Stallings ch. 1, Review Q 1.6) | |
| Least privilege | s.50 | [§1.6](../../book/01-security-principles.md) | |
| Fail-safe defaults; allowlist vs denylist | s.51 | [§1.10](../../book/01-security-principles.md), [§35.2](../../book/35-firewalls.md) | quiz p.6; Stallings 1.5 solution |
| Complete mediation / reference monitor | s.52 | [§1.8](../../book/01-security-principles.md) | |
| TOCTTOU | (s.52, implicit) | [§1.13](../../book/01-security-principles.md) | |
| Defence in depth / no single point of failure | s.53 | [§1.5](../../book/01-security-principles.md) | README multi-step auth exercise |
| Separation of duties | s.53 | [§1.7](../../book/01-security-principles.md) ("separation of responsibility") | |
| Psychological acceptability / usability | s.54 | [§1.2](../../book/01-security-principles.md) | |
| Trusted Computing Base | - | [§1.12](../../book/01-security-principles.md) | |
| Detect if you can't prevent | - | [§1.4](../../book/01-security-principles.md) | |
| Design security in from the start | - | [§1.11](../../book/01-security-principles.md) | |
| Shell basics (chmod, shebang, pipes) | s.7 ("DIY security on the command line") | not in textbook | [exercises-1.md](sources/exercises-1.md) |

## Assigned reading and exercises

**Required reading**: "Chapter 1". In the textbook this is [Chapter 1: Security Principles](../../book/01-security-principles.md) (§1.1-1.13). The README's exercise numbering refers to Stallings & Brown, so the Stallings ch. 1 overview (CIA triad, threats, design principles, attack surface) is relevant too. Only its end-of-chapter exercises are in the repo: [stallings/exercises.md](../../stallings/exercises.md). Also useful: [§5.6](../../book/05-introduction-to-cryptography.md) (C/I/authenticity) and [§5.8](../../book/05-introduction-to-cryptography.md) (Kerckhoffs).

"NB! Not everything is covered in all detail in the lectures."

**Extra reading** (external, links in [course-README.md](course-README.md)):
- Saltzer & Schroeder, "The Protection of Information in Computer Systems" (1973). This is the origin of the design principles on s.47-54.
- Ken Thompson, "Reflections on Trusting Trust" (1984). Trust in compilers and assumptions; relates to the TCB ([§1.12](../../book/01-security-principles.md)).
- Kushner, "The Real Story of Stuxnet" (IEEE Spectrum 2013), and Zetter, "Countdown to Zero Day" (Wired 2014). Both relate to s.35-36.

**Exercises**:
- **Stallings Problem 1.1** ([stallings/exercises.md](../../stallings/exercises.md)): "Consider a student information system (SIS) in which students provide a university student number (USN) and a card for account access. Give examples of confidentiality, integrity, and availability requirements…" Solution in [sources/solutions-stallings-brown.md](sources/solutions-stallings-brown.md), Page 1: the pass key must stay confidential (in storage and in transit), student records need integrity, and availability of the host system matters for reputation, less so for individual SIS machines.
- **Stallings Problem 1.5** ([stallings/exercises.md](../../stallings/exercises.md)): "`if (dwRet == ERROR_ACCESS_DENIED) {deny} else {allow}` — a. Explain the security flaw. b. Rewrite the code. Hint: fail-safe defaults." Solution (Pages 1-2): if `IsAccessAllowed` fails with another error (e.g. ERROR_NOT_ENOUGH_MEMORY), access is *granted*. The fix is to allow only on `dwRet == NO_ERROR` and deny otherwise. → [§1.10](../../book/01-security-principles.md).
- **Multi-step authentication policy** (README): users choose any 2 of password, fingerprint, student card, SMS, phone call, email, iris. Should the policy be adopted? No official solution is in the folder. **(Our answer)** A good answer uses the principles:
  - Many methods belong to the same factor category. SMS, phone call and email are all "something you have/access" via the phone, and fingerprint and iris are both "something you are". So "two methods" ≠ two independent factors, and defence in depth / no single point of failure (s.53) is not guaranteed. A stolen phone may unlock both SMS and email.
  - The weakest combination determines security (weakest link, [§1.3](../../book/01-security-principles.md)), and SMS and email are phishable and interceptable.
  - Supporting 7 methods enlarges the attack surface (minimum exposure, s.49) and the complexity (economy of mechanism, s.47).
  - Biometrics cannot be revoked.
  - In favour: it is better than password-only, and user choice helps psychological acceptability (s.54).
  - Recommendation: adopt 2FA, but require two *different factor categories* and restrict or exclude weak channels (SMS, email). See [§14.3](../../book/14-passwords.md) and [§14.10](../../book/14-passwords.md).
- **Command-line exercises** ([sources/exercises-1.md](sources/exercises-1.md)): MIT Missing Semester shell basics (mkdir, touch, shebang `#!/bin/sh`, `chmod +x`, `ls -lath --color`, pipes and `>`, `cp`, nano/vim, `grep e /usr/share/dict/words | wc -l`). There are no solutions in the folder.

Other Stallings ch. 1 problems for extra practice (same file): 1.2 (CIA for a network routing system), 1.3 (desktop publishing: C vs I vs A), 1.4 (low/moderate/high impact levels), 1.6 (attack tree for a physical safe). Review questions 1.1-1.6 (CIA triad, data vs system integrity, threat consequences, design principles, security policy, network vs software attack surface).

## Quiz

From [sources/intro-quiz.md](sources/intro-quiz.md). The answers are not marked in the PDF; all answers below are worked out.

| # | Question | Answer | Ref |
|---|---|---|---|
| p.1 | About the first lecture (how clear was it?) | Feedback poll, no correct answer | - |
| p.2 | What's the best way to prepare for the exam? | **By doing the exercises** (our answer) | intro26 s.9-10, s.14 ("Prepare by doing exercises from LearnIT") |
| p.3 | What was the top initial access vector in 2025? (Hardware / Phishing / Exploit / Valid credentials) | **Exploit** (our answer) | s.29 (Google '25: Exploit 32 %); s.30 (IBM '25: exploit public-facing application 40 %) |
| p.4 | What's the lowest threat against Denmark in 2024? (activism / terrorism / espionage / crime) | **Cyber terrorism** (our answer). It is rated NONE | s.32 (the SAMSIK assessment is labelled 2025) |
| p.6 | Allowlisting follows which security principle? | **Fail-safe defaults** (our answer) | s.51; [§1.10](../../book/01-security-principles.md); [§35.2](../../book/35-firewalls.md) default-deny |
| p.8 | What does the "A" in "CIA" stand for? | **Availability** (our answer) | s.42; [§34.1](../../book/34-denial-of-service-dos.md) |
| p.10 | What's the sole assumption one should rely on in security? (Maths / honesty of people / hardware / software) | **Maths** (our answer). Every other assumption is a potential vulnerability; crypto rests on mathematical hardness | s.33, 56; [§5.8](../../book/05-introduction-to-cryptography.md) |
| p.11 | What's the desktop password on the post-it seen during the lecture? | Cannot be determined from the slide text. It refers to an image or live demo. The joke is that the "strong" password policy (s.37-38) leads users to write passwords on post-its | s.37-38; [§1.2](../../book/01-security-principles.md) |

## Gaps and pitfalls

- **Principle names differ.** The slides use Saltzer & Schroeder / Stallings names, while the Berkeley book uses its own:
  - "Open design" = book "Shannon's Maxim" (§1.9) + "Kerckhoff's principle" (§5.8).
  - "No single point of failure" = book "Defense in depth" (§1.5).
  - "Separation of duties" = book "Separation of responsibility" (§1.7).
  - "Psychological acceptability" = book "Consider human factors" (§1.2).
  - "Economy of mechanism" = book "KISS" inside the TCB section (§1.12).
- **Principles only in the slides:** "Minimum exposure / attack surface" (s.49) has no book section.
- **Principles only in the book:** "Know your threat model", "Security is economics", "Detect if you can't prevent", "Design security in from the start", TCB and TOCTTOU (§1.1, 1.3, 1.4, 1.11-1.13). These are not on the slides but are still in the reading.
- **CIA vs CIA (book).** In the book's crypto chapter, the "A" in the three properties is **Authenticity** (§5.6), not Availability. For the course quiz and exam the CIA triad means **Availability**. The book never defines availability as a goal; it appears only in the DoS chapter (§34).
- **Extended goals** (accountability, verifiability, non-repudiation, privacy) appear on s.44 only as a word cloud. Stallings ch. 1 is the place for definitions. Non-repudiation ties to digital signatures ([§12.1](../../book/12-digital-signatures.md)); note the book's opposite property, *deniability* (§5.6).
- **Allowlist vs denylist.** The book's firewall chapter uses the older terms "whitelist/blacklist" and "default-deny/default-allow" (§35.2). Allowlist = default-deny = fail-safe.
- **Trap (Stallings 1.5):** checking for the *denied* case and allowing everything else is fail-open. Always check for explicit success.
- **Trap: complete mediation vs fail-safe.** Allowlisting is about the *default* (fail-safe defaults), not about checking every access (complete mediation). Bypassing OS checks via the raw disk (s.52) is a mediation failure.
- **Trap: defence in depth with correlated layers.** Two layers that fail together (e.g. SMS + email on the same phone) do not give defence in depth. This is relevant for the multi-step authentication exercise.
- **Statistics and threat assessments** (s.28-32) are slides only and date-specific. The quiz asks about "2024" while the slide shows the 2025 SAMSIK report and both '24 and '25 access-vector charts. In IBM '25 the top vector is exploiting public-facing applications; *valid accounts* is second (32 %). Don't confuse them.
- **Stuxnet and the Babington plot** (s.35-36, 41) are illustrative examples for "assumptions fail" and "integrity attack", respectively. The Phelippes forgery is an integrity attack (message tampering), *not* only a confidentiality breach.
