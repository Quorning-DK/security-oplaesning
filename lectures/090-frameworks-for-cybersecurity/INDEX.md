# Lecture 8: Frameworks for Cybersecurity — Diamond Model, MITRE ATT&CK, Digital Forensics & Incident Response (20/10)

Folder `090-frameworks-for-cybersecurity`. Original slides by Oksana Kulyk.

- **Files**:
  - [sources/frameworks.md](sources/frameworks.md): **main deck** `Frameworks.pdf` (78 slides, the one the course README links). Slide refs below such as "fw26 s.N" use this numbering.
  - [sources/frameworks-for-cybersecurity-slides.md](sources/frameworks-for-cybersecurity-slides.md): an older copy of the same deck dated 11/09/2025 (77 slides). It does not have the "Potential BSc project" slide (fw26 s.2), so **old slide number = fw26 number − 1** from slide 2 on. Some slides in this copy do have extracted text (for example the Diamond mini-exercise answer is old s.17 = fw26 s.18).
  - [course-README.md](course-README.md): the course page, with the reading list and exercises.
  - Slides 4–17 (Diamond Model) and 61–62 (NovaTech activity threads) are images with no extractable text. Their content was read from rendered images and is summarised in this file.

## Overview of the pensum

- **Diamond Model of Intrusion Analysis** (Caltagirone et al. 2013): "an *adversary* deploys a *capability* over *infrastructure* against a *victim*". It has four core features. Capability and infrastructure are the technical axis. Adversary and victim are the socio-political axis.
- What each vertex means and its sub-concepts:
  - Adversary: operator vs. customer, activity clusters.
  - Victim: persona vs. assets vs. susceptibilities; victim of opportunity vs. victim of interest.
  - Capability: capability capacity, adversary arsenal.
  - Infrastructure: Type 1 (owned by the adversary) vs. Type 2 (an intermediary).
- **Pivoting**: you use what you know about one vertex to find the others. There are four "centered" approaches: victim-, capability-, infrastructure- and adversary-centered. **Activity groups** are commonalities found across several events.
- You must be able to **map an incident narrative onto the 4 vertices**. The ransomware mini-exercise (fw26 s.17–18) and README exercise 1 (Astaroth) both practise this.
- **MITRE ATT&CK** is a knowledge base of adversary behaviour from real-world observations. Its hierarchy is **tactic (why) → technique (how) → sub-technique → procedure**. Enterprise has 14 tactics. Tactics are **unordered** and an attack need not use all of them.
- Know the **14 Enterprise tactics in order**, each with an example technique ID from the ApexSoft running example (fw26 s.24–37), and how they relate to the cyber kill chain stages.
- Mapping to ATT&CK can start **from a narrative** (a report someone else wrote) or **from raw data** (logs and timelines, which needs forensics skills). ATT&CK also lists **mitigations (M-IDs) and detection data sources (DS-IDs)** per technique. **D3FEND** is the defensive counterpart, with seven steps: Model, Harden, Detect, Isolate, Deceive, Evict, Restore.
- **Digital forensics** is the examination of digital evidence. Its uses: detect attacks, find root causes, and collect evidence for attribution and law enforcement (**chain of custody**).
- **Indicators of Compromise (IoC)** follow the NIST definition. Examples: IP addresses, file hashes, commands. IoCs can be changed by the adversary and go out of date.
- **Data sources**: network, email, host, mobile, cloud, cyber-physical/ICS, and online/OSINT. Know what evidence each gives and its challenges. Tools: Volatility (memory), Autopsy (disk/files), Wireshark (network), SIFT, EDR, Maltego.
- **Digital investigation process**:
  - Collection: Protect (consider volatility), Acquire (images, memory snapshots, logs), Ensure integrity (compare hashes).
  - Interpretation: Recover, Navigate, Identify/extract, Analyse (correlate sources, map to CKC/Diamond/ATT&CK, build a timeline).
  - Report: think about the audience, be transparent about uncertainty, keep the chain of custody.
- **Anti-forensics**: secure deletion, log manipulation, time tampering. This links to the ATT&CK Defense Evasion tactic.
- **Intrusion detection**: NIDS vs. HIDS; rule-based vs. anomaly-based detection; false positives and false negatives ("cry wolf", alert fatigue). This part is covered in the textbook, ch. 36.
- **Incident response**: Triage → Contain → Analyse → Remediate → Recover, and notify stakeholders (this can be a legal duty, e.g. under GDPR).

## Slide-by-slide map

Slide numbers are for the main deck `Frameworks.pdf` ([sources/frameworks.md](sources/frameworks.md)). Subtract 1 for the older 11/09 copy.

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1–3 | Title, BSc project ideas, plan ("Goal: distinguish observations from interpretation") | – | s.2 exists only in the 2026 deck |
| 4–5 | Diamond Model: definition, technical vs. socio-political axes, uses (single events, activity groups) | not in textbook: Caltagirone et al. 2013, §3–8 (README reading) | image-only slides |
| 6–7 | Adversary: how identity is inferred; adversary operator / customer / activity cluster; ATT&CK group table | not in textbook: Diamond Model paper | image-only |
| 8 | Victims: victim of opportunity vs. of interest; persona, assets, susceptibilities | not in textbook: Diamond Model paper | image-only |
| 9 | Socio-political relationship (enduring vs. fleeting); cyber victimology → attribution | not in textbook: Diamond Model paper | image-only |
| 10 | Capabilities: tools and vulnerabilities, capability capacity, adversary arsenal (example: ITU access-card forging) | not in textbook: Diamond Model paper | image-only |
| 11 | Infrastructure: IPs/domains, accounts, devices; Type 1 vs. Type 2 | not in textbook: Diamond Model paper | image-only |
| 12 | Use of the model: **pivoting** between vertices; activity groups | not in textbook: Diamond Model paper | image-only |
| 13–16 | Victim-, capability-, infrastructure- and attacker-centered analysis (honeypots, malware analysis, domain registrar lookups, threat-intel reports) | partial: honeypots/IDS in [§36.1–36.3](../../book/36-intrusion-detection.md); malware analysis in [§38.1–38.3](../../book/38-malware.md) | image-only |
| 17–18 | Mini-exercise: ransomware on a political party's office → map to the 4 vertices (answer on s.18) | not in textbook | ransomware context: [§38.1](../../book/38-malware.md) |
| 19 | Diamond summary | – | image-only |
| 20–23 | ATT&CK: what it is, Enterprise (14 tactics / 211 techniques / 468 sub-techniques), Mobile, ICS, groups, software, mitigations, use cases; tactic → technique → sub-technique → procedure | not in textbook: MITRE *ATT&CK Design and Philosophy* §3 (README reading) | |
| 24–37 | The 14 tactics, one slide each, using the **ApexSoft** running example (James the intern → Steve the IT admin → Susanne the CEO) | mostly not in textbook. Related: phishing/social engineering [§1.2](../../book/01-security-principles.md), least privilege [§1.6](../../book/01-security-principles.md) (s.29), password storage [§14.3](../../book/14-passwords.md) (s.28, s.31) | see the tactic table in "Concept → where to read" |
| 38–42 | Mapping to ATT&CK from a narrative (s.38–39) and from raw data / a timeline (s.40–42) | not in textbook | s.39 has a typo; see pitfalls |
| 43–44 | Mini-exercise: map the ransomware case to ATT&CK techniques (answer s.44: T1566.001, T1204.002, T1036, T1027, T1005, T1041, T1071, T1486) | not in textbook | |
| 45–47 | Detection and mitigation in ATT&CK (M1021, DS0015); D3FEND; summary | detection idea: [§1.4](../../book/01-security-principles.md) "Detect if you can't prevent" | D3FEND: https://d3fend.mitre.org |
| 48–51 | Digital forensics: definition, role in cybersecurity, chain of custody, **IoC** (NIST definition) | not in textbook: NIST *Digital Investigation Techniques* (Lyle et al. 2022) §4 | |
| 52–58 | Data sources: network, email, host, mobile, cloud, cyber-physical, online | network/host vantage points: [§36.2–36.4](../../book/36-intrusion-detection.md) | |
| 59 | Tools: Volatility, Autopsy, Wireshark, SIFT, EDR, Maltego, NIST tool catalog | not in textbook | README exercise 2 |
| 60–68 | **NovaTech** case study: activity threads in CKC stages (s.61–62), indicators on Jane's and John's laptops, timelines, next investigative steps | not in textbook | s.61–62 are image-only CKC tables |
| 69–73 | Digital investigation process: Collection (Protect/Acquire/Ensure) → Interpretation (Recover/Navigate/Identify/Analyse) → Report | not in textbook: NIST Lyle et al. 2022 §4 | integrity by hash: [§7.2](../../book/07-cryptographic-hashes.md) |
| 74 | Anti-forensic methods | not in textbook | ties to ATT&CK Defense Evasion (s.30) |
| 75–76 | Intrusion detection: NIDS/HIDS, responses, rule-based vs. anomaly-based, FP/FN | [§36.1–36.10](../../book/36-intrusion-detection.md) | the book also has specification-based and behavioral detection |
| 77 | Incident response: Triage, Contain, Analyse, Remediate, Recover + Notify | not in textbook: NCSC "Technical response capabilities"; partly [§1.4](../../book/01-security-principles.md) (response, backups) | |
| 78 | Summary | – | |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Diamond Model (4 core features) | fw26 s.4–5 | – | Diamond paper §3–8 (README link); old deck s.3–4 |
| Adversary operator / customer / activity cluster | s.7 | – | |
| Victim persona / assets / susceptibilities | s.8 | – | |
| Victim of opportunity vs. victim of interest | s.8–9 | – | |
| Socio-political axis, cyber victimology | s.9 | – | |
| Capability capacity, adversary arsenal | s.10 | – | |
| Infrastructure Type 1 / Type 2 | s.11 | – | |
| Pivoting; activity groups | s.12 | – | |
| Victim-/capability-/infrastructure-/adversary-centered analysis | s.13–16 | – | |
| Honeypots | s.13 | – (not covered) | |
| Mapping an incident to the Diamond | s.17–18 | – | old deck s.17 has the answer text |
| MITRE ATT&CK (purpose, matrices, use cases) | s.22 | – | ATT&CK Design & Philosophy §3 |
| Tactic / technique / sub-technique / procedure (TTP) | s.23 | – | |
| Reconnaissance (T1589.003, employee names) | s.24 | – | |
| Resource Development (T1584.001, compromise domains) | s.25 | – | |
| Initial Access (T1566.002, spearphishing link) | s.26 | social engineering: [§1.2](../../book/01-security-principles.md), [§14.1](../../book/14-passwords.md) | |
| Execution (T1204.002, malicious file) | s.27 | malware: [§38.1](../../book/38-malware.md) | |
| Persistence (T1078.004, valid cloud accounts) | s.28 | – | |
| Privilege Escalation (T1098.003, additional cloud roles) | s.29 | least privilege: [§1.6](../../book/01-security-principles.md) | |
| Defense Evasion (T1562.008, disable cloud logs) | s.30 | evasion of signatures: [§38.3](../../book/38-malware.md) | |
| Credential Access (T1552.001 credentials in files; T1555 from browsers) | s.31 | client-side malware stealing passwords: [§14.3](../../book/14-passwords.md) | |
| Discovery (T1087.004), Lateral Movement (T1534) | s.32–33 | – | |
| Collection (T1114.002), Command and Control (T1219.002) | s.34–35 | – | |
| Exfiltration (T1567.002), Impact (T1657) | s.36–37 | – | |
| Mapping to ATT&CK from narrative vs. raw data | s.38–42 | – | |
| ATT&CK mitigations (M1021) and data sources (DS0015) | s.45 | – | |
| D3FEND (Model/Harden/Detect/Isolate/Deceive/Evict/Restore) | s.46 | – | |
| Cyber kill chain (CKC) | s.24–37 cross-refs, s.61–62, s.72 | – (not covered) | only in this deck's images; probably also in Lecture 1 |
| Digital forensics | s.49–50 | – | NIST Lyle et al. 2022 §4 |
| Chain of custody | s.50, s.73 | – | |
| Indicators of compromise (IoC) | s.51, s.71 | "evidence of compromise" (behavioral detection) in [§36.10](../../book/36-intrusion-detection.md) | |
| Forensic data sources (network/email/host/mobile/cloud/CPS/online) | s.52–58 | NIDS/HIDS/logging: [§36.2–36.4](../../book/36-intrusion-detection.md) | |
| Volatility / Autopsy / Wireshark / EDR / Maltego | s.59 | – | README exercise 2 |
| NovaTech case: timeline building | s.60–68 | – | |
| Order of volatility; imaging; hash verification | s.70 | hash properties: [§7.2](../../book/07-cryptographic-hashes.md) | |
| Investigation process (Collection, Interpretation, Report) | s.69–73 | – | NIST Lyle et al. 2022 |
| Anti-forensics | s.74 | – | |
| NIDS vs. HIDS | s.75 | [§36.2](../../book/36-intrusion-detection.md), [§36.3](../../book/36-intrusion-detection.md) | |
| Rule-based (signature/specification) vs. anomaly-based detection | s.76 | [§36.6–36.9](../../book/36-intrusion-detection.md) | |
| False positives / false negatives, base-rate problem | s.76 | [§36.5](../../book/36-intrusion-detection.md) | |
| Incident response steps | s.77 | partly [§1.4](../../book/01-security-principles.md) | NCSC technical response capabilities |

## Assigned reading and exercises

**Required reading** (from [course-README.md](course-README.md)). The CS161 book is used only for intrusion detection.
- Caltagirone, Pendergast & Betz (2013), *The Diamond Model of Intrusion Analysis*, Sections 3–8. External PDF, not in the textbook.
- MITRE: *ATT&CK Design and Philosophy* (March 2020), Section 3, skipping 3.5–3.9. Also the blog post "Getting Started with ATT&CK CTI". External.
- Lyle et al. (2022), *Digital Investigation Techniques: A NIST Scientific Foundation Review*, Section 4, omitting 4.8–4.10. External.
- Wagner, Weaver et al., *Computer Security*, "Intrusion Detection" → [book/36-intrusion-detection.md](../../book/36-intrusion-detection.md) (§36.1–36.10). Related: [ch. 37 Abusing Intrusion Detection](../../book/37-abusing-intrusion-detection.md) and [ch. 38 Malware](../../book/38-malware.md).
- NCSC, *Technical response capabilities* (incident management). External.

**Exercises** (none are Stallings problems; [stallings/exercises.md](../../stallings/exercises.md) has nothing for this lecture):
1. Read Microsoft's write-up of the **Astaroth fileless campaign** and map it to the Diamond Model aspects. This works like the mini-exercise on s.17–18.
2. Set up **Kali Linux** and get to know **Wireshark**, **Autopsy** and **Volatility** (see s.59).
3. Read the ATT&CK training example **"Cybereason Cobalt Kitty – tactic hints"** and fill in the techniques and sub-techniques for the tactics it identifies. This works like s.43–44.

**Solutions**: there are no solution files in `sources/`. The only worked answers are on the slides: Diamond mapping on fw26 s.18 (old deck s.17) and ATT&CK mapping on fw26 s.44 (old deck s.43).

## Quiz

There is no quiz file for this lecture. The two in-class mini-exercises and their slide answers are below.

- **Diamond mini-exercise (s.17 → s.18)**: a ransomware attack on a local political party's office.
  - Adversary: unknown; ransom note asking 0.8 BTC; financially motivated.
  - Capability: the malware `Important information for candidates.pdf.exe` (SHA1 d9a548e1…); it encrypts and exfiltrates.
  - Infrastructure: the email address info@electoralparty.com, exfiltration IP 92.263.12.145, the BTC wallet.
  - Victim: the party office; its data was encrypted and stolen.
- **ATT&CK mini-exercise (s.43 → s.44)**, same case:
  - Initial Access: T1566.001 Spearphishing Attachment.
  - Execution: T1204.002 Malicious File.
  - Defense Evasion: T1036 Masquerading (`.pdf.exe`), possibly T1027 Obfuscated Files.
  - Collection: T1005 Data from Local System.
  - Exfiltration/C2: T1041 Exfiltration Over C2 Channel; T1071 Application Layer Protocol.
  - Impact: T1486 Data Encrypted for Impact.
- **NovaTech discussion (s.63)**: "Which indicators should you expect and where?" (our answer, based on s.64–68):
  - Network: connections to the external IP 258.146.42.78 with large outbound transfers.
  - Host: the process `pwned.exe`, an autorun registry key, and the timing of document access.
  - Email: the phishing mail from victor@wineexperience.com to John, then the internal spearphish from John to Jane.
  - In ATT&CK terms: T1566.001 → T1204.002 → persistence through Registry Run Keys (T1547.001) → C2 → T1534 Internal Spearphishing → exfiltration (our answer).

## Gaps and pitfalls

- **Most of the lecture is not in the textbook.** The Diamond Model, MITRE ATT&CK, D3FEND, the cyber kill chain, digital forensics, chain of custody, IoCs, anti-forensics and incident response are all missing from CS161. Only intrusion detection (ch. 36) overlaps. For the rest, rely on the slides and the external readings.
- The **Diamond slides (s.4–17) are images**, so a text search of `sources/` will not find "capability capacity", "Type 1 infrastructure", "pivot" and similar terms. Use this INDEX and [terms.tsv](terms.tsv).
- **Detection taxonomy differs.** The slides use two classes: rule-based (known malicious indicators, known malicious behaviour, deviations from accepted behaviour) and anomaly-based (ML/trained). The book uses four: signature-based, anomaly-based, specification-based and behavioral (§36.7–36.10). In the slides, "rule-based" covers the book's signature, specification *and* behavioral detection. The book notes that anomaly detection is rarely deployed. §36.10 behavioral detection has no `###` heading in the extracted file; search for "36.10".
- **ATT&CK tactics are unordered** (s.23), even though the matrix columns are listed left to right. The kill chain *is* a sequence. Exams like to test this contrast.
- Tactic = *why* (goal); technique = *how*; sub-technique = a more specific version (dotted ID such as T1566.002); procedure = a concrete use by a specific actor or tool. Mitigations use `M####`, data sources use `DS####`, groups use `G####`, software uses `S####`.
- **Slide typo (s.39):** "Phishing" is labelled T1589.003, which is actually the Reconnaissance technique "Employee Names". Phishing is **T1566** (.001 attachment, .002 link). Also: ATT&CK has no "Weaponisation" or "Delivery" tactic. Those are CKC stages, which s.26 relates to the ATT&CK tactic *Initial Access*.
- **Spearphishing link vs. attachment:** ApexSoft is a link (T1566.002). The ransomware and NovaTech cases are attachments (T1566.001).
- Persistence in the ApexSoft example uses *valid accounts* (T1078.004), not malware. The slides say this can be **less detectable** than persistent malware.
- **Infrastructure vs. capability** is easy to confuse in the Diamond. The *malware* is a capability. The *email address, IP, domain and wallet* are infrastructure. The BTC address appears in both the adversary and infrastructure entries of the answer key.
- **Collection vs. Exfiltration**: Collection gathers the data (e.g. downloading emails). Exfiltration moves it out (e.g. uploading to cloud storage).
- **Forensic volatility trade-off (s.70):** turning devices off right away destroys volatile evidence (RAM, live connections). Integrity is shown by **comparing hashes** of the original and the image.
- NovaTech timelines (s.65, s.67) contain inconsistent dates in the slides (04-24 vs. 04-25 for John's events). On an exam, reason from causal order: Wine Experience mail → `pwned.exe` → C2 → `report.docx` → mail to Jane.
- The **IR order** is Triage → Contain → Analyse → Remediate → Recover (+ Notify). Contain and Remediate use similar measures, but Contain *stops spread* while Remediate *removes* the threat.
- The fictional IPs in the slides (92.263.12.145, 258.146.42.78) are not valid IPv4 addresses (octet > 255). They are used here as examples only.
