# Lecture 140: Invited lecture 2 – Digital forensics (and incident response) (01/12)

> Note: the folder is named `140-conclusion`, but its course README describes the second invited lecture (digital forensics), not a course conclusion/wrap-up.

- **Files**:
  - `course-README.md` – the course page for this session: speaker, abstract, the case to be worked on and the preparation link.
  - `sources/` – **empty**. The course folder has no PDFs (no slides, no quiz, no reading) for this session.

## What the session is
- **Speaker:** Thor Tryvard, department leader for Security Engineering, TDC Erhverv (guest lecturer).
- **Format:** a hands-on walk-through of the fundamentals of digital forensics ("procedures, tools, stories and more"), built around one case:
  - A manager fires an employee for breach of contract. While the employee is clearing their desk, the manager takes back a USB stick labelled with the company name. The employee says *"I dare you to plug it in."* You are given the USB stick to analyse.
- **Preparation:** students install the tools and download the evidence on their Kali VM. Both are at https://github.com/Jupithor/ITU (this link was not fetched or checked here).

## Overview of the pensum
There are no slides, so the points below come from the abstract plus standard forensics practice. They are background, not course-confirmed content.
- **Never plug suspicious media into a live workstation.** The employee's dare hints at malware: autorun, a BadUSB/HID device, or a USB killer. Work on a forensic image in an isolated VM, with a hardware write blocker if you have one.
- **Acquisition:** make a bit-for-bit image (e.g. `dd`/`dc3dd`/FTK Imager), then hash it (MD5/SHA-1/SHA-256) to prove integrity. Do all analysis on a copy, never on the original.
- **Chain of custody:** record who handled the evidence, when, and what they did with it.
- **Analysis:** look at the file system and partitions (e.g. Sleuth Kit/Autopsy), recover deleted files, carve files from unallocated space, build a timeline (MAC times), and check file signatures against extensions.
- **Incident response lifecycle** (NIST SP 800-61): preparation → detection & analysis → containment, eradication & recovery → post-incident activity.
- **Links to the rest of the course:** hashes as integrity proof, malware, and logging/IDS as a source of evidence.

## Related textbook sections
The textbook does not cover digital forensics or incident response. The closest sections are:
| Concept | Textbook | Why relevant |
|---|---|---|
| Hash functions for evidence integrity | [§7.1–7.2](../../book/07-cryptographic-hashes.md) | Hashing the image proves it has not been changed (second-preimage/collision resistance) |
| Logs as evidence | [§36.4](../../book/36-intrusion-detection.md) | Logging gives an after-the-fact record, which is exactly the kind of record forensics uses |
| Detection (NIDS/HIDS, FP/FN) | [§36.1–36.3, §36.5](../../book/36-intrusion-detection.md) | The "detection & analysis" phase of incident response |
| Malware on the USB stick | [§38.1–38.4](../../book/38-malware.md) | Viruses/worms; why you should not plug the stick in |

## Assigned reading and exercises
- No required reading and no exercises are listed. The only exercise is the hands-on case, with evidence from https://github.com/Jupithor/ITU.

## Quiz
- None.

## Gaps and pitfalls
- **Not in the textbook at all.** Any exam question on this topic has to rely on the lecture itself (which we do not have in this folder) and on general knowledge.
- **Folder name vs. content:** "140-conclusion" is a forensics guest lecture, not a course summary.
- **Typical traps:**
  - Analysing the original instead of a verified copy.
  - Forgetting to hash the image both before and after analysis.
  - Mixing up imaging (bit-for-bit, includes slack and unallocated space) with a logical file copy.
  - Mixing up forensics (after the fact, evidence-grade) with intrusion detection (real-time).
