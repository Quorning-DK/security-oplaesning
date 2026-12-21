# Glossary (lexicon)

553 entries merged from every lecture's `terms.tsv`, sorted A–Z. Columns: definition, where it is on the slides, where the textbook explains it (§ = Berkeley CS161 section; see [book/INDEX.md](book/INDEX.md)), and which lecture.


## #

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **/etc/shadow** | Root-only file that holds users' password hashes; changed via the privileged passwd program. | sec22-2 s.20-22 | §14.7 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **/tmp** | World-writable directory for temporary files. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **/usr/share/dict/words** | A system word list file, used for the grep/wc data-wrangling exercise. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |

## A

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **abelian group** | A group whose operation is also commutative (g◦h = h◦g). | asym s.6 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **absolute path** | A path starting at the filesystem root /, e.g. /tmp/missing. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Access control** | Restricting which subjects may perform which operations on which objects. | intro26 s.44, s.52 | §1.8 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Access control** | Process by which use of system resources is regulated according to a security policy. | aac24 s.27 | §35.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Access Control List (ACL)** | Per-object list of subjects and their rights (a column of the ACM). | aac24 s.37 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Access Control Matrix (ACM)** | Matrix with subjects as rows and objects as columns; entry ACM[s,o] holds s's rights on o. | aac24 s.35 | §35.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Accountability** | Being able to trace actions uniquely to the responsible entity. | intro26 s.44 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Activists (hacktivists)** | Politically motivated adversaries, e.g. pro-Russian groups running DDoS attacks against Danish organisations. | intro26 s.25, s.32 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Activity group** | Set of individual intrusion events grouped by shared features (same infrastructure, victim type, technique). | fw26 s.5, s.12 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **additive vs multiplicative notation** | Writing the group operation as g+h or g·h regardless of whether it is integer addition/multiplication. | asym s.7 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **AddRoundKey** | AES step XORing the state with the round key; the only key-dependent step. | lecture3 s.29 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Adversary** | The party that tries to violate a system's security goals, characterised by its motivation, access, resources and capability. | intro26 s.22-27 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Adversary (Diamond)** | Entity (person, group, organisation) conducting the activity with the goal of compromising the system; identity usually inferred from indicators, tactics and targets. | fw26 s.6 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Adversary activity cluster** | Groups of adversaries commonly acting together, e.g. state-sponsored groups. | fw26 s.7 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Adversary arsenal** | The full set of capabilities an adversary possesses. | fw26 s.10 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Adversary customer** | The entity that benefits from the result of the compromise (may differ from the operator, e.g. a state using hacktivists). | fw26 s.7 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Adversary operator** | The actual entity carrying out the intrusion activity. | fw26 s.7 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **AEAD** | Authenticated Encryption with Associated Data: Seal(k,n,m,a)->(c,tag), Open returns m or FAIL; a is authenticated but not encrypted. | lecture3 s.35, 49 | §8.8 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **AEAD** | Authenticated Encryption with Associated Data, e.g. AES-GCM, which replaces separate MAC+encrypt in TLS 1.3. | lecture4 s.44 | §8.8 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **AES** | Advanced Encryption Standard: 128-bit block cipher with 128/192/256-bit keys and 10/12/14 rounds. | lecture3 s.22-30 | §6.4 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **AES state** | The 128-bit block arranged as a 4x4 byte matrix, filled column by column. | lecture3 s.24 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **AES-GCM** | AEAD mode built on AES in counter mode plus a polynomial MAC; nonce reuse breaks confidentiality and integrity. | lecture3 s.49 | §8.8 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Alert protocol** | TLS sub-protocol for signalling errors. Fatal alerts terminate the connection and warnings may not. | lecture4 s.48 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Alice-Bob notation** | Informal protocol narration writing each step as 'n. A -> B : message'. | lecture4 s.5 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Allowlist (whitelist)** | Default-deny: only explicitly permitted items are allowed, an application of fail-safe defaults. | intro26 s.51 | §35.2 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Amplification attack** | Spoofed requests with the victim as source that each trigger larger or multiple replies to the victim. | netsec s.66-67 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Amplification factor** | Ratio of response size to request size in an amplification attack (slide: 30 B to 150 B). | netsec s.66 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Anomaly-based detection** | Detection by training a system to recognise unusual behaviour; quality depends on training data and model. | fw26 s.76 | §36.8 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Anti-forensics** | Attacker methods to avoid detection or attribution: secure deletion, log manipulation, system-time tampering. | fw26 s.74 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **ARP** | Address Resolution Protocol; broadcasts to map an IP address to a MAC address on the LAN and caches the answer. | netsec s.38 | §26.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **ARP spoofing / cache poisoning** | Sending forged ARP replies so the victim maps another host's IP to the attacker's MAC, redirecting traffic (MITM or DoS). | netsec s.42,44 | §26.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **arpwatch** | Tool that monitors IP-to-MAC pairings and alerts on suspicious changes. | - | §26.5 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Assurance level** | NIST SP 800-63 degree of confidence (levels 1-4) that the credential user is the identity claimed. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **asymmetric (public-key) cryptography** | Cryptography where each private key has a matching public key and the private key is hard to compute from public information. | asym s.12, s.16 | §11.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Asymmetric (public-key) encryption** | Encryption with a public key for encryption and a different private key for decryption (k ≠ k'). | lecture3 s.5 | §5.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **asymmetric encryption correctness** | Decrypting with the private key what was encrypted with the public key returns the message: 𝒟(ℰ(m,pk),k) = m. | asym s.16 | §11.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **ATT&CK mitigation / data source** | Per-technique countermeasures (M####, e.g. M1021 Restrict Web-Based Content) and detection sources (DS####, e.g. DS0015 Network Traffic). | fw26 s.45 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Attack phase** | Review your designated opponent group's server and report expected behaviour, test, observation, impact, proposed correction and retest, by 24 November. | sec22-1 s.39 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Attack surface** | The set of reachable points (interfaces, services, code) through which an adversary can attack a system. | intro26 s.49 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Attribute-Based Access Control (ABAC)** | Model where decisions are rules over subject, object and environment attributes; dynamic and fine-grained. | aac24 s.45 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Auditing** | Independent review and recording of system activity, covering both authentication and access control. | aac24 s.4 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Authenticated encryption** | Scheme giving confidentiality and integrity at once, e.g. by combining encryption with a MAC. | lecture3 s.49-50 | §8.7 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Authentication** | Verifying the identity of a party or the origin of a message. | intro26 s.44 | §5.6, §14.10 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Authentication** | Verifying a claim of identity (of a user, server, document or human-ness). | aac24 s.6 | §14.10 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Authenticity** | Property that the receiver can determine who created a message. | lecture3 s.44 | §5.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Authorisation** | Deciding what an authenticated subject is allowed to do, based on an authorization database. | aac24 s.4 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Authorization table** | Table of (subject, access mode, object) triples; sorted by subject gives capabilities, by object gives ACLs. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Automated vulnerability detection** | Tools that scan discovered services for known vulnerabilities before exploitation. | sec22-2 s.25 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Autopsy** | Open-source disk and file-system forensics tool built on The Sleuth Kit. | fw26 s.59 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Availability** | Ensuring the system and data are accessible to legitimate users when needed. | intro26 s.42 | §34.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Availability** | Ensuring the system remains available for authorised uses; the goal broken by DoS. | netsec s.5 | §34.1 | [L2 Network security](lectures/030-network-security/INDEX.md) |

## B

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Backdoor** | Hidden way to bypass normal authentication; the mini project requires leaving at least two. | sec22-1 s.37 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Backdoor** | A deliberately hidden way to regain access to a system (e.g. root login) that bypasses normal authentication. | sec22-1 s.37 | §3.2 | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Backdoor** | Hidden access mechanism that lets an attacker log back in later, often as root. | sec22-2 s.14 | §3.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **BadUSB** | A USB device whose firmware pretends to be another device (e.g. a keyboard) so it can inject commands when plugged in. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **bash** | The Bourne-Again SHell, the default shell on most Linux systems and used throughout the course labs. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Basic Constraints (CA:TRUE/FALSE)** | An X.509v3 extension saying whether the certificate belongs to a CA (may sign certs) or an end user. | - | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **BEAST / CRIME / BREACH / POODLE / SMACK / FREAK** | Named attacks on TLS design or implementations: chosen plaintext, compression leaks, downgrade, state-machine skipping, export-grade ciphers. | lecture4 s.58 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Bell-LaPadula** | MAC confidentiality model: no read up (simple security) and no write down (*-property). | aac24 s.40 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Best-effort delivery** | Delivery without guarantees: packets may be lost, duplicated, corrupted or reordered. | netsec s.37 | §25.5 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **BGP** | Protocol by which autonomous systems announce IP routes; malicious ASs can hijack traffic. | netsec s.38 | §29.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Biba** | MAC integrity model, the dual of BLP: no read down and no write up (read up, write down). | aac24 s.41 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Bind shell** | Shell where the victim machine listens on a port (e.g. nc -l -p 4444 -e /bin/sh) and the attacker connects in to issue commands. | sec22-2 s.6-7 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Birthday bound** | About 2^(n/2) random messages suffice to find a collision of an n-bit hash. | - | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Black-box audit** | Security assessment done without internal knowledge of the target, using only external observation and tools. | sec22-1 s.16-17 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Black-box audit** | Pentest without insider information (only external actions such as port scanning or traffic monitoring), unlike a white-box review of design documents. | quiz Q6 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Block cipher** | Keyed permutation mapping an n-bit block to an n-bit block, invertible with the key. | lecture3 s.19, 32 | §6.4 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Bootstrapping trust** | Deriving trust in many public keys from a small set of trusted keys, e.g. one CA key. | lecture4 s.6-12 | §13.3 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Botnet / zombies** | Network of compromised machines remotely controlled to launch attacks. | netsec s.65 | §34.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Brute-force attack** | Trying every possible key until intelligible plaintext appears. | lecture3 s.11-12 | §6.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Byzantine failure** | Arbitrary channel failure, e.g. corrupted, duplicated or altered messages. | netsec s.15 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |

## C

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Caesar cipher** | Shift every letter of the alphabet by a fixed amount (key = shift); only 25 non-trivial keys. | lecture3 s.8-10 | §5.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Capability (Diamond)** | Tools, malware and exploitable vulnerabilities the adversary can use, i.e. what the attacker can do. | fw26 s.10 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Capability capacity** | What the attacker can achieve with a specific capability (e.g. forged access card gives access to most offices). | fw26 s.10 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Capability list** | Per-subject list of objects and rights (a row of the ACM); tickets must be unforgeable. | aac24 s.37 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **CAPTCHA** | Human-solvable challenge used as proof-of-work against application-resource DoS. | netsec s.70 | §24.1 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **cat** | Prints (concatenates) file contents to standard output. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **CBC mode** | Cipher Block Chaining: C_i = E_K(M_i ⊕ C_{i-1}) with C_0 = random IV; needs padding, sequential encryption. | lecture3 s.33-34 | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **cd** | Changes the current working directory. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Certificate Authority (CA)** | A party trusted to verify identities and issue (sign) certificates. | lecture4 s.9-16 | §13.4 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Certificate chain** | A sequence of certificates each certifying the key that signed the next, ending at a trusted root. | lecture4 s.16 | §13.5 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Certificate pinning** | Restricting which CAs (or keys) are accepted for a given site. | - | §31.3 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Certificate Revocation List (CRL)** | A CA-signed list of revoked certificates that clients download periodically. | lecture4 s.26-27 | §13.6 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Certificate Transparency** | Public append-only (hash-chain) logs of all issued certificates so mis-issuance can be detected. | - | §31.3 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **ChaCha20-Poly1305** | AEAD scheme combining the ChaCha20 stream cipher with the Poly1305 MAC. | lecture3 s.49 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Chain of custody** | Documented record of who handled evidence and how, so it stays admissible and trustworthy. | fw26 s.50, s.73 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **chain of custody** | A documented record of who handled a piece of evidence, when, and what they did with it. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Challenge-response** | Protocol where the verifier sends a fresh challenge and the prover answers with a value only the secret holder can compute. | aac24 s.17 | §14.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Change Cipher Spec protocol** | TLS 1.2 one-byte (value 1) message signalling the switch to the negotiated encryption. | lecture4 s.46 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **chmod** | Command that changes a file's permission bits, symbolically (chmod +x f) or in octal (chmod 755 f). | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **chmod / chown** | Unix commands to change a file's permission bits / owner, the DAC mechanism. | aac24 s.32 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **CIA triad** | Confidentiality, Integrity and Availability, the three core security goals. | intro26 s.40-42 | §5.6 (A = authenticity there) | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Cipher suite** | The negotiated combination of public-key, symmetric and MAC/hash algorithms. | lecture4 s.53-54 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Client XSS (DOM-based)** | XSS where client-side JS writes attacker-controlled data (e.g. document.URL) into the DOM; payload is not in the server response. | sec22-1 s.30, s.33-34 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **ClientHello / ServerHello** | The first handshake messages, carrying nonces and supported/selected algorithms (plus the server certificate). | lecture4 s.53-54, 57 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **closure** | Group axiom: combining any two elements of G yields an element of G. | asym s.6 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Code injection** | Injection of code into an interpreter call such as eval; SQL injection is a special case. | sec22-1 s.19 | §17.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Code injection** | Attack where unchecked user input becomes part of code the server executes; SQL injection is a special case. | sec22-2 s.4 | §17.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Collection** | ATT&CK tactic: gathering data of interest, e.g. T1114.002 Remote Email Collection. | fw26 s.34 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Collision resistance** | It is infeasible to find any m1 ≠ m2 with H(m1) = H(m2); implies second pre-image resistance. | lecture3 s.39 | §7.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Command and Control** | ATT&CK tactic: communication from compromised hosts back to the attacker, e.g. T1219.002 Remote Desktop Software. | fw26 s.35 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Command injection** | Injection of OS shell commands through input passed to a shell call (e.g. PHP passthru with ';ls;'). | sec22-1 s.20-22 | §17.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Command injection** | Attack where user input ends up inside an OS shell command, letting the attacker run arbitrary commands on the server. | sec22-2 s.4, s.7 | §17.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Command-and-control (C&C)** | Channel (e.g. IRC) used by an attacker to instruct botnet zombies. | netsec s.65 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **commit_creds(prepare_kernel_cred(0))** | Linux kernel call sequence that gives the current process root credentials; a typical kernel-exploit payload. | sec22-2 s.17 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Compartmentalisation** | Splitting a system into isolated parts so that compromising one does not compromise the rest. | sec22-2 s.27 | §1.6 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Complete mediation** | Every access to every object must be checked and controlled. | intro26 s.52 | §1.8 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Complete mediation** | Principle that every access to every object must be checked. | - | §1.8 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **computational Diffie-Hellman (CDH) problem** | Given gˣ and gʸ it is hard to compute gˣʸ. | asym s.15 | §11.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Confidentiality** | Preventing unauthorised parties from reading data. | intro26 s.40 | §5.6 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Confidentiality** | Preventing unauthorised access to information. | netsec s.5 | §5.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Confidentiality** | Property that adversaries cannot read the protected data. | lecture3 s.6-7 | §5.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Confusion** | Design principle making the relation between key and ciphertext as complicated as possible (provided by S-boxes). | lecture3 s.20, 30 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Containment vs. remediation** | Isolating the threat to stop further damage vs. removing the threat from the system. | fw26 s.77 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Content Security Policy (CSP)** | HTTP header listing allowed script sources so the browser refuses injected/inline scripts; defence-in-depth against XSS. | sec22-1 s.35 | §22.4 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Contextual escaping** | Encoding output according to where it is placed (HTML, attribute, JS) so data is rendered as text, not markup. | sec22-1 s.35 | §22.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Cookie hijacking** | Stealing a victim's session cookie, e.g. via XSS sending document.cookie to the attacker's server. | sec22-1 s.32 | §20.4 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Cookie hijacking** | Stealing a victim's session cookie (typically via XSS) to impersonate them; HttpOnly cookies mitigate it. | quiz Q1 | §20.4 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Cookie-based authentication** | After login the server sets a session-id cookie that the browser sends with each request; the server stores session data or encrypts the id. | aac24 s.19 | §20.4 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Correctness (encryption)** | Requirement that decryption with the right key returns the plaintext: D(E(m,k),k) = m. | lecture3 s.7 | §6.4 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **cp** | Copies files; several sources can be copied into one target directory in a single command. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **CRC / Frame Check Sequence** | 32-bit cyclic redundancy checksum that detects accidental errors but is not cryptographic, so an attacker can tamper undetected. | netsec s.31-33 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Credential Access** | ATT&CK tactic: obtaining credentials, e.g. T1552.001 Credentials in Files, T1555 Credentials from Web Browsers. | fw26 s.31 | §14.3 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Criminals** | Financially motivated adversaries, e.g. ransomware gangs and fraudsters. | intro26 s.26, s.32 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **CRLSets / OneCRL** | Revocation lists curated by Google/Mozilla and pushed inside the browser, so clients do not rely on the CA. | lecture4 s.31 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Cross-site scripting (XSS)** | Injection of attacker JavaScript into pages that run in a victim's browser; target is the client. | sec22-1 s.30-35 | §22 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Cryptanalysis** | Attacking a cipher by exploiting its structure and knowledge of plaintext characteristics or plaintext/ciphertext pairs. | - | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **CSRF** | Attack making a victim's browser send an authenticated request the user did not intend; assigned reading only. | - | §21.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **CTR mode** | Counter mode: C_i = E_K(IV‖i) ⊕ M_i; block cipher used as keystream generator, parallelizable, no padding. | - | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **CVE** | Common Vulnerabilities and Exposures identifier for a publicly known vulnerability (e.g. CVE-2009-2692). | sec22-2 s.9, s.19, s.21 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **CVE-2009-2692** | Linux kernel bug where sock_sendpage() was not initialised for some socket families (e.g. Bluetooth), so a NULL function pointer was dereferenced in kernel mode. | sec22-2 s.19 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **CVE-2018-14665 (Xorg)** | Xorg flaw where the -logfile and -fp options let an ordinary user overwrite /etc/shadow with an empty root password and then su to root. | sec22-2 s.21-22 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Cyber kill chain (CKC)** | Sequential attack model (reconnaissance, weaponisation, delivery, exploitation, installation, C2, actions on objectives) used to structure activity threads. | fw26 s.24-37, s.61-62 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Cyber victimology** | Studying victim characteristics to understand the attacker, also useful for attribution. | fw26 s.9 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Cybersecurity** | The protection of computer systems against an adversary. | intro26 s.20-22 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **cyclic group** | A group that has a generator, i.e. every element is a power of one element. | asym s.9-10 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |

## D

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **D3FEND** | MITRE defensive counterpart to ATT&CK: Model, Harden, Detect, Isolate, Deceive, Evict, Restore. | fw26 s.46 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Danish Criminal Code §263(1)** | Unauthorised access to another person's data or programs is punishable by fine or up to 1.5 years in prison. | sec22-1 s.40 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Danish Criminal Code §263(1)** | Makes unauthorised access to another person's data or programs punishable by a fine or up to 1.5 years in prison, so only attack your assigned target. | sec22-1 s.40 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Data-link layer** | Layer 2; transmits frames between hosts on one physical link using MAC addresses and CRC checksums. | netsec s.30 | §25.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **db_nmap** | Metasploit command that runs nmap (e.g. -v -sV version scan) and stores the discovered hosts/services in the Metasploit database. | sec22-2 s.9 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **DDoS** | Denial of service launched from many machines at once. | netsec s.65 | §34.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **decisional Diffie-Hellman (DDH) problem** | Given gˣ, gʸ it is hard to distinguish gˣʸ from a random group element z. | asym s.15 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Defence in depth** | Layering multiple independent defences so an attacker must breach all of them. | intro26 s.53 | §1.5 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Defend phase** | Install the vulnerable note-taking service, harden the service and server, include at least two backdoors/vulnerabilities, and hand in a system report by 10 November. | sec22-1 s.37 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Defense Evasion** | ATT&CK tactic: avoiding detection, e.g. T1562.008 Disable or Modify Cloud Logs, T1036 Masquerading. | fw26 s.30 | §38.3 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Defense in depth** | Layer several independent defenses so that an attacker must breach all of them. | - | §1.5 | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Denial of Service (DoS)** | An attack that makes a service unavailable to legitimate users. | intro26 s.42 | §34.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Denial of Service (DoS)** | Attack making a system unavailable by consuming bandwidth, system or application resources. | netsec s.58-60 | §34.1 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Denylist (blacklist)** | Default-allow: everything is permitted except explicitly forbidden items; not fail-safe. | intro26 s.51 | §35.2 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Detect if you can't prevent** | If an attack cannot be prevented, at least detect it and be able to respond and recover. | - | §1.4 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **DHCP** | Protocol giving a joining host its IP address, DNS server and gateway via discover/offer/request/acknowledge. | netsec s.38 | §27.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **DHCP spoofing** | Racing a forged DHCP offer to set the attacker as gateway or DNS server (MITM). | - | §27.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **DHCP starvation** | Flooding DHCP requests with fake MACs to exhaust the address pool so legitimate clients get none (local DoS). | netsec s.42,44 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Diamond Model of Intrusion Analysis** | Framework stating that an adversary deploys a capability over infrastructure against a victim; four core features linked by technical and socio-political axes. | fw26 s.5 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Diffie-Hellman key exchange** | Protocol where Alice sends gˣ, Bob sends gʸ and both compute the shared secret gˣʸ mod p from public messages. | asym s.14-15 | §10.3 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Diffusion** | Design principle that flipping one plaintext bit flips about half of the ciphertext bits (provided by ShiftRows/MixColumns). | lecture3 s.21, 30 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Digital certificate** | A CA's digital signature binding a public key to its owner's identity. | lecture4 s.13 | §13.3 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Digital forensics** | Examination of digital evidence, here related to cyberattacks: detection, root-cause analysis, evidence for attribution and law enforcement. | fw26 s.49-50 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **digital forensics** | Collecting, preserving and analysing digital evidence so that it is reliable and could hold up in a legal or disciplinary process. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Digital investigation process** | Collection (protect, acquire, ensure) then interpretation (recover, navigate, identify/extract, analyse) then report. | fw26 s.69-73 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **digital signature** | Asymmetric scheme (KeyGen, Sign, Verify) giving integrity and authenticity but no secrecy. | asym s.19 | §12.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Disable unnecessary services** | Turning off every network service that isn't needed, because code you don't run can't hurt you. | sec22-2 s.26-27 | §35.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Discovery** | ATT&CK tactic: learning the target environment, e.g. T1087.004 Account Discovery: Cloud Account. | fw26 s.32 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **discrete logarithm (DL) problem** | Given g and gˣ mod p, finding x is believed to be hard. | asym s.15 | §10.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Discretionary Access Control (DAC)** | Model where the owner of a resource decides and can pass on permissions (e.g. Unix chmod/chown). | aac24 s.32 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Distributed DoS (DDoS)** | A DoS attack launched from many machines at once, e.g. a botnet. | intro26 s.42 | §34.4 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **DNS** | Application-layer service, normally over UDP, that resolves domain names to IP addresses. | netsec s.55 | §32.1 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **DNS spoofing / cache poisoning** | Getting a resolver to accept and cache forged name-to-IP records, e.g. by racing replies or high TTL. | - | §32.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Dolev-Yao model** | Adversary with complete control of the network who can intercept, replay, transform, insert and delete messages but cannot guess secrets. | netsec s.18-19 | §25.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Domain Validated (DV) certificate** | A cheap, automated certificate where the CA only checks control of the domain, with no legal entity bound. | lecture4 s.18 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Downgrade attack** | Forcing peers to negotiate an older or weaker protocol version or cipher, e.g. POODLE or FREAK. | lecture4 s.58 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **DRM** | Digital rights management; a hard case for open design because the adversary owns the device (Sony rootkit 2005). | intro26 s.48 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Dynamic port forwarding** | ssh -D <Lport> creates a SOCKS proxy through the jump host; tools are routed through it with proxychains. | sec22-2 s.30 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |

## E

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Eavesdropping** | A passive attack in which the adversary reads communication, violating confidentiality. | intro26 s.40 | §5.4 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **ECB mode** | Electronic Codebook: each block encrypted independently, C_i = E_K(M_i); deterministic and leaks equal blocks. | - | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Economy of mechanism** | Keep the design as simple as possible, because complex designs yield complex failure analysis. | intro26 s.47 | §1.12 (KISS) | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **EDR (endpoint detection and response)** | Integrated solution that monitors endpoints, detects threats and supports response. | fw26 s.59 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **ElGamal encryption** | Public-key encryption from DH: public key gˣ, ciphertext (gʸ, gˣʸ·m mod p), decryption divides by (gʸ)ˣ. | asym s.17-18 | §11.4 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **ElGamal signature** | Signature scheme in the ElGamal paper: signature (r,s) with r = gᵏ and gᵐ = yʳ·rˢ mod p. | - | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **elliptic-curve Diffie-Hellman (ECDH)** | DH in an elliptic-curve group: A = a·G, B = b·G, shared S = ab·G; smaller keys for equal security. | asym s.16 | §10.4 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **elliptic-curve group** | Group of points on an elliptic curve (e.g. secp256k1 y² = x³+7 mod p) used for ECC with short keys. | asym s.5 | §10.4 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Encapsulation (headers)** | Each layer prepends its own header to the message from the layer above and strips it on receipt. | netsec s.21 | §25.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Encoder** | Metasploit component that transforms a payload (e.g. to avoid bad characters or signature detection). | sec22-2 s.8 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Encrypt-then-MAC** | Encrypt the message, then MAC the ciphertext; preferred because it gives ciphertext integrity. | lecture3 s.50 | §8.7 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Environment attributes** | ABAC context attributes such as time, location or network (e.g. Intranet, Danmark). | aac24 s.45 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **ephemeral key** | A key used for a limited series of operations and discarded afterwards, e.g. a fresh DH secret. | asym s.18 | §10 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Ethernet frame (802.3)** | Layer-2 unit with preamble, destination and source MAC, payload up to 1500 bytes and a 32-bit CRC FCS. | netsec s.31 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Euler's theorem** | If gcd(x,n)=1 then x^φ(n) ≡ 1 mod n. | - | §12.3 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **evidence hashing** | Computing a cryptographic hash of the evidence/image at acquisition and later, to prove its integrity. | - | §7.2 | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **execute bit** | The x permission; on a file it allows running it directly, on a directory it allows traversing (searching) it. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Execution** | ATT&CK tactic: running attacker-controlled code, e.g. T1204.002 User Execution: Malicious File. | fw26 s.27 | §38.1 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Exfiltration** | ATT&CK tactic: moving stolen data out, e.g. T1567.002 Exfiltration to Cloud Storage, T1041 over C2 channel. | fw26 s.36 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **existential unforgeability** | Signature security: an adversary with a signing oracle cannot forge a valid signature on any new message. | - | §12.5 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Exploit** | The code or technique that takes advantage of a vulnerability to deliver an attack. | sec22-1 s.15 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Exploit (Metasploit)** | Module that triggers a specific vulnerability in a target in order to run a payload. | sec22-2 s.8-10 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Extended Validation (EV) certificate** | A manually vetted, more expensive certificate that binds a verified legal entity. | lecture4 s.18 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |

## F

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Fail-safe default / default deny** | Everything not explicitly permitted is denied. | aac24 s.39 | §1.10 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Fail-safe defaults** | The system should start in, and on failure return to, a secure state, e.g. default-deny. | intro26 s.51 | §1.10 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **False positive / false negative** | Alert without an attack (causes alert fatigue, cry-wolf effect) vs. attack that goes undetected. | fw26 s.76 | §36.5 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Fermat's little theorem** | For prime p and a not divisible by p, a^(p−1) ≡ 1 mod p; slides use it to argue g^q = 1. | asym s.10 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **file carving** | Recovering files from raw data (e.g. unallocated space) by looking for file headers and footers instead of file-system metadata. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **final project** | Mandatory group project that must be submitted and approved before the exam. | intro26 s.8-9 | - | [L13 Mini-project presentations](lectures/130-mini-project-presentations/INDEX.md) |
| **Fingerprint minutiae** | Distinguishing fingerprint features used for matching: ridge endings and ridge bifurcations. | aac24 s.23 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Finished message** | A handshake message carrying a MAC/hash of the whole transcript so tampering is detected. | lecture4 s.55-56 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Forensic data sources** | Network, email, host, mobile, cloud, cyber-physical and online sources of evidence, each with typical artifacts and challenges. | fw26 s.52-58 | §36.2-36.4 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **forensic image** | A bit-for-bit copy of a storage medium, including unallocated and slack space; analysis is done on the image, not the original. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Forensic image / integrity check** | Bit-level copy of storage or memory whose integrity is shown by comparing hash values of original and copy. | fw26 s.70 | §7.2 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Forward secrecy** | The property that stealing a long-term private key later does not expose past session keys, as with (EC)DHE but not RSA key transport. | - | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Frequency analysis** | Breaking substitution ciphers by matching ciphertext symbol frequencies to language letter frequencies. | lecture3 s.15 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |

## G

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **generator** | An element g whose powers ⟨g⟩ = {g⁰, g¹, …} cover the whole group. | asym s.10-11 | §10.3 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **grep** | Searches text for lines matching a pattern; -c counts matching lines. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **group** | A set with a binary operation that is closed and associative, has an identity element, and gives every element an inverse. | asym s.6 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **group exponentiation** | Applying the group operation repeatedly to one element: aᵐ (multiplicative) or m·a (additive); computed efficiently by repeated squaring. | asym s.7 | §10.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Guessing attack** | Trying many candidate passwords against a login (online) or a stolen hash (offline). | aac24 s.8 | §14.4 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |

## H

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Handshake protocol** | The TLS sub-protocol that negotiates the cipher suite, authenticates the server and establishes the master secret before any data is sent. | lecture4 s.52-57 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Hardening** | Reducing a server's attack surface: close services, restrict SSH/sudo, audit (e.g. Lynis), keep backups. | sec22-1 s.37-38 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Hardening** | The process of reducing a system's surface of vulnerability (minimum exposure); it requires knowing exactly what the system is for. | sec22-2 s.24 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Hardening** | Process of reducing a system's surface of vulnerability (minimum exposure); it requires knowing exactly what the system is for. | sec22-2 s.23-24 | §35.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Hash function** | Function mapping arbitrary-length input to a fixed-size digest. | lecture3 s.38 | §7.1 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **hash-then-sign** | Sign the hash H(M) instead of M; verifier recomputes H(M) and checks it against the signature. | asym s.22 | §12.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Heartbeat protocol** | TLS keep-alive sub-protocol that checks the peer is alive during idle periods. | lecture4 s.50 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Heartbleed** | Implementation bug in the Heartbeat protocol (OpenSSL) that over-reads and leaks server memory. | lecture4 s.50, 58 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **hidden file** | A file whose name starts with a dot; shown by ls only with -a. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **HMAC** | Hash-based MAC: H((K⊕opad) ‖ H((K⊕ipad) ‖ M)). | lecture3 s.46-47 | §8.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Honeypot** | Decoy system that lures attackers so data about their activity can be collected (victim-centered approach; D3FEND Deceive). | fw26 s.13 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Host-based firewall** | Firewall running on the server itself to filter its own traffic; one of the extra controls in NIST SP 800-123. | sec22-2 s.26 | §35 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **HTML sanitiser** | Maintained library that strips dangerous markup when rich HTML from users must be allowed. | sec22-1 s.35 | §22.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **HTTP** | HyperText Transfer Protocol: stateless, text-based request-reply protocol of the web. | sec22-1 s.10-12 | §18.2 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **HTTP GET** | Request to retrieve a resource; parameters go in the URL query string. | sec22-1 s.12 | §18.5 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **HTTP POST** | Request that sends data to a resource in the request body (e.g. login forms). | sec22-1 s.12, s.23 | §18.5 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **HttpOnly** | Cookie attribute preventing JavaScript from reading the cookie, limiting cookie theft via XSS. | sec22-1 s.35 | §20.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Hub** | Simple repeater that rebroadcasts every frame to all ports, enabling eavesdropping. | netsec s.25 | §26.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Human factors** | Security must account for people, who make mistakes, prefer convenience and can be socially engineered. | intro26 s.37-38, s.54 | §1.2 | [L1 Introduction](lectures/020-introduction/INDEX.md) |

## I

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Identification** | Presenting a claimed identity (e.g. a user ID) to the system, before it is verified. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **identity element** | The neutral element e with e◦g = g for all g (written 0 additively, 1 multiplicatively). | asym s.6-7 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Impact** | ATT&CK tactic: fulfilling the objective, e.g. T1657 Financial Theft, T1486 Data Encrypted for Impact. | fw26 s.37 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **In-path adversary (MITM)** | Attacker who can read, modify and block packets; a man-in-the-middle. | netsec s.17 | §25.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Incident response** | Process: triage, contain, analyse, remediate, recover, plus notifying stakeholders (possibly legally required, e.g. GDPR). | fw26 s.77 | §1.4 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **incident response** | The organised process of preparing for, detecting, containing, eradicating and recovering from a security incident, and then learning from it. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Indicator of compromise (IoC)** | Technical artifact or observable suggesting an attack is imminent, underway or has occurred (NIST), e.g. IP addresses, file hashes, commands. | fw26 s.51 | §36.10 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Information gathering** | Recon phase collecting data about the target (open ports, services, versions, public info). | sec22-1 s.16-18 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Infrastructure (Diamond)** | Structures the attacker uses to deliver capabilities: IP addresses, domains, accounts, devices. | fw26 s.11 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Ingress filtering (RFC 2827)** | ISP drops packets whose source IP could not legitimately come from that customer network, stopping spoofing near the source. | netsec s.70 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Inherence factor** | Something you are (or do), e.g. fingerprint, iris or typing dynamics. | aac24 s.20 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Initial Access** | ATT&CK tactic: getting a first foothold, e.g. T1566 Phishing (.001 attachment, .002 link). | fw26 s.26 | §1.2 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Initial access** | Pentest phase where the attacker first gets a foothold, e.g. via injection or XSS. | sec22-1 s.19, s.36 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Initial access vector** | The way an attacker first gets into a system; the top vector in 2025 was exploits of (public-facing) software. | intro26 s.28-30 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Initialization vector (IV)** | Fresh random/unique value per encryption so that equal plaintexts encrypt differently. | lecture3 s.32-33 | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Injection attack** | Attack where attacker-supplied data is interpreted as code by the server. | sec22-1 s.19 | §17.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Input sanitization / escaping** | Filtering or escaping dangerous characters in input; error-prone and weaker than structural defences. | sec22-1 s.22, s.29 | §17.4 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Integrity** | Preventing undetected unauthorised modification of data. | intro26 s.41 | §5.6 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Integrity** | Preventing unauthorised altering of information. | netsec s.5 | §5.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Integrity** | Property that adversaries cannot modify data without being detected. | lecture3 s.36 | §5.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Intermediate CA** | A CA certified by the Root CA (or another CA) that in turn certifies other CAs or end entities. | lecture4 s.16 | §13.5 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **interpreter** | A program (e.g. sh, python) that reads and executes a script; running sh script needs only read permission. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Intrusion detection system (IDS)** | System that monitors network or host activity for attacks; anti-virus is a host-based example. | sec22-2 s.26 | §36.1-36.3 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Intrusion detection system (NIDS/HIDS)** | System detecting attacks during or shortly after execution, deployed on the network (NIDS) or on hosts (HIDS). | fw26 s.75 | §36.1-36.3 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **inverse element** | For g, the element h with h◦g = e (written −g additively, g⁻¹ multiplicatively). | asym s.6-7 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **IP (IPv4)** | Layer-3 best-effort protocol routing packets between networks using 32-bit IP addresses. | netsec s.37 | §25.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **IP fragmentation attack** | Remote DoS abusing malformed or overlapping IP fragments to exhaust or crash the target. | netsec s.45 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **IP spoofing** | Forging the source IP address of packets, used to abuse IP-based trust or hide DoS sources; replies go to the spoofed host (blind). | netsec s.42-43,62 | §25.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **IV reuse** | Repeating an IV makes encryption deterministic; in CBC leaks common prefixes, in CTR equals OTP key reuse. | - | §6.9 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |

## K

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Kali Linux** | A Linux distribution packed with security/pentest tools, used in the course labs. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Kali Linux** | Penetration-testing Linux distribution that ships Metasploit, nmap and similar tools. | sec22-2 s.28, s.30 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Kali Linux** | A Linux distribution for security testing; the course VM where students run the forensics tools. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Kerckhoffs' principle** | A cryptosystem should stay secure even if everything except the key is public. | intro26 s.48 | §1.9, §5.8 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Kerckhoffs' principle** | A cryptosystem must stay secure even if everything except the key (including the algorithm) is public. | quiz Q2 | §5.8 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Kernel exploit** | Exploit of a bug in the OS kernel that runs attacker code in kernel mode, giving full privileges. | sec22-2 s.14, s.19 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Kernel mode vs user mode** | Processor privilege levels; a NULL-dereference exploit only escalates privileges if the dereference happens in kernel mode. | sec22-2 s.19 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Key commitment** | AEAD property that a ciphertext can only be decrypted validly under one key. | - | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **key distribution problem** | Symmetric crypto needs a pre-shared key per pair of agents and a secure way to share it over an insecure network. | asym s.13 | §11.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **key lengths / security levels** | 256-bit ECC ≈ 2048-3072-bit RSA/DH ≈ 128-bit symmetric security. | asym s.16 | §10.5 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Key reuse (two-time pad)** | Reusing an OTP/CTR keystream gives c ⊕ c' = m ⊕ m', leaking plaintext information. | lecture3 s.18 | §6.3 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Key space** | The set of all possible keys; its size bounds the cost of brute force (Caesar 26, substitution 26!). | lecture3 s.11-14 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **KeyGen** | Algorithm that generates a random secret key k. | lecture3 s.5 | §6.3 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **KeyGen** | Randomized algorithm that outputs a matching (private, public) key pair. | asym s.19 | §12.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Knowledge factor** | Something you know, e.g. password, PIN or key. | aac24 s.6 | §14.1 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |

## L

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Lateral Movement** | ATT&CK tactic: moving through the environment to reach relevant assets, e.g. T1534 Internal Spearphishing. | fw26 s.33 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Leap-of-faith (TOFU)** | Trust On First Use: accept a key the first time and detect if it later changes, as in SSH. | - | §13.8 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **least privilege** | Giving a program or user only the privileges it needs, so a compromise does less damage. | - | §1.6 | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Least privilege** | Every component should operate with the smallest set of privileges necessary for its task. | intro26 s.50 | §1.6 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Least privilege** | Give each subject only the privileges it needs to do its job. | aac24 s.43 | §1.6 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Least privilege** | Give processes/users only the rights they need, e.g. restrict file execution to limit damage after initial access. | sec22-1 s.36 | §1.6 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Least privilege** | Give each user or program only the permissions it needs, e.g. restrict sudo and file execution. | sec22-1 s.36 | §1.6 | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Least privilege** | Give each program or user only the privileges it needs, which limits the damage when it is compromised. | sec22-2 s.13-14 | §1.6 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **logging** | Recording events on servers and hosts; it is not real-time, but it is a key source of evidence after an incident. | - | §36.4 | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **Loop / arch / whorl** | The three basic fingerprint patterns (about 60% / 5% / 35%). | aac24 s.22 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **ls** | Lists directory contents; -l long format with permissions, -a hidden files, -h human-readable sizes, -t sort by time. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Lynis** | Open-source security auditing tool for hardening Linux systems. | sec22-1 s.38 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Lynis** | Security auditing tool for Unix/Linux used as a first step to find hardening weaknesses on the project server. | sec22-1 s.38 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |

## M

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **MAC** | Message Authentication Code: keyed tag = mac(m,k) verified by ver(tag,m,k), giving integrity and authenticity but no confidentiality. | lecture3 s.44-45 | §8.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **MAC address** | 48-bit layer-2 hardware address, e.g. ca:fe:f0:0d:be:ef; ff:ff:ff:ff:ff:ff is broadcast. | netsec s.30 | §25.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **MAC flooding** | Sending frames with many fake source MACs so the switch table overflows and the switch broadcasts all frames. | netsec s.34-35 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **MAC spoofing** | Sending frames with a forged source MAC address. | netsec s.33 | §26.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **MAC times** | File timestamps for Modified, Accessed and Changed/Created, used to build a timeline of events. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **MAC-then-Encrypt** | MAC the plaintext then encrypt message and tag; vulnerable to padding-oracle/side-channel attacks. | lecture3 s.50 | §8.7 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **MAC-then-encrypt** | Composition used in the TLS 1.2 record (MAC computed on plaintext, then everything encrypted), which is prone to padding-oracle attacks. | lecture4 s.43 | §8.7 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Malleability** | Ability to change a ciphertext so the plaintext changes predictably without detection (e.g. CBC bit flipping). | lecture3 s.34 | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **malware** | Malicious software such as viruses and worms, which a suspicious USB stick may carry. | - | §38.1 | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **man** | Command that shows the manual page for a program, e.g. man chmod. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Man-in-the-middle** | An active attacker who sits between two parties and can read and modify their communication. | intro26 s.40 | §13.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Man-in-the-middle (MITM)** | An active attacker who sits between two parties and substitutes their own public keys so both sides talk through them. | lecture4 s.7-12 | §13.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **man-in-the-middle attack on DH** | Active attacker replaces gᵃ and gᵇ with gᵐ, sharing one key with each party; possible because DH messages are unauthenticated. | - | §10.6 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Mandatory Access Control (MAC)** | Model where the system enforces label/clearance rules that users cannot override; default deny. | aac24 s.39 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **mandatory activities** | Course prerequisites for the exam: approved mid-course mini-project, approved final project, and active participation in the conclusion workshop. | intro26 s.8 | - | [L13 Mini-project presentations](lectures/130-mini-project-presentations/INDEX.md) |
| **Mandatory Hand-in 2** | The pentest hand-in discussed in the Lecture 10 workshop and presumably among the projects presented in this session. | - | - | [L13 Mini-project presentations](lectures/130-mini-project-presentations/INDEX.md) |
| **Mandatory Hand-in 2 / Final Mini Project** | Group project (4-5 people) where you harden a vulnerable note-taking server with at least two planted backdoors (Defend), then attack and review an opponent group's server (Attack). | sec22-1 s.37-39 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Masquerading** | Pretending to be another party (spoofing identity), an attack on integrity/authenticity. | intro26 s.41 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Master secret** | A key derived from the pre-master secret and both nonces, e.g. Kab = H(Kpms\|'master secret'\|Na\|Nb). | lecture4 s.52, 55-56 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Message tampering** | Modifying a message in transit, e.g. Phelippes adding a forged postscript to the Babington letter in 1586. | intro26 s.41 | §5.4 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Metasploit** | Popular penetration-testing framework built from exploits, payloads, options and encoders. | sec22-2 s.8 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **mini-project** | Mandatory course project (crypto, defense+offense); one individual mid-course mini-project must be submitted and approved. | intro26 s.7-9 | - | [L13 Mini-project presentations](lectures/130-mini-project-presentations/INDEX.md) |
| **Minimum exposure** | Minimise the attack surface: turn off unneeded interfaces and limit information and the window of opportunity. | intro26 s.49 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Minimum exposure** | Hardening principle: expose only the services strictly needed. | sec22-2 s.24 | §35.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Misconfigured services** | Privilege escalation via badly configured sudo rules, cron.d jobs or services running as root. | sec22-2 s.14 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **MITRE ATT&CK** | Globally accessible knowledge base of adversary tactics and techniques based on real-world observations (Enterprise, Mobile, ICS matrices). | fw26 s.22 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **MixColumns** | AES step mixing the 4 bytes of each column by a fixed matrix over GF(2^8); omitted in the last round. | lecture3 s.28 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **mkdir** | Creates directories; -p creates nested parent directories in one go. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **mmap of page 0** | Mapping memory at address 0 so that a NULL dereference reads attacker-controlled data (e.g. a pointer to the payload) instead of faulting. | sec22-2 s.16-17 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Mode of operation** | Method for using a block cipher to encrypt messages longer than one block. | lecture3 s.32 | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Mono-alphabetic substitution** | Cipher that replaces each letter by its image under a fixed random permutation of the alphabet (26! keys). | lecture3 s.13-15 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **msfdb init** | Initialises the PostgreSQL-backed Metasploit database (after service postgresql start). | sec22-2 s.9 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **MTU / fragmentation** | Maximum transmission unit of a link; larger IPv4 packets are split into fragments. | netsec s.38 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Multi-factor authentication (MFA)** | Authentication combining factors from different categories; two items of the same category do not count. | aac24 s.24 | §14.3 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Mutually exclusive roles** | A user may hold only one of a set of roles (static or per session), enforcing separation of duty. | - | §1.7 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |

## N

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **nano** | A simple command-line text editor. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **nc (netcat)** | Tool for opening raw TCP/UDP connections, used for banner grabbing and manual service probing. | sec22-1 s.16 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Netcat (nc)** | Network utility that reads/writes TCP/UDP connections; -l listens, -p sets the port, -e executes a program (e.g. /bin/sh) on connect. | sec22-2 s.7 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **NIST SP 800-123** | NIST guide to server security: patch the OS, remove unnecessary services, configure users and permissions, configure resource controls, add security controls (AV, host firewall, IDS), and test. | sec22-2 s.26 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **NIST SP 800-123** | NIST server-hardening guide: patch the OS, remove unnecessary services, configure users/groups/permissions, configure resource controls, add security controls (AV, host firewall, IDS), test. | sec22-2 s.26 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **nmap** | Network scanner that discovers hosts, open ports, service versions (-sV) and OS (-O). | sec22-1 s.16-17 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **No perfect security** | The defender must stop all attacks while the attacker needs only one, so security is measured in the resources required of the adversary. | intro26 s.45 | §1.3 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **No single point of failure** | Build redundant security mechanisms so that one failure does not break security. | intro26 s.53 | §1.5 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Non-repudiation** | Inability of a party to deny having performed an action or sent a message, typically achieved with digital signatures. | intro26 s.44 | §12.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **non-repudiation** | The signer cannot later deny having signed, making signatures legally binding like handwritten ones; MACs do not provide it. | asym s.21 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Nonce** | Number used once; per-message unique value (CTR's IV, AEAD input n). | lecture3 s.35 | §6.6 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Nonce** | A random number used only once, to guarantee freshness and prevent replay. | lecture4 s.4 | §31.2 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Nonce misuse resistance** | AEAD property keeping security even when nonces are repeated (e.g. AES-GCM-SIV). | - | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Null pointer dereference** | Using a pointer whose value is NULL as if it pointed to valid memory; normally a fault because page 0 is unmapped. | sec22-2 s.15-16 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |

## O

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **OAEP** | Randomized RSA padding that makes RSA encryption non-deterministic (IND-CPA). | - | §11.3 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **OCSP** | Online Certificate Status Protocol: the client asks the CA per certificate whether it is revoked, which raises availability and privacy issues. | lecture4 s.28-29 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **OCSP stapling** | The server attaches a recent, time-stamped, CA-signed OCSP response to its handshake so the client need not contact the CA. | lecture4 s.30 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **octal permissions** | Numeric permission notation with r=4, w=2, x=1 per class, e.g. 644 = rw-r--r--. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Off-path adversary** | Attacker who can neither read nor modify packets on a connection but can still send spoofed packets. | - | §25.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Omission failure** | Channel failure where messages are dropped or lost. | netsec s.15 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **On-path adversary** | Attacker who can read but not modify or block packets, so must race legitimate replies. | - | §25.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **One-time pad (Vernam cipher)** | Encryption c = m ⊕ k with a uniformly random key as long as the message, used only once. | lecture3 s.16-18 | §6.3 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **one-way function** | A function that is easy to compute but practically impossible to invert. | asym s.15 | §10.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Open design** | The security of a system should not depend on the secrecy of its protection mechanisms. | intro26 s.48 | §1.9 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **OR 1=1** | SQLi trick making a WHERE clause always true so the query returns rows (login bypass). | sec22-1 s.24-26 | §17.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **order of a group** | The number of elements in a finite group. | asym s.6 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Order of volatility** | Consideration of how fast data changes (live connections, RAM vs. disk) when deciding what to collect first. | fw26 s.70 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **OSI model** | Seven-layer reference model (physical, data link, network, transport, session, presentation, application). | netsec s.20 | §25.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **output redirection** | The > (overwrite) and >> (append) operators, writing a program's output to a file. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **OWASP Top-10** | OWASP's list of the ten most critical web application security risks (assigned reading). | - | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |

## P

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Padding (PKCS#7)** | Filling the last block to a full block length with N bytes of value N so it can be removed unambiguously. | lecture3 s.22 | §6.8 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Parameterized SQL / prepared statement** | Query compiled first with ? placeholders and user input bound afterwards, so input can never become SQL code. | sec22-1 s.29 | §17.5 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **passive vs active adversary** | Eve only eavesdrops (DH is secure); Mallory can tamper (unauthenticated DH is broken). | - | §10.6 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Passkey (WebAuthn/FIDO2)** | Public-key credential: the authenticator, unlocked locally by PIN/biometric, signs a server challenge; the server stores only the public key. | aac24 s.17 | §12.1 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Password hashing** | Storing H(password) instead of the password so a leaked database does not reveal passwords directly. | lecture3 s.40-42 | §14.7 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Password hashing** | Storing a salted slow hash of the password instead of the password itself. | aac24 s.14 | §14.8 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Password wallet** | Password manager storing many strong random passwords behind one master password. | aac24 s.14 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Payload** | The part of an attack that performs the attacker's goal once the exploit succeeds (e.g. a script or shell command). | sec22-1 s.15 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Payload** | Code delivered and run on the target after a successful exploit, e.g. a bind or reverse shell. | sec22-2 s.8, s.10 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Penetration testing** | Authorised simulated attack on a system to find and demonstrate exploitable vulnerabilities. | sec22-1 s.1-6 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Pentest phases** | Target acquisition, information gathering, initial access, violate integrity/confidentiality, privilege escalation, maintain access, covering tracks/reporting. | sec22-1 s.6 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Pentest project workshop** | Lecture 10 (03/11), a session with no slides where groups discuss approaches to Mandatory Hand-in 2 (the pentest mini project) with the lecturer and TAs. | - | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Perfect secrecy** | Ciphertext reveals nothing about the plaintext since every plaintext is reachable by some key (information-theoretic security). | lecture3 s.18 | §6.3 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **permission bits** | Nine r/w/x flags for owner, group and other that control access to a Unix file or directory. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Persistence** | ATT&CK tactic: maintaining the foothold, e.g. T1078.004 Valid Accounts: Cloud Accounts. | fw26 s.28 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Persistence** | Keeping access across reboots, e.g. with a permanent backdoor; a motivation for getting root. | sec22-2 s.14 | §3.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Phishing** | Tricking a victim into revealing credentials or personal information, e.g. via a fake website, email or voice call. | intro26 s.28-30 | ch.23 (23.3), §14.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Physical layer** | Layer 1; transmits raw bits over a physical link, usually broadcast and with no guarantees. | netsec s.25 | §25.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Ping flood** | Sending ICMP echo requests at maximum rate and size (ping -f -s 65507) to overwhelm a target. | netsec s.45,61 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **pipe** | The \| operator, sending one program's standard output to the next program's standard input. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Pivoting** | Using knowledge about one Diamond vertex (or IoC) to discover information about the other vertices. | fw26 s.12; s.71 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Policy inconsistency** | Contradiction where a policy both permits and forbids the same action: can(x) AND cannot(x). | aac24 s.29 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Port** | 16-bit number identifying a process/service on a host; ports below 1024 are reserved. | netsec s.48 | §30.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Port scanning** | Probing a host's ports to find running network services to attack (e.g. nmap, ZMap). | sec22-2 s.25 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Possession factor** | Something you have, e.g. smartcard or hardware token. | aac24 s.6 | §14.10 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Post-exploitation** | Activities after gaining access, such as privilege escalation, persistence and data collection (step 7 of the Metasploit strategy). | sec22-2 s.8 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Pre-image resistance (one-way)** | Given h = H(m) it is infeasible to find any m with H(m) = h. | lecture3 s.39 | §7.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Pre-master secret** | A random secret sent encrypted under the server's public key (or produced by DH), from which session keys are derived. | lecture4 s.55 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **presentation schedule** | Timetable allocating project presentations across the lecture and exercise sessions on 24/11 (TBD in the course material). | - | - | [L13 Mini-project presentations](lectures/130-mini-project-presentations/INDEX.md) |
| **Privacy** | Protecting individuals' control over information about themselves. | intro26 s.44 | §39.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **private key** | The secret key used to decrypt or sign; must be hard to derive from the public key. | asym s.16 | §11.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Privilege Escalation** | ATT&CK tactic: gaining higher privileges, e.g. T1098.003 Additional Cloud Roles exploiting least-privilege violations. | fw26 s.29 | §1.6 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Privilege escalation** | Gaining higher rights (e.g. root) after initial access; covered in Pentesting II. | sec22-1 s.5-6 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Privilege escalation** | Raising an attacker's privileges from an unprivileged account (e.g. www-data) to root, via kernel exploits, root services or misconfigurations; it needs a local foothold. | sec22-2 s.12-14 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **privileged port** | A port below 1024 that only a root process can listen on. | - | §30.2 | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Privileged program with user-chosen filename** | Program running with extra privileges (e.g. setuid root) that writes to a path the user chooses, letting the user overwrite protected files. | sec22-2 s.21 | §1.8 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Procedure (ATT&CK)** | Concrete implementation of a technique by a specific actor or tool. | fw26 s.23 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Promiscuous mode** | NIC mode that receives all frames, not just those addressed to it (packet sniffing). | - | §26.2 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Protection domain** | Set of objects with access rights to them; a row of the ACM, possibly narrower than a user's full rights. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Protocol narration** | The intended single trace of message exchanges of a cryptographic protocol, written in Alice-Bob style. | lecture4 s.4-5 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Proxychains** | Tool that forces a program's TCP connections through a configured SOCKS/HTTP proxy (e.g. proxychains -q msfconsole). | sec22-2 s.30 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Pseudorandom permutation (PRP)** | Permutation family that cannot be efficiently distinguished from a truly random permutation without the key. | lecture3 s.19, 30 | §6.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Psychological acceptability** | Security mechanisms must be usable, or users will circumvent them. | intro26 s.54 | §1.2 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **public key** | The key that is published and used to encrypt or verify signatures. | asym s.16 | §11.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **public key distribution** | Problem of obtaining an authentic (integrity-protected) copy of someone's public key. | - | §11.5 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Public-Key Infrastructure (PKI)** | The system of CAs, certificates, policies and revocation used to distribute authentic public keys. | lecture4 s.15-16 | §13.4 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **pwd** | Prints the current working directory. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |

## R

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Random initial sequence number** | Unpredictable ISN that forces off-path attackers to guess 32 bits to inject packets. | - | §30.7 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Rate limiting** | Limiting the number of failed login attempts to slow online guessing; ineffective against untargeted attacks. | aac24 s.14 | §14.5 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **RBAC constraints (RBAC2)** | Restrictions on role assignment: mutually exclusive roles, cardinality and prerequisite roles. | - | §1.7 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Reconnaissance** | ATT&CK tactic: gathering information to plan the attack, e.g. T1589.003 Employee Names. | fw26 s.24 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Record protocol** | The TLS layer that fragments, (compresses,) MACs and encrypts application data, adding a header. | lecture4 s.43-44 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Reference monitor** | A single, unbypassable point through which all access requests pass and are checked. | - | §1.8 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Reference monitor** | Mechanism mediating every access to objects; must be unbypassable, tamper-resistant and verifiable. | aac24 s.4 | §35.5 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Reflected XSS** | Server echoes attacker input from the request (e.g. search query) back into the response page. | - | §22.2 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Reflection (DNS reflection)** | Bouncing replies off third-party servers like open DNS resolvers onto a victim by spoofing its address. | netsec s.67,69 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **relative path** | A path interpreted from the current directory, e.g. ./semester or ../answers. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Relying party** | Entity that uses the verifier's authenticated assertion to make access decisions (NIST model). | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Replay attack** | Re-sending a previously captured valid message to repeat its effect. | intro26 s.41 | §5.9 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Replay attack** | Re-sending a previously captured valid (encrypted/authenticated) message; not prevented by AEAD alone. | lecture3 s.49 | §5.9 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **replay attack** | Resending a valid authenticated message; neither MACs nor signatures detect it without timestamps/nonces. | - | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Replay attack** | Re-sending recorded messages. TLS prevents it with fresh nonces (RB/RS) and record counters. | - | §31.2 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Resource Development** | ATT&CK tactic: acquiring resources such as compromised domains (T1584.001). | fw26 s.25 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Reverse shell** | Shell where the attacker listens and the victim machine initiates the connection back, which gets past inbound firewall/NAT filtering. | sec22-2 s.6 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Review report** | The structured finding format for the attack phase: expected behaviour, test, observation, impact, proposed correction, retest. | sec22-1 s.39 | - | [L10 Pentest workshop](lectures/110-pentest-project-workshop/INDEX.md) |
| **Revocation** | Invalidating a certificate before expiry, e.g. after key compromise or erroneous issue. | lecture4 s.26-31 | §13.6 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Rogue root CA** | An attacker-installed root certificate that makes any attacker site appear valid (padlock shown). | lecture4 s.17 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Role explosion** | RBAC problem where many attribute combinations need many roles; ABAC avoids it. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Role hierarchy (RBAC1)** | Roles inherit the permissions of junior roles. | aac24 s.43 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Role-Based Access Control (RBAC)** | Model where permissions are assigned to roles and users get permissions by being assigned roles. | aac24 s.43 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **root** | The Unix superuser account with unrestricted privileges; running services as root violates least privilege. | - | §1.6, §3.1 | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Root CA (RCA)** | The top CA whose self-signed public key is pre-installed in browsers/OSes and anchors all chains. | lecture4 s.16-17 | §13.4 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Round key / key schedule** | Expansion of the AES key into round keys K0..K10 (44 32-bit words for AES-128). | lecture3 s.24-25, 29 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Round trip time (RTT)** | One request-response exchange. The TLS 1.2 handshake needs 2 RTT, TLS 1.3 needs 1 and resumption needs 0. | lecture4 s.52 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **RSA** | Public-key scheme whose security relies on the hardness of factoring n = pq; typical key 2048-3072 bits. | asym s.16 | §11.3 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **RSA signature** | Sign(M) = H(M)ᵈ mod n; verify by checking H(M) = Sᵉ mod n (e = 3 in the book). | - | §12.4 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Rule-based detection** | Detection from concrete specifications: known malicious indicators, known malicious behaviour, or deviations from accepted behaviour. | fw26 s.76 | §36.7, §36.9, §36.10 | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |

## S

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **S-box (SubBytes)** | Nonlinear, bijective byte-substitution lookup table applied to every state byte; gives confusion. | lecture3 s.26 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Salt** | Random per-user value stored with the hash, H(password\|salt), making precomputation and amortised guessing impractical. | lecture3 s.43 | §14.8 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Salt** | Random per-user value hashed with the password to defeat precomputed and amortized guessing. | - | §14.8 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Same-origin policy** | Browser rule isolating content of different origins (protocol, domain, port); XSS bypasses it by running in the victim origin. | - | §19.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **SAMSIK threat assessment** | The Danish Resilience Agency's 2025 rating: espionage and crime VERY HIGH, activism HIGH, destructive MEDIUM, terrorism NONE. | intro26 s.32 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **search (Metasploit)** | Finds exploit modules by MS bulletin ID, cve:YYYY-NNNN or name:. | sec22-2 s.9 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Second pre-image resistance** | Given m1 it is infeasible to find m2 ≠ m1 with H(m1) = H(m2). | lecture3 s.39 | §7.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Security assumption** | Something taken to be true for the system to be secure; each assumption is a potential vulnerability. | intro26 s.33-38 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Security goals** | The properties a system should guarantee, most basically confidentiality, integrity and availability. | intro26 s.39-44 | §5.6 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Security is economics** | The cost of a defence should be proportional to the expected cost of the attack; attackers go for the weakest link. | intro26 s.45 | §1.3 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Security label / clearance** | Classification of an object's sensitivity / a subject's level of trust, compared in MAC. | aac24 s.40 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Security policy** | Set of rules subject-modality-operation-resource stating what is permitted, forbidden or obligatory. | aac24 s.28 | §35.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Security through obscurity** | Relying on the secrecy of a design or code for security, which is brittle and discouraged. | intro26 s.48 | §1.9 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Self-signed certificate** | A certificate signed with its own key rather than by a trusted CA, so browsers reject it unless explicitly trusted. | lecture4 s.21 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **SELinux / AppArmor** | Linux MAC implementations whose policies users and applications cannot change. | aac24 s.39 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Separation of duties** | Splitting privilege so that no single party can perform a sensitive action alone. | intro26 s.53 | §1.7 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Sequence number** | 32-bit TCP counter indexing bytes of the sender's stream; ISN should be random. | netsec s.49 | §30.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Server breach** | Compromise of the server's password database, exposing stored credentials. | aac24 s.12 | §14.6 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Server XSS** | XSS where the vulnerability is in server code and the payload appears in the server's response page. | sec22-1 s.30-32 | §22.1-22.2 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **session key** | Symmetric key distributed via slow public-key crypto and then used to encrypt/MAC the actual data. | asym s.16 | §11.6 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Session token** | Random unguessable value stored in a cookie that identifies a logged-in user to the server. | sec22-1 s.32 | §20.4 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **SetUID / SetGID** | Unix bits making an executable run with the file owner's / group's effective ID; root SetUID programs are high-risk. | aac24 s.34 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **SHA-1 / SHA-2 / SHA-3** | Hash families: SHA-1 broken (2017), SHA-2 and SHA-3 currently considered secure. | lecture3 s.48 | §7.3 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Shannon's maxim** | The adversary knows the system. | intro26 s.48 | §1.9 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **shebang** | The first line #!/path/to/interpreter of a script, telling the kernel which interpreter runs the file when executed. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **shell** | A command-line program (e.g. bash, sh) that reads commands and runs programs. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Shellcode** | Injected machine code whose usual purpose is to spawn an interactive shell for the attacker. | sec22-2 s.6 | §3.2 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **ShiftRows** | AES step that cyclically shifts row i of the state left by i bytes (linear permutation). | lecture3 s.27 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **signature correctness** | ver(sign(m,sk),m,vk) = true for any matching key pair. | asym s.19 | §12.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **signature vs MAC** | Signatures are publicly verifiable and only the signer can sign; MACs use one shared key so either party could have produced the tag. | asym s.20-21 | §12 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **signing key** | The private key sk used to create signatures σ = sign(m,sk). | asym s.19 | §12.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **single quotes** | Bash quoting where everything is literal, needed to write strings containing ! such as #!/bin/sh. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Slashdot effect** | Legitimate traffic surge that overwhelms a site, showing DoS cannot be fully prevented. | netsec s.69 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Sniffing** | Eavesdropping on network traffic to capture credentials sent in clear. | aac24 s.11 | §14.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Snooping** | Observing a user entering a password, e.g. shoulder-surfing. | aac24 s.9 | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Socio-political relationship** | Adversary–victim relationship (enduring or fleeting) that determines how persistently the adversary will target the victim. | fw26 s.9 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **sock_sendpage()** | Kernel socket operation that was called without validating the function pointer, making CVE-2009-2692 possible. | sec22-2 s.19 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Spoofing** | Impersonating a legitimate login page or system to trick the user into revealing credentials (phishing). | aac24 s.10 | §14.1 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **SQL comment --** | Double dash starts a SQL comment, used to cut off the rest of the query (e.g. the password check). | sec22-1 s.24-27 | §17.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **SQL injection** | Attacker supplies SQL syntax in input that the web app concatenates into a query, changing its meaning. | sec22-1 s.23-29 | §17.2 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **SQL injection** | Code injection into a database query (e.g. '; SELECT * from USERS; --) that targets the server's database. | sec22-2 s.4 | §17.2-17.3 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **SSL** | Secure Socket Layer, Netscape's 1994 predecessor of TLS, now deprecated. | lecture4 s.35 | §31 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Stacked query (; DROP TABLE)** | Using ; to end the intended query and run another, e.g. Robert'); DROP TABLE students; -- (xkcd 327). | sec22-1 s.27-28 | §17.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **State adversary** | Nation-state or state-sponsored attackers with the largest resources, e.g. for espionage or sabotage (Stuxnet). | intro26 s.27, s.56 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Stateful packet filter** | Firewall that tracks open connections and forwards packets per access policy. | netsec s.69 | §35.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Stateless protocol** | Each request is independent; the server keeps no memory between requests, so apps use cookies/databases for state. | sec22-1 s.10, s.14 | §20 intro | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Static port forwarding** | ssh -N -L <Lport>:<host>:<Rport> forwards one local port through an SSH jump host to a fixed remote host:port. | sec22-2 s.30 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Static vs dynamic biometrics** | Stallings splits inherence into what you are (fingerprint, face) and what you do (voice, handwriting, typing rhythm). | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Sticky bit** | On a directory, only a file's owner may rename or delete files in it (used for /tmp). | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Stored XSS** | Malicious script stored persistently on the server (e.g. a comment) and served to every visitor. | sec22-1 s.31-32 | §22.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Stream cipher** | Cipher that XORs the plaintext with a pseudorandom keystream generated from the key. | - | §9.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Stuxnet** | State-made malware that sabotaged Iranian centrifuges by crossing an air gap, showing a technical boundary assumption failing. | intro26 s.35-36 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Sub-technique (ATT&CK)** | More specific version of a technique, identified as T####.###, e.g. T1566.002 Spearphishing Link. | fw26 s.23 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Subject / object / access right** | Active entity (user, process) / protected resource (file, memory) / operation allowed (read, write, execute, ...). | aac24 s.28 | §35.2 | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Superuser (root)** | Unix user ID exempt from normal file access control checks. | - | - | [L7 Authentication & access control](lectures/080-authentication-and-access-control/INDEX.md) |
| **Surface of vulnerability (attack surface)** | The set of services, code and interfaces an attacker can reach; smaller means fewer exploitable bugs. | sec22-2 s.24 | §35.1 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |
| **Switch** | Layer-2 device that learns which MAC is on which port and forwards frames only there. | netsec s.30 | §26.5 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Symmetric encryption** | Encryption where the same secret key is used to encrypt and decrypt. | lecture3 s.7 | §5.5 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **SYN cookies** | Defence where the server encodes connection state in the SYN-ACK sequence number and allocates state only after the final ACK. | netsec s.70 | §34.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **SYN flood / SYN spoofing** | Sending many (spoofed) SYNs and never completing the handshake so server connection state/buffers fill up. | netsec s.53,64 | §34.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |

## T

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Tactic (ATT&CK)** | The adversary's goal, the reason for performing an action; Enterprise has 14, unordered. | fw26 s.23 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Tag** | The output of a MAC (or AEAD) sent with the message for verification. | lecture3 s.35, 45 | §8.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Target acquisition** | First pentest phase: choosing and identifying the system(s) in scope to attack. | sec22-1 s.6, s.16 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **TCP** | Connection-oriented, reliable, in-order byte-stream transport protocol using sequence and ACK numbers. | netsec s.47 | §30.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **TCP flags** | Header bits SYN, ACK, FIN, RST, PSH, URG (plus NS, CWR, ECE) signalling packet meaning. | netsec s.49 | §30.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **TCP RST injection** | Spoofing a TCP packet with RST set and a valid sequence number to abort a connection. | netsec s.52 | §30.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **TCP sequence prediction / session hijacking** | Guessing or sniffing sequence numbers to spoof packets into an existing TCP connection. | netsec s.51 | §30.6 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Technique (ATT&CK)** | How an adversary achieves a tactic, identified as T####. | fw26 s.23 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **terminal** | The text window/program in which a shell runs. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **textContent** | DOM API that inserts text without HTML parsing, avoiding DOM XSS (vs innerHTML/document.write). | sec22-1 s.35 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Threat model** | A model of who the attacker is, what they want and what resources and capabilities they have. | intro26 s.3, s.23 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Three-way handshake** | TCP setup: SYN, SYN-ACK, ACK exchanging initial sequence numbers. | netsec s.48 | §30.4 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Time-based token (TOTP)** | One-time login code computed as HMAC of a shared user secret and the current time; requires synchronised clocks. | lecture3 s.48 | - | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **Timeline analysis** | Ordering events from multiple sources by time to reconstruct how an attack unfolded. | fw26 s.40-42, s.65-67, s.72 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Timestamp** | A temporal mark in a protocol message, used to show freshness. | lecture4 s.4 | §31.2 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **TLS (Transport Layer Security)** | A protocol over TCP giving confidentiality, integrity and (in practice) authentication between two applications, the S in HTTPS. | lecture4 s.32-40 | §31 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **TLS 1.3** | The 2018 TLS version (RFC 8446) with a 1-RTT handshake, 0-RTT resumption, AEAD only and no RSA key transport. | lecture4 s.35, 44, 52, 57 | §31.1 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **TOCTTOU** | Time-of-check-to-time-of-use race, where state changes between the access check and its use; a failure of complete mediation. | - | §1.13 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **touch** | Creates an empty file or updates a file's modification time. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **trapdoor one-way function** | A one-way function that becomes easy to invert given a secret trapdoor (the private key). | - | §11.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Trust store** | The list of trusted root CA certificates shipped in a browser or OS. | lecture4 s.17 | §13.4 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Trusted Computing Base (TCB)** | The part of a system that must work correctly for the security goals to hold; it should be small, unbypassable, tamper-resistant and verifiable. | - | §1.12 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Trusted directory service** | An online service that maps names to public keys and must be trusted and always available. | lecture4 s.9 | §13.2 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Two-factor authentication** | Combining two different kinds of authenticator (e.g. password + phone) so that one compromised factor is not enough. | - | §14.3, §14.10 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Type 1 / Type 2 infrastructure** | Infrastructure owned or controlled by the adversary (Type 1) vs. an intermediary, possibly unknowing, used by it (Type 2). | fw26 s.11 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |

## U

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **UDP** | Best-effort, connectionless transport protocol with ports and a non-cryptographic checksum. | netsec s.55 | §30.3 | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **UDP flood** | Flooding UDP packets at a target port so it wastes bandwidth and resources sending replies or ICMP errors. | netsec s.63 | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **URI** | Uniform Resource Identifier; umbrella term covering URLs (locators) and URNs (names). | sec22-1 s.8 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **URL** | Uniform Resource Locator: scheme://[user:pass@]host[:port]/path[?query][#fragment] telling where a resource is. | sec22-1 s.8-9 | §18.1 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **URN** | Uniform Resource Name that names a resource without locating it, e.g. urn:isbn:9780134794105. | sec22-1 s.8 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **use / show / set / exploit** | Metasploit workflow: select a module, list its options/targets/advanced settings/payloads, set variables, then launch. | sec22-2 s.10-11 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |

## V

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **Valid credentials / valid accounts** | Initial access by logging in with stolen or leaked legitimate credentials. | intro26 s.28-30 | §14.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Validity period** | The not-before/not-after dates after which a certificate is no longer accepted, a passive form of revocation. | lecture4 s.19 | §13.6 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Vandals** | Adversaries attacking for fun or notoriety with typically modest resources. | intro26 s.24 | §1.1 | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **Verifiability** | Being able to check that a system or process behaved correctly. | intro26 s.44 | - | [L1 Introduction](lectures/020-introduction/INDEX.md) |
| **verification key** | The public key vk used to check signatures with ver(σ,m,vk). | asym s.19 | §12.1 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
| **Victim (Diamond)** | Target of the adversary, described by its victim persona (who), victim assets (what) and victim susceptibilities (weaknesses). | fw26 s.8 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Victim of opportunity vs. victim of interest** | Victim hit because it happened to be vulnerable vs. victim deliberately chosen by the adversary. | fw26 s.8-9 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Victim susceptibilities** | All vulnerabilities and exposures through which the victim can be attacked. | fw26 s.8 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Victim/capability/infrastructure/adversary-centered analysis** | Starting an investigation from one Diamond vertex: victim systems, malware/tools, known adversary infrastructure, or threat-intel reports about an attacker. | fw26 s.13-16 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **vim** | A powerful modal command-line text editor; :q! quits without saving. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **VirtueMart shop.pdf_output** | Joomla shop component whose showpage parameter was put unsanitised into a passthru(htmldoc ...) shell command. | sec22-1 s.20-21 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Volatility (tool)** | Open-source framework for memory (RAM) forensics. | fw26 s.59 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **Vulnerability** | A flaw or weakness in a system that can be exploited. | sec22-1 s.15 | - | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |

## W

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **wc** | Counts lines, words and bytes; wc -l counts lines. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **Web of trust** | A decentralised PGP model where users sign each other's keys instead of relying on CAs. | - | §13.7 | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **Web server** | Program listening on TCP 80 (HTTPS 443) that maps request paths to files or runs interpreters (PHP, Python...) to build replies. | sec22-1 s.13 | §18.3 | [L9 Pentesting I](lectures/100-pentesting-i/INDEX.md) |
| **Web spoofing** | Attacker routes and rewrites a victim's web pages through their own server to observe and modify everything. | - | - | [L2 Network security](lectures/030-network-security/INDEX.md) |
| **Wireshark** | Network packet capture and protocol analysis tool. | fw26 s.59 | - | [L8 Frameworks](lectures/090-frameworks-for-cybersecurity/INDEX.md) |
| **write blocker** | A hardware or software device that lets you read a storage medium while preventing any writes to it, so the evidence is not changed. | - | - | [L14 Invited lecture: forensics](lectures/140-conclusion/INDEX.md) |
| **WSL2** | Windows Subsystem for Linux 2, a way to run a real Linux shell on Windows. | - | - | [L0 Linux basics](lectures/010-linux-basics/INDEX.md) |
| **www-data** | Unprivileged Unix account that the web server runs as; command injection gives the attacker this user's rights. | sec22-2 s.13 | - | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |

## X

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **X.509v3** | The standard certificate format with version, serial, signature algorithm, issuer, validity, subject, subject public key info, extensions and CA signature. | lecture4 s.13-14 | - | [L5 Secure channels](lectures/060-secure-channels/INDEX.md) |
| **XOR** | Bitwise exclusive-or; x ⊕ x = 0 and x ⊕ 0 = x, so XORing twice with the same key undoes it. | lecture3 s.16-17 | §6.2 | [L3 Symmetric crypto](lectures/040-symmetric-cryptography/INDEX.md) |
| **XSS (server vs client)** | Injection of malicious JavaScript that runs in victims' browsers; slides split it into server and client XSS, the book into stored and reflected. | sec22-2 s.4 | §22.1-22.2 | [L11 Pentesting II](lectures/120-pentesting-ii/INDEX.md) |

## ℤ

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **ℤ*ₚ (multiplicative group mod p)** | The set {1,…,p−1} under multiplication mod a prime p; cyclic, used for DH and ElGamal. | asym s.11 | §10.2 | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |

## #

| Term | Definition | Slides | Textbook | Lecture |
|---|---|---|---|---|
| **⟨g⟩** | The set of all powers of g, i.e. the subgroup generated by g. | asym s.10 | - | [L4 Asymmetric crypto](lectures/050-asymmetric-cryptography/INDEX.md) |
