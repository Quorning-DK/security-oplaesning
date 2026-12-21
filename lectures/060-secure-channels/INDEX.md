# Lecture 5: Secure Channels (22/09)

Lecturer: Rosario Giustolisi. Course folder `060-secure-channels` (slide deck file is called `lecture4.pdf`, but the course page calls it Lecture 5).

- **Files**:
  - [sources/lecture4.md](sources/lecture4.md): **main slide deck** (59 slides): protocol notation, certificates/PKI, revocation, TLS.
  - [sources/secure-channel.md](sources/secure-channel.md): **quiz** (9 multiple-choice questions, no answers given). Our answers are in the [Quiz](#quiz) section below.
  - [sources/stallings-solutions-secure-channels.md](sources/stallings-solutions-secure-channels.md): **solutions** to Stallings problems 23.3, 23.4, 23.5 (reading an X.509 certificate).
  - [sources/pki-not-dead.md](sources/pki-not-dead.md): **required reading**: P. Gutmann, *PKI: It's Not Dead, Just Resting* (19 pp.), a critique of X.509 PKI, CRLs, OCSP and certificate chains.
  - [sources/a-formal-semantics-for-protocol-narrations-tgc05-final.md](sources/a-formal-semantics-for-protocol-narrations-tgc05-final.md): **extra reading**: Briais & Nestmann, *A Formal Semantics for Protocol Narrations* (Alice-Bob notation, spi-calculus). Background only.
  - [course-README.md](course-README.md): the course page (reading list, exercises).

## Overview of the pensum

- **Alice-Bob (protocol narration) notation**: atoms (party names, keys `pka/ska/kab`, nonces `Na`, timestamps `T1`) and compounds (concatenation, `{m}k` encryption). Steps are written `n. A → B : msg`. You must be able to read *and write* protocols in this notation (s.4-5).
- **Why certificates exist**: `A → B : {A, PKa}PKb` is useless unless A knows PKb really belongs to B (MITM). The three "fixes": store every key (does not scale), trust one CA key, then a hierarchy of CAs from a Root CA (s.7-16). Book §13.1-13.5.
- **Digital certificate**: a CA's signature binding a public key to an identity. Standard format is **X.509v3**. Know its fields (version, serial, signature algorithm, issuer, validity, subject, subject public key info, extensions, CA signature) and that **only the issuing CA signs it** (s.13-14).
- **PKI, Root CA, chains**: the single CA is a single point of failure, so Root CA → intermediate CAs → end entity. Root CA keys sit in the browser/OS trust store, and installing a rogue root gives the attacker a "green padlock" on any site (s.15-17).
- **DV vs EV certificates**: Domain Validated is cheap and automated (prove control of the domain) with no legal entity bound. Extended Validation is manual, checks the legal entity, and costs more (s.18).
- **Invalid certificate cases**: wrong name, self-signed, expired, untrusted root, weak cipher. A phishing site *can* have a perfectly valid DV certificate for its own domain (s.19-24).
- **Revocation**: CRL (signed list, pulled periodically; costs latency and bandwidth), OCSP (per-certificate online query; problems are CA availability and client privacy), **OCSP stapling** (the server attaches a fresh CA-signed, time-stamped OCSP response), and CRLSets/OneCRL (lists hard-coded and pushed by Google/Mozilla) (s.26-31). The book has only CRLs and validity periods (§13.6).
- **TLS goals and building blocks**: confidentiality (symmetric encryption), integrity (MAC), key agreement (DH), authentication (asymmetric crypto/certificates). It is "the S in HTTPS". Know the history SSL 1994 → TLS 1.3 (RFC 8446, 2018) (s.32-40).
- **TLS protocol stack**: the Record protocol sits on TCP. Above it run Handshake, Change Cipher Spec, Alert and Heartbeat, plus application data (HTTP) (s.41-51).
- **Record protocol**: TLS 1.2 does fragment → compress → add MAC → encrypt → add header (MAC-then-encrypt). TLS 1.3 replaces MAC+encrypt with **AEAD** (e.g. AES-GCM). On receive the order is reversed: decrypt → verify MAC → decompress (s.43-44).
- **TLS 1.2 handshake in Alice-Bob notation**: 4 phases, 2 RTT. Nonces Na/Nb, cipher suite negotiation, server certificate `{B,PKB}skCA`, pre-master secret `{Kpms}pkB`, `Kab = H(Kpms|"master secret"|Na|Nb)`, Finished = MAC/hash over the transcript. **TLS 1.3**: 1 RTT (0-RTT on resumption) (s.52-57). Book §31.1-31.2.
- **Attacks on TLS**: design attacks vs implementation attacks: BEAST, CRIME, BREACH, Heartbleed, POODLE (downgrade), SMACK, FREAK (s.58). "Security is only as good as your weakest link" (s.59).
- **Gutmann reading**: why the X.509 PKI vision failed. Identity certificates are not meaningful, CRLs are broken and OCSP has problems, chains are a pain, and the paper gives design rules (avoid revocation if you can, use application-specific PKIs).

## Slide-by-slide map

Main deck: [sources/lecture4.md](sources/lecture4.md).

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1-3 | Title, review of previous lecture (group theory, DH, ElGamal, signatures), plan | [§10.3](../../book/10-diffie-hellman-key-exchange.md), [§11.4](../../book/11-public-key-encryption.md), [§12.1](../../book/12-digital-signatures.md) | Review only |
| 4-5 | Syntax of protocol messages, Alice-Bob notation | Not in the textbook as a topic. Book uses `{M}_K` notation in [§13.3](../../book/13-certificates.md) | Extra reading: Briais & Nestmann (protocol narrations) |
| 6-12 | Bootstrapping trust: how does A know PKb? Fix 1 (store all keys), Fix 2 (one CA key), example protocols with `{A,PKa}SSKca` | [§13.1](../../book/13-certificates.md) MITM, [§13.2](../../book/13-certificates.md) directory, [§13.3](../../book/13-certificates.md) certificates | s.12 asks "who can construct that? what evidence does A have that B sent it?" The point: `{Kab,B}PKa` can be made by anyone, so it does not authenticate B |
| 13-14 | Digital certificate: goal, issuing, making available, X.509v3 field layout (diagram + learnit.itu.dk Let's Encrypt cert) | [§13.3](../../book/13-certificates.md), [§13.4](../../book/13-certificates.md) | X.509 field list not in textbook. See Stallings ch. 23 (exercise 23.3) |
| 15-17 | PKI: single point of failure, Fix 3 = Root CA hierarchy, RCA key in the browser, rogue root CA | [§13.4](../../book/13-certificates.md), [§13.5](../../book/13-certificates.md) | Book discusses ~88 trusted CAs in the browser (§13.4) |
| 18 | DV vs EV certificates | not in textbook (slides only). Closest is the LetsEncrypt automated validation in [§31.3](../../book/31-tls.md) | |
| 19-24 | Invalid certificates: wrong name, self-signed, expired, untrusted root, weak cipher. Browser warnings. Can phishing sites have valid certs? | name check in [§13.4](../../book/13-certificates.md) (browser "checks that the domain name in the certificate matches"), expiry in [§13.6](../../book/13-certificates.md) | badssl.com examples, screenshots only |
| 25-27 | "When heroes are villains": compromised key, CRL | [§13.6](../../book/13-certificates.md) (revocation lists, validity periods) | Gutmann §3.1 "Problems with CRLs" (pki-not-dead p.5) |
| 28-30 | OCSP, its problems (CA availability, privacy), OCSP stapling | not in textbook. Book §31.3 only mentions "an online service … to check if a particular certificate is revoked" | Gutmann §3.3-3.4 (pki-not-dead p.8-9) |
| 31 | CRLSets (Chrome) and OneCRL (Firefox) | not in textbook (slides only) | |
| 32-36 | TLS intro: "the S in HTTPS", goals, history SSL → TLS 1.3 | [Ch. 31 intro](../../book/31-tls.md) | Versions/years are slides only. RFC 8446 for TLS 1.3 |
| 37-40 | TLS building blocks: sym. enc., MAC, DH, asym. crypto, 3 steps (exchange PKs, shared secret, encrypted data) | [§31.1](../../book/31-tls.md); [§8.7](../../book/08-message-authentication-codes-macs.md) | |
| 41-42, 45, 47, 49, 51 | SSL/TLS protocol stack (Stallings Fig. 22.4), repeated as a section divider | not in textbook (book only says TLS is "layer 6.5" on TCP, [Ch. 31 intro](../../book/31-tls.md)) | Stallings ch. 22 |
| 43-44 | Record protocol: TLS 1.2 fragment/compress/MAC/encrypt/header. TLS 1.3 uses AEAD (AES-GCM) | [§8.7](../../book/08-message-authentication-codes-macs.md) (MAC-then-encrypt vs encrypt-then-MAC, TLS padding oracle), [§8.8](../../book/08-message-authentication-codes-macs.md) AEAD, [§31.1](../../book/31-tls.md) last paragraph | Stallings Fig. 22.5 |
| 46 | Change Cipher Spec protocol (1 byte of value 1, switch to encrypted) | not in textbook | TLS 1.2 only |
| 48 | Alert protocol: fatal vs warning alerts | not in textbook | |
| 50 | Heartbeat protocol (keep-alive) vs Heartbleed bug | not in textbook | |
| 52 | Handshake overview: master secret, TLS 1.2 = 4 phases/2 RTT, TLS 1.3 = 2 phases/1 RTT, 0-RTT resumption | [§31.1](../../book/31-tls.md) | RTT counts are slides only |
| 53-56 | TLS 1.2 handshake phases 1-4 in Alice-Bob notation (cipher suite, nonces, cert, pre-master secret, master key derivation, Finished) | [§31.1](../../book/31-tls.md) (ClientHello/ServerHello, RB/RS, Premaster Secret, RSA vs DHE, MACs over transcript), [§31.2](../../book/31-tls.md) (nonces vs replay) | Book derives 4 keys (CB, IB, CS, IS). Slides use a single `Kab` |
| 57 | TLS 1.2 vs 1.3 message-flow diagram | [§31.1](../../book/31-tls.md) (TLS 1.3 removes RSA key exchange → forward secrecy) | Diagram only |
| 58 | Attacks on TLS: BEAST, CRIME, BREACH, Heartbleed, POODLE, SMACK, FREAK (design vs implementation) | partly [§8.7](../../book/08-message-authentication-codes-macs.md) (padding oracle on MAC-then-encrypt TLS). Others not in textbook | Named attacks are slides only |
| 59 | "Security is only as good as your weakest link" | [Ch. 1](../../book/01-security-principles.md) (principles) | |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Alice-Bob / protocol narration notation | s.4-5, 10-12, 53-56 | not in textbook (only `{M}_K` usage in [§13.3](../../book/13-certificates.md)) | protocol-narrations paper p.1-4 |
| Nonce | s.4, 53-56 | [§31.2](../../book/31-tls.md) (RB, RS against replay) | |
| Man-in-the-middle on key exchange | s.7-12 | [§13.1](../../book/13-certificates.md) | |
| Trusted directory service | (Fix 1/2, s.7-9) | [§13.2](../../book/13-certificates.md) | |
| Digital certificate | s.10-14 | [§13.3](../../book/13-certificates.md) | Stallings sol. 23.3 |
| X.509v3 format and fields | s.13-14 | not in textbook | Stallings 23.3-23.5 + solutions. Gutmann §2 |
| Certificate Authority (CA) | s.9-17 | [§13.4](../../book/13-certificates.md) | |
| PKI / hierarchical PKI / certificate chain | s.15-16 | [§13.4](../../book/13-certificates.md), [§13.5](../../book/13-certificates.md) | Gutmann §4 (p.10) |
| Root CA / trust store | s.16-17 | [§13.4](../../book/13-certificates.md) (browsers ship ~88 CAs), [§31.3](../../book/31-tls.md) | Stallings 23.5 |
| Rogue root CA | s.17 | [§13.4](../../book/13-certificates.md) (any CA can sign any domain) | |
| DV vs EV certificate | s.18 | not in textbook (slides only) | |
| Invalid certs (wrong name, self-signed, expired, untrusted root) | s.19-24 | [§13.4](../../book/13-certificates.md), [§13.6](../../book/13-certificates.md) | |
| Validity period / expiry | s.19 | [§13.6](../../book/13-certificates.md) | Stallings sol. 23.3(c) |
| Certificate Revocation List (CRL) | s.26-27 | [§13.6](../../book/13-certificates.md) | Gutmann §3.1-3.2 (p.5-6) |
| OCSP | s.28-29 | not in textbook (only a vague mention in [§31.3](../../book/31-tls.md)) | Gutmann §3.3-3.4 (p.8-9) |
| OCSP stapling | s.30 | not in textbook | |
| CRLSets / OneCRL | s.31 | not in textbook | |
| Certificate pinning / Certificate Transparency | (extra reading link) | [§31.3](../../book/31-tls.md) | course-README: CT 2.0 draft |
| Web of trust / leap of faith (TOFU) | not in slides | [§13.7](../../book/13-certificates.md), [§13.8](../../book/13-certificates.md) (13.8 excluded from reading) | Gutmann §5.2 |
| TLS goals (confidentiality, integrity, authentication) | s.33, 36-40 | [Ch. 31 intro](../../book/31-tls.md), [§31.1](../../book/31-tls.md) | |
| SSL/TLS history and versions | s.35 | not in textbook (only "SSL is the old, deprecated version") | RFC 8446 |
| TLS protocol stack | s.41 | not in textbook | |
| Record protocol (TLS 1.2) | s.43 | [§31.1](../../book/31-tls.md) last para | |
| MAC-then-encrypt vs encrypt-then-MAC | s.43 (implicit) | [§8.7](../../book/08-message-authentication-codes-macs.md) | |
| AEAD / AES-GCM in TLS 1.3 | s.44 | [§8.8](../../book/08-message-authentication-codes-macs.md) | |
| Change Cipher Spec | s.46 | not in textbook | |
| Alert protocol | s.48 | not in textbook | |
| Heartbeat / Heartbleed | s.50, 58 | not in textbook | |
| Handshake protocol | s.52-57 | [§31.1](../../book/31-tls.md) | |
| Cipher suite | s.53-54 | [§31.1](../../book/31-tls.md) ("list of encryption protocols") | |
| Pre-master secret / master secret | s.55-56 | [§31.1](../../book/31-tls.md) (Premaster Secret PS) | |
| Finished message (transcript hash/MAC) | s.55-56 | [§31.1](../../book/31-tls.md) (MACs over all messages) | |
| RSA vs (EC)DHE key exchange, forward secrecy | s.39, 55 | [§31.1](../../book/31-tls.md), [§10.3](../../book/10-diffie-hellman-key-exchange.md) | |
| Replay protection via nonces | s.53-56 | [§31.2](../../book/31-tls.md) | |
| TLS 1.3: 1-RTT, 0-RTT resumption | s.52, 57 | [§31.1](../../book/31-tls.md) (only "TLS 1.3 forbids RSA key exchange") | RFC 8446 |
| Attacks on TLS (BEAST, CRIME, BREACH, POODLE, SMACK, FREAK) | s.58 | not in textbook (padding oracle in [§8.7](../../book/08-message-authentication-codes-macs.md)) | |
| LetsEncrypt / automated cert issuance | s.14 (learnit cert issued by Let's Encrypt), s.18 (DV) | [§31.3](../../book/31-tls.md) | |
| Critique of X.509 PKI / revocation design rules | - | - | Gutmann §6 (p.14-15) |

## Assigned reading and exercises

**Required reading** (course-README: "From Berkeley: 13 (exclude 13.8) and 31"):
- [Chapter 13: Certificates](../../book/13-certificates.md), §13.1-13.7 (skip §13.8 Leap-of-Faith)
- [Chapter 31: TLS](../../book/31-tls.md), all of it
- *PKI is not dead* (Gutmann): [sources/pki-not-dead.md](sources/pki-not-dead.md). Sections: 1 Intro, 2 Background (2.3 identity certs, p.3), 3 Revocation (CRL problems p.5, workarounds p.6, OCSP p.8-9), 4 Certificate chains (p.10), 5 Closing the circle (p.11-13), 6 Design recommendations (p.14-15).

**Extra reading**:
- Protocol notations: [sources/a-formal-semantics-for-protocol-narrations-tgc05-final.md](sources/a-formal-semantics-for-protocol-narrations-tgc05-final.md)
- Certificate Transparency 2.0: https://tools.ietf.org/html/draft-ietf-trans-rfc6962-bis-30 (external, not downloaded)
- TLS 1.3, RFC 8446: https://datatracker.ietf.org/doc/html/rfc8446 (external, not downloaded)

**Exercises** (Stallings & Brown, see [stallings/exercises.md](../../stallings/exercises.md), "Page 8"/"Page 9"):
1. **23.3 a-d**: "Consider the details of the X.509 certificate shown below. a. Identify the key elements … owner's name and public key, its validity dates, the name of the CA that signed it, and the type and value of signature. b. State whether this is a CA or end-user certificate, and why. c. Indicate whether the certificate is valid or not, and why. d. State whether there are any other obvious problems with the algorithms used." (VeriSign Class 1 cert for John Doe, 512-bit RSA, md5WithRSAEncryption, valid Jan 13 to Mar 13 2000.)
2. **23.4**: "visit any secure Web site … Examine the details of the X.509 certificate used by that site … Answer the same questions as for Problem 23.3."
3. **23.5**: "access the 'Trust Store' … Pick one [CA certificate], examine the details of its X.509 certificate, and answer the same questions as for Problem 23.3."

**Solutions**: [sources/stallings-solutions-secure-channels.md](sources/stallings-solutions-secure-channels.md). In short: (a) Subject CN=John Doe, 512-bit RSA key with e=65537, issuer VeriSign Class 1 CA, MD5-with-RSA signature. (b) end-user certificate because `Basic Constraints: CA:FALSE`. (c) not valid because it expired in 2000. (d) MD5 is collision-broken, so certificates can be forged; 512-bit RSA is also weak (our addition). 23.4 is an end-user certificate; 23.5 is a CA certificate (`CA:TRUE`).

## Quiz

Source: [sources/secure-channel.md](sources/secure-channel.md). No answers are given in the file, so all answers below are **(our answer)**.

| # | Question | Answer | Ref |
|---|---|---|---|
| 1 | The private key associated with a server's digital certificate is known to: Root CA only / Root and intermediate CAs / the client / none of the above | **None of the above**. Only the server (certificate owner) knows it. CAs sign with *their own* keys. (our answer) | s.13, [§31.1](../../book/31-tls.md) ("only the server knows the private key") |
| 2 | Which does NOT typically rely on a PKI? Digital signatures / TLS / AES / ElGamal | **AES**. Symmetric, so there are no public keys to certify. (our answer) | s.37, [§13.4](../../book/13-certificates.md) |
| 3 | In a PKI, what is a Data Collector? | **There is no such role in a PKI.** (our answer) | s.13-16 |
| 4 | How can a digital certificate be revoked? | **By adding the certificate to a Certificate Revocation List.** (our answer) | s.26-27, [§13.6](../../book/13-certificates.md) |
| 5 | How many entities sign an X.509v3 certificate? | **1, the issuing CA.** Chains consist of *several* certificates, each signed once. (our answer) | s.14, [§13.5](../../book/13-certificates.md) |
| 6 | Which fields are confidential in a certificate? | **None of these.** A certificate is public. (our answer) | s.13 ("anyone should be able to get the certificate"), [§13.3](../../book/13-certificates.md) |
| 7 | Most suitable mechanism against compromised CAs: CRL / OCSP / OCSP stapling / CRLsets | **CRLsets**. They are generated by the browser vendor, so there is "less trust on CA reliability". CRL/OCSP/stapling all rely on the CA itself. (our answer) | s.31 |
| 8 | Why does encryption in TLS 1.2 use MAC rather than digital signatures? | **It's more efficient** (symmetric MAC is much cheaper. Both ends share the key, so non-repudiation is not needed). (our answer) | s.38, [§8.2](../../book/08-message-authentication-codes-macs.md) |
| 9 | TLS 1.2 Record protocol, correct sequence when a message is RECEIVED | **2. Decryption, integrity check, decompression** (reverse of compress → MAC → encrypt). (our answer) | s.43 |

## Gaps and pitfalls

- **Slides go beyond the book on revocation.** The book (§13.6) only covers validity periods and CRLs. **OCSP, OCSP stapling, CRLSets/OneCRL** come from the slides and Gutmann only, and they are quiz material (Q7).
- **The TLS sub-protocols (Record, Change Cipher Spec, Alert, Heartbeat) and the protocol stack** are not in the book. They come from the slides, which use Stallings Fig. 22.4/22.5. Learn the TLS 1.2 record order: *fragment → compress → MAC → encrypt → header*. Receiving reverses it (quiz Q9).
- **DV vs EV, X.509 field layout, TLS version history, RTT counts (1.2 = 2 RTT, 1.3 = 1 RTT, 0-RTT resumption), named TLS attacks**: slides only.
- **Notation differences**: the slides write the CA signing key as `SSKca`/`skCA`, the server key as `PKB`, and a single session key `Kab = H(Kpms|"master secret"|Na|Nb)`. The book writes `{M}_{SK^-1}` for signatures, uses random values `RB`/`RS` (= slides' `Na`/`Nb`) and a "Premaster Secret PS", and derives **four** keys (CB, IB, CS, IS). Same concept, different symbols.
- **Slide notation trap**: `{A,PKa}SSKca` means "signed by the CA", not encrypted. `{Kpms}pkB` means encrypted under B's public key. Also note that slide 56 drops the client certificate that slide 55 shows (it is optional).
- **s.12 trap**: `B → A : {Kab, B}PKa` gives A no evidence that B sent it, because anyone can encrypt under PKa. Encryption ≠ authentication.
- **Certificates are public and signed once**: only the issuing CA signs (Q5), no field is confidential (Q6), and the CA never knows the subject's private key (Q1).
- **A valid certificate ≠ a trustworthy site**: a phishing domain can get a valid DV certificate (s.24). The padlock only proves the key belongs to that *domain name*.
- **Rogue root CA**: whoever can install a root in your trust store can MITM all TLS (s.17). The book adds that *any* of the ~88 trusted CAs can sign *any* domain (§13.4). Pinning and Certificate Transparency are the countermeasures (§31.3).
- **Forward secrecy** (book §31.1) is not stressed on the slides, but it is the reason TLS 1.3 dropped RSA key transport. The slides' TLS 1.2 handshake uses RSA key transport (`{Kpms}pkB`), which has no forward secrecy.
- **Heartbeat ≠ Heartbleed**: Heartbeat is the keep-alive sub-protocol. Heartbleed is an *implementation* bug (OpenSSL over-read) in it. The s.58 categories are design attacks vs implementation attacks.
- **MAC-then-encrypt** (TLS 1.2 record) is the weaker composition. The book (§8.7) notes a padding-oracle attack on TLS because of it. TLS 1.3 uses AEAD instead.
- Book §13.8 (Leap-of-Faith/TOFU) is explicitly **excluded** from the reading. §13.7 Web of Trust is in the reading but not on the slides.
