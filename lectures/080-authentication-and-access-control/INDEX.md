# Lecture 7: Authentication and Access Control (06/10)

Course folder `080-authentication-and-access-control` (lecturer: Rosario Giustolisi). The course page calls it "Lecture 7".

- **Files**:
  - [sources/aac24.md](sources/aac24.md): **main slide deck** (45 slides, "Authentication, and Access Control"). Slides 4, 7–14, 16–17, 19–20, 26 and 44 are mostly pictures, so little text was extracted. Notes below on slides 4, 16, 17, 19 and 44 come from looking at the rendered slides.
  - [sources/aut.md](sources/aut.md): **required reading**, Stallings & Brown ch. 3 intro + §3.1 "Digital User Authentication Principles" (book pp. 86–91, 6 pages).
  - [sources/ac.md](sources/ac.md): **required reading**, Stallings & Brown ch. 4 "Access Control", §§4.1–4.6 (book pp. 126–153, 28 pages).
  - [sources/stallings-solutions-authentication-and-control-access.md](sources/stallings-solutions-authentication-and-control-access.md): **solutions** to Stallings problems 4.5 and 4.8 (dated 2025-10-07).
  - [course-README.md](course-README.md): the course page (reading, exercises, policy-conflict exercise).

Page refs such as "ac p.15" mean the `## Page 15` header in `sources/ac.md`.

## Overview of the pensum

- **Authentication vs access control vs auditing** (Stallings Fig. 4.1, slides 4/26). Authentication checks *who* you are. Access control (authorisation) decides *what* you may do, using an authorization database. Auditing records both.
- **Authentication = verifying a claim of identity.** Know the factors: knowledge (something you know), possession (something you have) and inherence (something you are). Stallings has *four* means, because it splits biometrics into static ("is") and dynamic ("does").
- **Attacks on passwords**: guessing, snooping (shoulder-surfing), spoofing (phishing / fake login), sniffing (eavesdropping) and server breach. Match each one to its defence: long passwords, HTTPS, login rate limits, password hashing (salted, slow), MFA and password wallets (managers).
- **MFA**: you need factors from *different* categories. Password + security question = 1 factor (both knowledge). Security key + PIN = 2 factors (possession + knowledge).
- **Modern / web authentication**: passkeys (FIDO2/WebAuthn) use challenge–response with a private key on the authenticator, unlocked by a local PIN or biometric. Registration binds the public key to the account. After login, cookie/session-based authentication takes over.
- **Biometrics (fingerprint)**: the loop/arch/whorl patterns (60/5/35 %) and minutiae (ridge ending, bifurcation).
- **NIST SP 800-63 model and assurance levels** (reading only): RA, CSP, subscriber/claimant, verifier, relying party; assurance levels 1–4; potential impact low/moderate/high.
- **Security policies**: rules of the form *subject – modality (can/cannot/must) – operation – resource*. Be able to **find inconsistencies** (can(x) ∧ cannot(x)). This shows up both in the slides and in the 12-rule exercise.
- **The four access control models and who controls them**: DAC (data owner), MAC (OS / system), RBAC (administrator), ABAC (administrator + environment).
- **DAC in Unix**: owner/group/other rwx bits, chmod/chown, SetUID/SetGID and why they are dangerous (`find / -perm /6000`), the sticky bit and the superuser.
- **Implementation structures**: the access control matrix (subjects × objects), ACL = a column (per object), capability list = a row (per subject). Know the pros and cons of each, and the authorization table.
- **MAC**: Bell-LaPadula (confidentiality: *no read up, no write down*) vs Biba (integrity: *no read down, no write up*, i.e. "read up, write down"). Examples are SELinux and AppArmor. Android combines DAC and SELinux MAC.
- **RBAC**: users → roles → permissions. Stallings' RBAC0–RBAC3 family covers hierarchies, constraints (mutually exclusive roles, cardinality, prerequisite) and sessions.
- **ABAC**: attributes of subject, object and environment. It is dynamic and fine-grained. Be able to write a rule like `can_access(a, g, e) ← Age(a) > 35 ∧ Grants(g) ∈ {RG}` (Stallings 4.8).

## Slide-by-slide map

Main deck: `sources/aac24.md` (45 slides).

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1–3 | Title; "Wiseflaw" (exam/assignment platform info) | – | Administrative. |
| 4–5 | Authentication vs access control (Stallings Fig. 4.1: user → authentication function → access control function → resources; authorization DB; auditing) | [§1.8 complete mediation](../../book/01-security-principles.md), [§35.5 reference monitor](../../book/35-firewalls.md) (partly) | Not in textbook as such: Stallings §4.1, ac p.3 (Fig. 4.1). |
| 6 | Authentication definition, examples (TLS certificates, e-passport, CAPTCHA), the three factors | [§14.10](../../book/14-passwords.md) (lists 2FA, OTP as alternatives), [§13.3](../../book/13-certificates.md) (server auth), [§24.1](../../book/24-captchas.md) (being human) | Factors: Stallings §3.1 "Means of Authentication", aut p.3–4. |
| 7–13 | Knowledge-based authentication: attacks (guessing, snooping, spoofing, sniffing, server breach, combinations) | [§14.1](../../book/14-passwords.md) (risk list), [§14.4](../../book/14-passwords.md) (online guessing) | Slide names differ from the book: sniffing = "eavesdropping", spoofing ≈ "social engineering and phishing", server breach = "server compromise". Snooping (shoulder-surfing) is not named in the book; it is closest to client-side malware/keyloggers in §14.3. |
| 14 | Defences: long passwords, HTTPS, rate limits, hashing, MFA, password wallets | [§14.2](../../book/14-passwords.md) HTTPS, [§14.5](../../book/14-passwords.md) rate limiting/CAPTCHA, [§14.6–14.8](../../book/14-passwords.md) hashing+salt, [§14.3](../../book/14-passwords.md) 2FA | Password managers ("wallets") are not in the textbook. |
| 15 | Schneier's method for choosing a good password (sentence → initials → personal tricks → master password) | – | Slides only. Compare the book's advice against stringent requirements and in favour of nudges (§14.5). |
| 16 | IBM X-Force: top initial access vectors '25 vs '24 (exploit public-facing app 40 %, valid accounts 32 %, phishing 9 % (was 25 %)) | – | Slides only (picture). Message: stolen valid credentials are a top attack vector. |
| 17–18 | Passkeys (WebAuthn/FIDO2): PIN unlocks the authenticator (local *verification*), which signs the server's challenge (*authentication* over HTTPS); registration binds credential ID + public key to the account | [§12.1](../../book/12-digital-signatures.md) (signatures), [§14.2](../../book/14-passwords.md) (challenge–response idea), [§14.10](../../book/14-passwords.md) (public-key auth as an alternative) | Passkeys/WebAuthn: not in textbook. Source: slides only. |
| 19 | Cookie-based authentication: login → Set-Cookie session-id → cookie on every request; the server either stores the session (stateful) or encrypts the session-id (stateless) | [§20.4 Session Management](../../book/20-cookies-and-session-management.md), [§20.1](../../book/20-cookies-and-session-management.md) | Picture slide. |
| 20–23 | Inherence: fingerprint ridges, loop/arch/whorl, minutiae (ridge ending, bifurcation) | – | Biometrics: not in textbook. Stallings §3.1 (aut p.4) mentions static and dynamic biometrics and FP/FN problems. The fingerprint details are slides only. |
| 24 | MFA quiz: password + security question? security key + PIN? | [§14.3](../../book/14-passwords.md), [§14.10](../../book/14-passwords.md) | Stallings Fig. 3.2 + NIST SP 800-171 table 3.1 (aut p.2, p.4). |
| 25–27 | Access control: definition (regulating use of resources according to a security policy), examples, mechanisms (authentication, policies/models, implementations) | [§35.2 security policy as access control](../../book/35-firewalls.md), [§1.8](../../book/01-security-principles.md) | Stallings §4.1 (ac p.2–4). |
| 28–30 | Security policies (subject/modality/operation/resource); inconsistency = contradiction can(x) ∧ cannot(x); "find more" | – | Slides only. See the worked answer under Gaps. |
| 31 | Model table: DAC (data owner), MAC (OS), RBAC (admin), ABAC (admin + environment) | – | Stallings §4.1 "Access Control Policies" (ac p.4). |
| 32–34 | DAC in Unix: chmod, chown, SetUID/SetGID, `find / -perm /6000` | [§1.6 least privilege](../../book/01-security-principles.md) (Unix "pretty lousy"), [§1.13 TOCTTOU](../../book/01-security-principles.md) | Stallings §4.3–4.4 (ac p.6, p.13–16; SetUID/sticky/superuser p.15). |
| 35–38 | Access control matrix, ACL (column), capability list (row), pros/cons | [§35.2](../../book/35-firewalls.md) (subject × object policy only) | Stallings §4.3 Fig. 4.2, Table 4.2 (ac p.6–9). |
| 39–41 | MAC: default deny, grouping; Bell-LaPadula (no read up / no write down) and Biba (read up / write down) | [§1.10 fail-safe defaults](../../book/01-security-principles.md) | BLP/Biba: not in textbook. Stallings only defines MAC (ac p.4) and defers to ch. 27, which is not assigned. The slides are the source. |
| 42 | DAC + MAC combined: Android permissions (DAC) + SELinux (MAC) | – | Slides only. Stallings notes the policies are "not mutually exclusive" (ac p.4). |
| 43–44 | RBAC: roles (user/admin/guest), modifiable, enterprise use; matrices Users×Roles and Roles×Objects → permissions | [§1.6](../../book/01-security-principles.md), [§1.7 separation of responsibility](../../book/01-security-principles.md) (related principles) | Stallings §4.5 (ac p.16–22; Fig. 4.7 is slide 44). |
| 45 | ABAC: subject/object/environment attributes; example "ITdepartmentUser can change any password if in Danmark AND password expired"; dynamic, fine-grained | – | Stallings §4.6 (ac p.22–28). |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Authentication vs authorisation vs auditing | 4, 26 | – | ac p.3 (Fig. 4.1) |
| Identification vs authentication | 6 | – | aut p.1 |
| Authentication factors (know/have/are) | 6 | [§14.10](../../book/14-passwords.md) (partly) | aut p.3–4 (four means) |
| Password risks (guessing, phishing, eavesdropping, malware, server compromise) | 7–13 | [§14.1](../../book/14-passwords.md) | – |
| Online guessing, targeted vs untargeted | 8 | [§14.4](../../book/14-passwords.md), [§14.5](../../book/14-passwords.md) | – |
| HTTPS against sniffing | 11, 14 | [§14.2](../../book/14-passwords.md), [§31.1](../../book/31-tls.md) | – |
| Rate limiting / CAPTCHA | 14 | [§14.5](../../book/14-passwords.md), [§24.1](../../book/24-captchas.md) | – |
| Password hashing, salt, slow hash | 12, 14 | [§14.6–14.8](../../book/14-passwords.md), [§14.11](../../book/14-passwords.md) | – |
| Choosing a good password (Schneier) | 15 | – (book on requirements/nudges: [§14.5](../../book/14-passwords.md)) | Microsoft blog "Your Pa$$word doesn't matter" (README link) |
| Multi-factor authentication | 14, 24 | [§14.3](../../book/14-passwords.md), [§14.10](../../book/14-passwords.md) | aut p.2 (Table 3.1 req. 3), p.4 (Fig. 3.2) |
| Passkeys / WebAuthn / challenge–response | 17–18 | [§14.2](../../book/14-passwords.md) (challenge–response), [§12.1](../../book/12-digital-signatures.md) | – |
| Cookie / session-based authentication | 19 | [§20.4](../../book/20-cookies-and-session-management.md) | – |
| Biometrics / fingerprint minutiae | 20–23 | – | aut p.4 |
| NIST SP 800-63 model (RA, CSP, claimant, verifier, RP) | – | – | aut p.2–3 (Fig. 3.1) |
| Assurance levels 1–4 / potential impact | – | – | aut p.5–6 |
| Access control definition and mechanisms | 25–27 | [§35.2](../../book/35-firewalls.md) | ac p.2–4 |
| Security policy & inconsistency | 28–30 | – | course-README exercise 4 |
| DAC | 31–34 | – | ac p.4, p.6–13 |
| Unix permissions, chmod/chown | 32 | [§1.6](../../book/01-security-principles.md) (briefly) | ac p.13–15 |
| SetUID / SetGID / sticky bit / superuser | 34 | [§1.13](../../book/01-security-principles.md) (TOCTTOU with access checks) | ac p.15 |
| Unix ACLs (extended) | – | – | ac p.15–16 |
| Access control matrix | 35–36 | [§35.2](../../book/35-firewalls.md) (idea) | ac p.6–9, extended matrix p.9–12 (Fig. 4.3, Table 4.3 rules R1–R8) |
| ACL vs capability list (tickets), authorization table | 37–38 | – | ac p.6–9 (Fig. 4.2, Table 4.2) |
| Protection domains | – | – | ac p.12–13 |
| Reference monitor / complete mediation | 4 (implicit) | [§35.5](../../book/35-firewalls.md), [§1.8](../../book/01-security-principles.md), [§1.12 TCB](../../book/01-security-principles.md) | ac p.9–12 (Fig. 4.4) |
| MAC (default deny, labels/clearances) | 39 | [§1.10](../../book/01-security-principles.md) (default deny) | ac p.4 |
| Bell-LaPadula | 40 | – | – (Stallings ch. 27, not assigned) |
| Biba | 41 | – | – |
| SELinux / AppArmor / Android DAC+MAC | 39, 42 | – | – |
| RBAC, role hierarchies, RBAC0–3 | 43–44 | – | ac p.16–22 |
| RBAC constraints (mutual exclusion, cardinality, prerequisite) | – | [§1.7](../../book/01-security-principles.md) (separation of duty idea) | ac p.21–22 |
| ABAC (subject/object/environment attributes) | 45 | – | ac p.22–28 (movie-rating example vs RBAC role explosion p.27–28) |
| Least privilege | 39, 43 (implicit) | [§1.6](../../book/01-security-principles.md) | ac p.4 (Table 4.1 req. 5) |

## Assigned reading and exercises

**Required reading** (Stallings & Brown, *Computer Security: Principles and Practice*, 4th ed.):
- Section 3.1, Digital User Authentication Principles → [sources/aut.md](sources/aut.md)
- Sections 4.1–4.6, Access Control → [sources/ac.md](sources/ac.md)
- Related CS161 textbook chapter (not formally assigned, but it covers the password half of the lecture): [Ch. 14 Passwords](../../book/14-passwords.md). The reference monitor is in [§35.5](../../book/35-firewalls.md) and the principles in [Ch. 1](../../book/01-security-principles.md).

**Extra reading**: Alex Weinert (Microsoft), "Your Pa$$word doesn't matter", blog post, 2019-09-07 (external link in course-README; its point is that MFA matters far more than password strength).

**Exercises**:
1. Check haveibeenpwned.com to see where your credentials have leaked.
2. Stallings problems 4.5 and 4.8 (see [stallings/exercises.md](../../stallings/exercises.md)):
   - **4.5**: "UNIX treats file directories in the same fashion as files … consider a file with protection mode 644 (octal) contained in a directory with protection mode 730. How might the file be compromised?" **Solution** ([sources/stallings-solutions-…](sources/stallings-solutions-authentication-and-control-access.md)): only the owner can write *f*, but the group has write (+x) on directory *d*. So any group member can delete *f* from *d* and put in a different version, which is effectively the same as modifying it.
   - **4.8**: "Using an ABAC approach, write policy rules: (a) age > 35 → only Research Grants (RG); (b) age ≤ 35 → RG and Travel Grants (TG)." **Solution**: `R1: can_access(a,g,e) ← Age(a) > 35 ∧ Grants(g) ∈ {RG}` and `R2: can_access(a,g,e) ← Age(a) ≤ 35 ∧ Grants(g) ∈ {RG, TG}`, which combine to R = R1 ∨ R2. (The ∧ symbols were lost in the PDF text extraction.)
3. OverTheWire Bandit wargame, especially levels 5, 6 and 7 (finding files by properties such as size, owner and group with `find`, which relates to the Unix permissions on slides 32–34).
4. **Policy conflicts**: given rules R1–R12 and domain constraints C1–C7 (in [course-README.md](course-README.md)), find the 7 potential conflicts. No official solution is in the folder. **Our answer** (a conflict arises when one document can match two rules that violate C2, unique downgrading type, or C3, unique (time, level)):
   1. R4 vs R8: a *permanent mission plan* must be "by order" (R4) but every mission plan "at a time" (R8). (C2)
   2. R5 vs R9: a mission report "at a time" vs "by order". (C2)
   3. R9 vs R10: a mission report about a computer failure: "by order" vs "at a time". (C2)
   4. R8 vs R11: a mission plan for a cancelled mission: "at a time" vs "by order". (C2)
   5. R3 vs R11: an *occasional* mission plan for a cancelled mission: "at a time" vs "by order". (C2)
   6. R3 vs R12: "downgraded in a short time" vs "to public the day after the end of the mission". The (time, level) pair may differ. (C3)
   7. R1/R2 vs R12 (also R1/R2 vs R3): a secret (confidential) mission plan "after 10 (5) years" vs "the day after mission end / short time". (C3)

   (R4 vs R11 do not conflict, since both say "by order". R6/R7 apply only to "any other document", so they cannot clash with the mission rules.)

## Quiz

No quiz file in this folder. The slides contain in-lecture questions:
- **Slide 24, "Is a password + security question two factors?"** No. Both are *knowledge* factors, so it is single-factor authentication with two secrets. (our answer; aut p.4)
- **Slide 24, "A security key unlocked with a PIN?"** Yes, 2FA: *possession* (key) + *knowledge* (PIN). The PIN is checked locally by the authenticator (slide 17 "verification"). (our answer)
- **Slide 30, "More inconsistencies?"** (our answer) (1,10) Alice can read any public file vs cannot read any file if her password has expired. (2,10) can write own public files vs cannot write if expired. (4,7) given on slide 29. (4,8) can downgrade any file vs cannot write password files (if downgrading counts as a write). (4,10) can downgrade any file vs cannot do anything once expired (if downgrading counts as read/write).
- **Slide 38, "ACL vs capability list: pros and cons?"** (our answer, from ac p.6–8). ACL: easy to see/revoke who can access a given object, but hard to see everything one user can access. Capability list: easy to see/delegate a user's rights, but hard to find/revoke everyone who can access an object, and tickets must be unforgeable (OS-held or cryptographic token). Authorization table (ac p.8–9) gives both views.

## Gaps and pitfalls

- **Biggest gap**: the CS161 textbook has **no** access-control-model content. DAC/MAC/RBAC/ABAC, ACM/ACL/capabilities, Bell-LaPadula, Biba, Unix permissions and SetUID are all missing; only the generic reference-monitor (§35.5) and principles (Ch. 1) are there. Use the slides + Stallings ch. 4 for these. **BLP and Biba appear only in the slides** (Stallings defers them to ch. 27, which is not assigned).
- Also missing from the textbook: biometrics/fingerprints, passkeys/WebAuthn, password managers, Schneier's password method, the NIST assurance levels and the policy-inconsistency material.
- **Factor count**: slides use 3 factors (typing dynamics counted as inherence). Stallings uses 4 means (static biometric "is" vs dynamic biometric "does", where typing rhythm is "does"). Two items from the *same* category are not MFA.
- **Attack names**: slide "sniffing" = book "eavesdropping"; slide "spoofing" ≈ book "phishing/social engineering"; slide "server breach" = book "server compromise"; "snooping" = shoulder-surfing (not in the book).
- **BLP vs Biba directions**: it is easy to mix them up. BLP (confidentiality): *no read up, no write down* (the "simple security" and "*-property"). Biba (integrity): *no read down, no write up*, which the slides phrase as "read up / write down". The slides write "iif" for "iff". Check the inequality direction: BLP read needs class(R) ≤ class(A), write needs class(A) ≤ class(R).
- **ACL = column, capability list = row** of the ACM (rows = subjects, columns = objects). Do not swap them.
- **Model ↔ controller** (slide 31): in DAC the *owner* decides; in MAC the *system/OS* enforces and users cannot override (not even the owner); RBAC is set by an admin; ABAC by admin + environment attributes. The models can be combined (Android = DAC + SELinux).
- **Unix directory trap** (Stallings 4.5): write permission on a directory lets you delete/replace files in it even without write permission on the file. The sticky bit (e.g. /tmp) prevents this.
- **SetUID root programs** run with the owner's (root's) effective UID. Any bug in them means privilege escalation. That is why you list them with `find / -perm /6000` (SetUID = 4000, SetGID = 2000).
- **Passkeys**: the PIN/biometric never goes to the server. It only unlocks the private key locally ("verification" vs "authentication" on slide 17). The server stores only the public key, so a server breach leaks nothing reusable and phishing fails because the credential is bound to the origin.
- **Rate limiting** helps against *targeted* guessing but not against *untargeted* guessing (one guess on many accounts). This is a book point (§14.5) that the slides do not make.
- **Course numbering**: the course page calls this "Lecture 7" although the folder is 080.
