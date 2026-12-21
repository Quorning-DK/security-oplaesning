# Lecture 3: Symmetric Cryptography (08/09)

- **Files**
  - [sources/lecture3.md](sources/lecture3.md) — main slide deck "Symmetric Cryptography" (51 slides; referred to below as `lecture3 s.N`). Covers classical ciphers, one-time pad, AES, CBC, AEAD, hashes, salting, MAC/HMAC.
  - [sources/aes.md](sources/aes.md) — assigned reading: Stallings & Brown §20.3 "Advanced Encryption Standard" (+ start of §20.4 Stream ciphers/RC4), 7 pages. S-box tables, ShiftRows/MixColumns/AddRoundKey examples, key expansion.
  - [sources/rfc9771.md](sources/rfc9771.md) — material: RFC 9771 "Properties of Authenticated Encryption with Associated Data (AEAD) Algorithms" (IRTF, May 2025), 25 pages. AEAD definition (§3), confidentiality/integrity (§4.2), key commitment, nonce misuse resistance etc. (§4.3), implementation properties (§4.4).
  - [sources/solutions-stallings-brown.md](sources/solutions-stallings-brown.md) — official solutions to Stallings & Brown ch. 2 Review Q 2.1, 2.5 and Problems 2.1, 2.6, 2.7.
  - [sources/symmetric-crypto.md](sources/symmetric-crypto.md) — in-class quiz (6 multiple-choice questions, no answers marked).
  - [course-README.md](course-README.md) — course page: reading list, exercises, mono-alphabetic substitution challenge.

## Overview of the pensum

- Encryption scheme = (KeyGen, ℰ, 𝒟) with correctness 𝒟(ℰ(m,k),k) = m; symmetric (same key) vs asymmetric; Kerckhoffs: the algorithm is public, only the key is secret.
- Classical ciphers: Caesar (26 keys → trivially brute-forced) and mono-alphabetic substitution (26! ≈ 4·10^26 keys, but broken by **frequency analysis**) — key-space size alone is not security.
- **One-time pad**: c = m ⊕ k, perfect (information-theoretic) secrecy; drawbacks: key as long as message, key must never be reused (c ⊕ c' = m ⊕ m').
- Block cipher = keyed **pseudorandom permutation**; design principles **confusion** (S-boxes) and **diffusion** (ShiftRows/MixColumns).
- **AES**: 128-bit block, 128/192/256-bit key, 10/12/14 rounds; round = SubBytes → ShiftRows → MixColumns → AddRoundKey (no MixColumns in last round; initial AddRoundKey with K0).
- **Modes of operation**: ECB (deterministic, leaks equal blocks), CBC (random IV, chaining, needs padding, encryption sequential), CTR (turns block cipher into stream cipher, no padding, parallel). IV/nonce reuse breaks security (catastrophic in CTR).
- Encryption alone gives **no integrity**: flipping a ciphertext bit in CBC silently changes plaintext (slide 34).
- **Hash functions**: arbitrary input → fixed digest; pre-image, second pre-image, collision resistance (collision ⇒ 2nd pre-image ⇒ (roughly) pre-image).
- Password storage: store H(password) — identical passwords give identical hashes → use a per-user **salt** to defeat precomputation (rainbow tables) and amortised guessing.
- **MAC**: tag = mac(m,k), ver(tag,m,k); integrity + authenticity, **no confidentiality**. **HMAC** = H((K⊕opad) ‖ H((K⊕ipad) ‖ m)). Application: time-based tokens (TOTP with HMAC-SHA1).
- **AEAD** (AES-GCM, ChaCha20-Poly1305): Seal(k,n,m,a)→(c,tag), Open→m or FAIL; gives confidentiality + integrity + data-origin authentication, but **not** replay/ordering protection, metadata privacy or availability.
- **Encrypt-then-MAC** is preferred over MAC-then-encrypt (ciphertext integrity, avoids padding-oracle-style attacks); use separate keys.
- Availability: crypto does not really help (slide 2, 51).

## Slide-by-slide map

Main deck: [sources/lecture3.md](sources/lecture3.md)

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1-4 | Title, plan, motivation (WISEflow exam system) | — | Plan: confidentiality (Caesar, perfect secrecy, block cipher), integrity (hash, MAC), availability |
| 5 | Fundamentals: ℰ(m,k), 𝒟(c,k'), KeyGen, symmetric vs asymmetric | [§5.3–5.5](../../book/05-introduction-to-cryptography.md), §5.7 "Overview of schemes" (same file, untitled heading) | Slides allow k ≠ k' (asymmetric) |
| 6-7 | Symmetric crypto definition, correctness & (partial) security, examples DES/3DES/AES | [§5.5](../../book/05-introduction-to-cryptography.md), [§6.4](../../book/06-symmetric-key-cryptography.md) | "Security: ∀k'≠k: 𝒟(ℰ(m,k),k') ≠ m" is explicitly only partial; book's real definition is IND-CPA [§6.1](../../book/06-symmetric-key-cryptography.md) |
| 8-12 | Caesar cipher, ROT13 example, brute force over 25 shifts | [§5.2, §5.3](../../book/05-introduction-to-cryptography.md) (brief) | Book only mentions Caesar in passing |
| 13-15 | Mono-alphabetic substitution, key space 26! > 4·10^26, "I want to play a game" challenge | not in textbook — slides + course-README challenge (frequency analysis) | s.15 = the ciphertext puzzle in course-README |
| 16-18 | Perfect secrecy: Vernam / one-time pad, XOR example, problems (key length, single use) | [§6.2, §6.3](../../book/06-symmetric-key-cryptography.md) | s.16 has typo "km ⊕ k" (should be m ⊕ k) |
| 19 | Cipher security = pseudorandom permutation (informal) | [§6.5](../../book/06-symmetric-key-cryptography.md) | |
| 20-21 | Confusion and diffusion | not in textbook — slides only (Shannon; Stallings AES reading touches on it, [aes.md](sources/aes.md) p.4, p.6) | Diffusion = avalanche: one plaintext bit flip → ~half ciphertext bits flip |
| 22-30 | AES: parameters, round structure (pseudocode), state 4×4, S-box, ShiftRows, MixCols, AddRoundKey, why secure | [§6.4, §6.5](../../book/06-symmetric-key-cryptography.md) (parameters & security only); internals: [aes.md](sources/aes.md) (Stallings §20.3) | Book deliberately treats AES as a black box |
| 31-32 | Back to OTP problems → block cipher with short key + IV | [§6.4, §6.6, §6.9](../../book/06-symmetric-key-cryptography.md) | |
| 33 | CBC mode encryption diagram | [§6.6](../../book/06-symmetric-key-cryptography.md), [§6.7](../../book/06-symmetric-key-cryptography.md), [§6.8](../../book/06-symmetric-key-cryptography.md) | Only CBC is shown on slides; reading also requires ECB, CTR |
| 34 | Can CBC detect ciphertext changes? (bit-flip exercise) | [§6.6](../../book/06-symmetric-key-cryptography.md) (tampering remark under OFB), [§8.6–8.7](../../book/08-message-authentication-codes-macs.md) | Answer: no — see pitfalls |
| 35 | AEAD: Seal/Open, (n, c, a, tag), FAIL | [§8.8](../../book/08-message-authentication-codes-macs.md); [rfc9771.md](sources/rfc9771.md) §3 | |
| 36-39 | Hash functions: uses, definition & examples, pre-image / 2nd pre-image / collision resistance | [§7.1, §7.2](../../book/07-cryptographic-hashes.md) | |
| 40-43 | Application: storing passwords, plain → hashed → salted | [§14.6–14.8](../../book/14-passwords.md) | Note duplicate hash of "asdfg" for rikj/debois on s.41-42 |
| 44-45 | MAC: goal, mac/ver algorithms, correctness | [§8.1–8.3](../../book/08-message-authentication-codes-macs.md), [§8.6](../../book/08-message-authentication-codes-macs.md) | |
| 46-47 | HMAC (diagram + formula) | [§8.5](../../book/08-message-authentication-codes-macs.md) | Slide formula is simplified — see pitfalls |
| 48 | MAC application: smart token (time-based HMAC-SHA1 token, clocks synchronised) | not in textbook as such — slides only (TOTP); book only mentions two-factor auth [§14.3](../../book/14-passwords.md) | |
| 49 | Does a valid tag solve everything? What AEAD provides / does not provide | [§8.7, §8.8](../../book/08-message-authentication-codes-macs.md); replay: [§5.9](../../book/05-introduction-to-cryptography.md), [§31.2](../../book/31-tls.md); [rfc9771.md](sources/rfc9771.md) §4.2 | ChaCha20-Poly1305 not in textbook (RFC 9771 mentions it) |
| 50 | Encrypt-then-MAC or MAC-then-Encrypt? (question slide, no content) | [§8.7](../../book/08-message-authentication-codes-macs.md) | Answer in book: encrypt-then-MAC |
| 51 | What is missing? (availability) | [§1](../../book/01-security-principles.md) (general) | Crypto doesn't help availability |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Encryption/decryption, KeyGen, correctness | lecture3 s.5, 7 | [§5.5–5.6](../../book/05-introduction-to-cryptography.md), [§6.4](../../book/06-symmetric-key-cryptography.md) | — |
| Symmetric vs asymmetric | s.5, 7 | [§5.5](../../book/05-introduction-to-cryptography.md), §5.7 (in [ch. 5](../../book/05-introduction-to-cryptography.md)) | quiz Q2 |
| Kerckhoffs' principle | (implicit, quiz) | [§5.8](../../book/05-introduction-to-cryptography.md) | [symmetric-crypto.md](sources/symmetric-crypto.md) Q2 |
| Threat models (ciphertext-only, known-/chosen-plaintext, replay) | — | [§5.9](../../book/05-introduction-to-cryptography.md) | — |
| IND-CPA | — | [§6.1](../../book/06-symmetric-key-cryptography.md) | — |
| Caesar cipher / brute force | s.8-12 | [§5.2, §5.3](../../book/05-introduction-to-cryptography.md) | Stallings sol. RQ 2.1 |
| Cryptanalysis vs brute-force | s.11-14 | — (not in textbook) | [solutions](sources/solutions-stallings-brown.md) RQ 2.1 |
| Mono-alphabetic substitution, key space 26! | s.13-15 | not in textbook | [course-README.md](course-README.md) challenge |
| Frequency analysis | s.15 (exercise) | not in textbook | [course-README.md](course-README.md) hints |
| XOR properties | s.16-17 | [§6.2](../../book/06-symmetric-key-cryptography.md) | — |
| One-time pad / perfect secrecy | s.16-18, 31 | [§6.3](../../book/06-symmetric-key-cryptography.md) | quiz Q5 |
| OTP key reuse (c⊕c' = m⊕m') | s.18, 32 | [§6.3](../../book/06-symmetric-key-cryptography.md), [§6.9](../../book/06-symmetric-key-cryptography.md) | — |
| Block cipher / pseudorandom permutation | s.19, 32 | [§6.4, §6.5](../../book/06-symmetric-key-cryptography.md) | — |
| Confusion & diffusion | s.20-21, 30 | not in textbook | [aes.md](sources/aes.md) p.4–6 (S-box design, MixColumns mixing) |
| AES parameters (block, key, rounds) | s.22 | [§6.4](../../book/06-symmetric-key-cryptography.md) | [aes.md](sources/aes.md) p.1 |
| AES round structure / pseudocode | s.23-25 | not in textbook (black box) | [aes.md](sources/aes.md) p.1–3 (Fig. 20.3, 20.4) |
| S-box / SubBytes | s.26 | not in textbook | [aes.md](sources/aes.md) p.4–5 (Table 20.2) |
| ShiftRows, MixColumns | s.27-28 | not in textbook | [aes.md](sources/aes.md) p.4, p.6 |
| AddRoundKey, key schedule | s.24, 29 | not in textbook | [aes.md](sources/aes.md) p.6–7 |
| Why AES is considered secure | s.30 | [§6.5](../../book/06-symmetric-key-cryptography.md) | — |
| ECB mode | (not on slides) | [§6.6](../../book/06-symmetric-key-cryptography.md), [§6.9](../../book/06-symmetric-key-cryptography.md) | [solutions](sources/solutions-stallings-brown.md) Problem 2.1 |
| CBC mode, IV | s.32-34 | [§6.6, §6.7, §6.9](../../book/06-symmetric-key-cryptography.md) | quiz Q6 |
| CTR mode / nonce | (not on slides) | [§6.6, §6.7, §6.8, §6.9](../../book/06-symmetric-key-cryptography.md) | — |
| Padding (PKCS#7) | s.22 (mention) | [§6.8](../../book/06-symmetric-key-cryptography.md) | — |
| IV reuse | s.32 | [§6.9](../../book/06-symmetric-key-cryptography.md) | [rfc9771.md](sources/rfc9771.md) §4.3.7 (nonce misuse) |
| Stream cipher | — | [§9.5](../../book/09-pseudorandom-number-generators.md) | [aes.md](sources/aes.md) p.7 (§20.4) |
| Malleability / CBC bit flipping | s.34 | [§6.6](../../book/06-symmetric-key-cryptography.md) (OFB tampering remark) | — |
| Hash function definition | s.37-38 | [§7.1](../../book/07-cryptographic-hashes.md) | [solutions](sources/solutions-stallings-brown.md) RQ 2.5 |
| Pre-image / 2nd pre-image / collision resistance | s.39 | [§7.2](../../book/07-cryptographic-hashes.md) | [solutions](sources/solutions-stallings-brown.md) Problem 2.6; quiz Q1 |
| Birthday bound (2^(n/2)) | — | not in textbook | [solutions](sources/solutions-stallings-brown.md) Problem 2.6 |
| Hash algorithms MD5/SHA-1/SHA-2/SHA-3, length extension | s.38 (SHA-1 style digests) | [§7.3](../../book/07-cryptographic-hashes.md) | — |
| Password hashing | s.40-42 | [§14.6, §14.7](../../book/14-passwords.md) | quiz Q3 |
| Salting | s.43 | [§14.8](../../book/14-passwords.md) | quiz Q4 |
| MAC definition & properties | s.44-45 | [§8.1–8.3](../../book/08-message-authentication-codes-macs.md) | — |
| MACs are not confidential | s.44 | [§8.6](../../book/08-message-authentication-codes-macs.md) | — |
| HMAC | s.46-47 | [§8.5](../../book/08-message-authentication-codes-macs.md) | — |
| Time-based token (TOTP) | s.48 | not in textbook (2FA only mentioned [§14.3](../../book/14-passwords.md)) | — |
| Authenticated encryption, Encrypt-then-MAC vs MAC-then-Encrypt | s.49-50 | [§8.7](../../book/08-message-authentication-codes-macs.md) | — |
| AEAD (Seal/Open, associated data, FAIL) | s.35, 49 | [§8.8](../../book/08-message-authentication-codes-macs.md) | [rfc9771.md](sources/rfc9771.md) §3, §4.2 |
| AES-GCM, ChaCha20-Poly1305 | s.49 | [§8.8](../../book/08-message-authentication-codes-macs.md) (GCM only) | [rfc9771.md](sources/rfc9771.md) §4.3.7 |
| Key commitment, nonce-misuse resistance (AES-GCM-SIV) | — | not in textbook | [rfc9771.md](sources/rfc9771.md) §4.3.3, §4.3.7 |
| Replay attack | s.49 | [§5.9](../../book/05-introduction-to-cryptography.md), [§31.2](../../book/31-tls.md) | — |
| Availability (crypto doesn't help) | s.2, 51 | — | — |

## Assigned reading and exercises

**Required reading (Berkeley)**: Chapters 5, 6.2, 6.3, 6.4, 6.6 (only ECB, CBC and CTR), 6.8, 6.9, 7, 8.1, 8.2, 8.3, 8.5, 8.6
- [Ch. 5 Introduction to Cryptography](../../book/05-introduction-to-cryptography.md) (whole chapter)
- [Ch. 6 Symmetric-Key Cryptography](../../book/06-symmetric-key-cryptography.md): §6.2 XOR, §6.3 OTP, §6.4 Block ciphers, §6.6 Modes (ECB/CBC/CTR only — skip CFB/OFB), §6.8 Padding, §6.9 IV reuse. (§6.1 IND-CPA, §6.5, §6.7 not assigned)
- [Ch. 7 Cryptographic Hashes](../../book/07-cryptographic-hashes.md) (whole chapter)
- [Ch. 8 MACs](../../book/08-message-authentication-codes-macs.md): §8.1, §8.2, §8.3, §8.5 HMAC, §8.6. (§8.4 AES-EMAC, §8.7 Authenticated encryption, §8.8 AEAD not assigned — but slides 35, 49, 50 cover them)

**Extra reading**: AES from Stallings → [sources/aes.md](sources/aes.md). AEAD properties → [sources/rfc9771.md](sources/rfc9771.md).

**Exercises** (Stallings & Brown ch. 2, text in [stallings/exercises.md](../../stallings/exercises.md); solutions in [sources/solutions-stallings-brown.md](sources/solutions-stallings-brown.md)):
- Review Q **2.1** — "How is cryptanalysis different from brute-force attack?" → cryptanalysis exploits the algorithm's structure + knowledge of plaintext/known pairs; brute force tries every key.
- Review Q **2.5** — "What is one-way hash function?" → variable-size input, fixed-size digest, no secret key (unlike a MAC); length padding.
- Problem **2.1** — "…electronic codebook (ECB) mode. Explain this mode. Mention a scenario where it cannot be applied. Explain briefly why it is not a secure mode of encryption." → C = E_k(m1)‖…‖E_k(mp); can't be applied directly when length isn't a multiple of block size; equal plaintext blocks → equal ciphertext blocks.
- Problem **2.6** — "Suppose H(M) is a cryptographic hash function … H outputs 16-bit hash values. How many random messages would be required to find two different messages M and M' such that H(M) = H(M')." → the three resistance properties; **2^8 = 256** messages (birthday bound 2^(n/2); the extracted solution text shows "28", meaning 2⁸).
- Extra: Problem **2.7** — toy tetragraph hash (tth): compute hash of "I leave twenty million dollars to my friendly cousin Bill." → **BFQG**; collision: `AYHGD` followed by 43 `A`s (48 letters).

**Mono-alphabetic substitution challenge** (course-README, slide 15): solve with frequency analysis; "QVS" = THE. (our answer) The plaintext is the opening of *Fear and Loathing in Las Vegas*: "WE WERE SOMEWHERE AROUND BARSTOW ON THE EDGE OF THE DESERT WHEN THE DRUGS BEGAN TO TAKE HOLD…".

## Quiz

From [sources/symmetric-crypto.md](sources/symmetric-crypto.md) — no answers are marked in the file; all answers are (our answer).

| # | Question | Answer | Ref |
|---|---|---|---|
| 1 | "security" hashes to 8eec7bc462aa1; given 8eec7bc462aa2, to find the word we need to… | **There is no easy way to find the corresponding word** (pre-image resistance; similar inputs/outputs are unrelated) (our answer) | s.38-39; [§7.2](../../book/07-cryptographic-hashes.md) |
| 2 | Which statement is FALSE about symmetric encryption? | **"Its algorithms must be kept secret"** — false by Kerckhoffs' principle (the other three are true) (our answer) | s.7, 32; [§5.8](../../book/05-introduction-to-cryptography.md) |
| 3 | Passwords are stored as hashes to preserve… | **Confidentiality** (of the passwords if the DB leaks) (our answer) | s.40-41; [§14.6–14.7](../../book/14-passwords.md) |
| 4 | Salting is used to make… | **Pre-computation attacks impractical** (not brute force impossible) (our answer) | s.43; [§14.8](../../book/14-passwords.md) |
| 5 | OTP is theoretically unbreakable, but it requires… | **Keys as long as plaintext** (our answer) | s.18; [§6.3](../../book/06-symmetric-key-cryptography.md) |
| 6 | CBC provides… | **Arbitrary-length encryption from fixed-length key** (our answer) | s.32-33; [§6.6](../../book/06-symmetric-key-cryptography.md) |

## Gaps and pitfalls

- **AES internals** (S-box, ShiftRows, MixColumns, AddRoundKey, key schedule, round count) are only in the slides + Stallings [aes.md](sources/aes.md); the Berkeley book treats AES as a black box. Remember: last round has no MixColumns; 10 rounds for AES-128 with 11 round keys K0…K10; AddRoundKey is the only key-dependent step.
- **Confusion/diffusion**, Caesar brute force, mono-alphabetic substitution & frequency analysis are slides-only.
- **Modes**: slides only show CBC, but the reading assigns ECB, CBC **and CTR** — know all three (equations, parallelisability, padding needs, IV-reuse consequences: CBC leaks common prefix, CTR = OTP reuse).
- **CBC bit flip (s.34)**: flipping a bit in C_i garbles the whole P_i and flips the *same* bit in P_{i+1}; decryption does **not** fail (unless padding becomes invalid) and the receiver cannot tell → encryption ≠ integrity. Need MAC/AEAD.
- **HMAC formula on s.47** is written as ℋ(k⊕const1) | ℋ(k⊕const2 | m) — a simplification. Correct (book §8.5): HMAC = H((K'⊕opad) ‖ H((K'⊕ipad) ‖ M)), opad = 0x5c…, ipad = 0x36…. The outer hash takes the inner hash as input — it is nested, not concatenated.
- **Notation**: slides use ℰ(m,k), 𝒟(c,k), mac(m,k), ver(tag,m,k); book uses E_K(M), D_K(C), F(K,M) / MAC_K(M). Slides say "Vernam cipher"/"perfect secrecy"; book says "one-time pad"/"information-theoretically secure". Slides call the 2nd security property "pre-image resistance (one-way)"; book "one-way / preimage resistant". Book also calls CTR's IV a "nonce".
- Slide 7's "security" condition (wrong key doesn't decrypt) is **not** a real security definition — book's IND-CPA (§6.1) is.
- **Implication direction** (s.39): collision resistance ⇒ second pre-image resistance (book §7.2 states this). Don't reverse it.
- **MACs give no confidentiality** (s.44, §8.6); hashes are unkeyed and give integrity only if the digest is obtained over a trusted channel.
- **AEAD limits** (s.49): no replay/ordering protection, no metadata privacy, no availability. Nonce reuse in AES-GCM destroys both confidentiality and integrity (§8.8; RFC 9771 §4.3.7).
- **Encrypt-then-MAC** is the recommended order (§8.7); MAC-then-encrypt enabled padding-oracle attacks; use different keys for Enc and MAC.
- **Salt** is public and stored next to the hash; it defeats precomputed/rainbow tables and amortised attacks, it does *not* make brute force of one password impossible (quiz Q4 trap). Book additionally requires a **slow** hash (§14.8) — slides only show salting.
- Birthday bound (2^(n/2) for collisions) is needed for Stallings Problem 2.6 but is not in the Berkeley book.
- Slide 16 typo: "c = km ⊕ k" should read c = m ⊕ k.
- Reading assigns §8.1-8.3, 8.5, 8.6 but slides also cover §8.7–8.8 (authenticated encryption/AEAD) — study them too.
