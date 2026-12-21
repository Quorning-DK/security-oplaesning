# Lecture 4: Asymmetric Cryptography (15/09)

Folder `050-asymmetric-cryptography`. Slide refs below use the prefix **asym s.N** (= `sources/asymmetric-cryptography-slides.md`, "## Slide N").

- **Files**:
  - [sources/asymmetric-cryptography-slides.md](sources/asymmetric-cryptography-slides.md) — main lecture slides (22 slides): group theory, cyclic groups, DH, asymmetric encryption, ElGamal, digital signatures.
  - [sources/asym-crypto.md](sources/asym-crypto.md) — Mentimeter quiz (8 pages; pages 1-2 are course-status polls, 3-7 quiz questions, 8 leaderboard). No answers given.
  - [sources/solution-asym-exercises.md](sources/solution-asym-exercises.md) — solutions to the group-theory and Diffie-Hellman exercises plus Stallings 2.5, 2.9, 2.11.
  - [sources/b02.md](sources/b02.md) — required reading: T. ElGamal, "A Public Key Cryptosystem and a Signature Scheme Based on Discrete Logarithms", IEEE Trans. IT-31(4), 1985 (4 pages): ElGamal encryption (§II), ElGamal signature (§III), attacks (§IV), properties/comparison (§V).
  - [course-README.md](course-README.md) — course page (reading list, exercises, material links).

## Overview of the pensum

- **Abelian group** definition (closure, identity, inverse, associativity, commutativity), order of a group; additive vs. multiplicative notation; group exponentiation. Be able to *prove* something is / is not a group (e.g. (ℤ,+) yes; (ℤ,×), (ℕ,+), lists with concatenation no).
- **Cyclic groups and generators**: ⟨g⟩ = {g⁰, g¹, …}; g is a generator if ⟨g⟩ = G. Worked example (ℤ*₅, ·) with generator 2.
- **(ℤ*ₚ, ·)**: multiplicative group mod a prime p — the setting for DH and ElGamal.
- **Why asymmetric crypto**: limitations of symmetric crypto (keys must be pre-shared; one key per pair of agents; how to share over an insecure network) → key distribution is the main motivation.
- **Diffie-Hellman key exchange**: protocol (g^x, g^y, shared g^xy), and the hardness assumptions **DL**, **CDH**, **DDH**. Be able to compute small examples by hand/computer (exercise: (ℤ/241ℤ)*, g = 7).
- DH is only secure against a **passive** eavesdropper; it is vulnerable to **man-in-the-middle** without authentication (book §10.6).
- **Asymmetric encryption** definition: public/private key pair, correctness 𝒟(ℰ(m,pk),k) = m; slower than symmetric; typical key lengths 256 (ECC) to 3072 (RSA) bits.
- **ElGamal encryption**: = DH with a long-term public key g^x plus a fresh ephemeral g^y; c = g^xy·m mod p; decrypt by dividing by (g^y)^x. Public key is reusable; ciphertext is twice the message size.
- **Digital signatures**: KeyGen/Sign/Verify, correctness ver(sign(m,sk),m,vk) = true; give integrity + authenticity but **no confidentiality**.
- **Signatures vs. MACs**: only the signer can sign (signer ≠ verifier), publicly verifiable, non-repudiation / legally binding. Stallings 2.5 tests exactly this.
- **Hash-then-sign**: sign H(M) rather than M; verify by recomputing H(M) and comparing.

## Slide-by-slide map

| Slides | Topic | Textbook section(s) | Notes |
|---|---|---|---|
| 1-3 | Title, plan (group theory → DH, ElGamal, signatures), motivation ("In math we trust" image) | – | Slide 3 is an image only. |
| 4-5 | Why group theory: abstraction; abstract group ops vs. elliptic-curve point representation (secp256k1) vs. concrete numbers | not in textbook (slides only; Wikiversity group-theory intro in README). EC mentioned in [§10.4](../../book/10-diffie-hellman-key-exchange.md) | Book never defines groups. |
| 6-7 | (Abelian) group axioms, order; additive vs. multiplicative notation, identity 0/1, inverse −g / g⁻¹, exponentiation m·a / aᵐ | not in textbook (slides + Wikiversity) | |
| 8 | In-class quiz: which is a group? | not in textbook | Answer: C (ℤ,+). See Quiz below. |
| 9-11 | Cyclic groups, generator, ⟨g⟩; example (ℤ*₅,·) with closure table, identity, inverses, generator 2 | generator only briefly: [§10.2](../../book/10-diffie-hellman-key-exchange.md) (footnote 1 in §10.3) | Book's footnote: g generator if every 1 ≤ a ≤ p−1 equals some gᵏ. |
| 12-13 | Asymmetric crypto intro; limitations of symmetric crypto (key per pair, how to share key) | [§10](../../book/10-diffie-hellman-key-exchange.md) (chapter intro), [§11.1](../../book/11-public-key-encryption.md) | |
| 14-15 | Diffie-Hellman key exchange; DL, CDH, DDH assumptions | [§10.1](../../book/10-diffie-hellman-key-exchange.md), [§10.2](../../book/10-diffie-hellman-key-exchange.md), [§10.3](../../book/10-diffie-hellman-key-exchange.md); CDH stated in [§11.2](../../book/11-public-key-encryption.md) | Names "CDH"/"DDH" are slides only. MITM attack on DH: [§10.6](../../book/10-diffie-hellman-key-exchange.md) (not on slides). |
| 16 | Asymmetric encryption: definition, correctness, security, examples, key lengths, speed | [§11.1](../../book/11-public-key-encryption.md), [§11.2](../../book/11-public-key-encryption.md), [§11.3](../../book/11-public-key-encryption.md) (RSA), [§10.5](../../book/10-diffie-hellman-key-exchange.md) (key-length equivalence), [§11.6](../../book/11-public-key-encryption.md) (slow → session keys) | |
| 17-18 | ElGamal encryption (abstract flow, then concrete g^x / g^y / c = g^xy·m) | [§11.4](../../book/11-public-key-encryption.md); original paper [sources/b02.md](sources/b02.md) §II | Roles swapped vs. book (see pitfalls). |
| 19 | Digital signature definition: KeyGen, sign, ver, correctness; integrity+authenticity, no secrecy | [§12.1](../../book/12-digital-signatures.md) | |
| 20-21 | Why not just use a MAC? only signer can sign, signer ≠ verifier, legally binding | [§12.1](../../book/12-digital-signatures.md) (signature = "public-key version of MACs"); MACs in [§8.1-8.3](../../book/08-message-authentication-codes-macs.md) | Non-repudiation not named in the book; Stallings 2.5. |
| 22 | Hash-then-sign diagram: h = H(M), {h}Kpri; verify D(Kpub,{h}) = h' and compare | [§12.2](../../book/12-digital-signatures.md), [§12.4](../../book/12-digital-signatures.md) (RSA signatures), [§12.5](../../book/12-digital-signatures.md) (security / hash collisions) | Slide uses "encrypt hash with private key" (RSA-style intuition). |

## Concept → where to read

| Concept | Slides | Textbook | Other source in this folder |
|---|---|---|---|
| Group / abelian group axioms | asym s.6 | not in textbook | solution-asym-exercises p.1-2; Wikiversity link in README |
| Order of a group | asym s.6, s.10 | not in textbook | – |
| Additive vs. multiplicative notation | asym s.7 | not in textbook (ECDH uses additive a·G in [§10.4](../../book/10-diffie-hellman-key-exchange.md)) | – |
| Identity / neutral element, inverse | asym s.6-7, s.11 | not in textbook | solution-asym-exercises p.1-2 |
| Group exponentiation / repeated squaring | asym s.5, s.7 | [§10.2](../../book/10-diffie-hellman-key-exchange.md) (repeated squaring mentioned) | solution-asym-exercises p.2 (§3) |
| Non-groups ((ℤ,×), (ℕ,+), lists) | asym s.8 | not in textbook | solution-asym-exercises p.2 (§2) |
| Cyclic group, generator ⟨g⟩ | asym s.9-11 | [§10.3](../../book/10-diffie-hellman-key-exchange.md) footnote 1 (generator only) | asym-crypto quiz p.3-4 |
| (ℤ*ₚ, ·) multiplicative group mod p | asym s.11 | [§10.2](../../book/10-diffie-hellman-key-exchange.md), [§10.3](../../book/10-diffie-hellman-key-exchange.md) (implicitly) | b02 p.1 |
| Fermat's little theorem / Euler's theorem | asym s.10 | Euler's theorem in [§12.3](../../book/12-digital-signatures.md) | – |
| Elliptic-curve groups (secp256k1) | asym s.5 | [§10.4](../../book/10-diffie-hellman-key-exchange.md) | – |
| Limitations of symmetric crypto / key distribution | asym s.13 | [§10](../../book/10-diffie-hellman-key-exchange.md) intro, [§11.1](../../book/11-public-key-encryption.md) | asym-crypto quiz p.5 |
| One-way function | asym s.15 (implicit) | [§10.2](../../book/10-diffie-hellman-key-exchange.md) | – |
| Discrete logarithm (DL) problem | asym s.15 | [§10.2](../../book/10-diffie-hellman-key-exchange.md), [§11.2](../../book/11-public-key-encryption.md) | b02 p.1 (p−1 needs a large prime factor) |
| Computational DH (CDH) | asym s.15 | [§10.3](../../book/10-diffie-hellman-key-exchange.md), [§11.2](../../book/11-public-key-encryption.md) (stated, not named) | – |
| Decisional DH (DDH) | asym s.15 | not in textbook (slides only) | – |
| Diffie-Hellman key exchange | asym s.14-15 | [§10.1](../../book/10-diffie-hellman-key-exchange.md), [§10.3](../../book/10-diffie-hellman-key-exchange.md) | solution-asym-exercises p.2-3 (§4); asym-crypto quiz p.6 |
| Elliptic-curve DH | asym s.16 (ECC example) | [§10.4](../../book/10-diffie-hellman-key-exchange.md) | – |
| Security levels / key lengths | asym s.16 | [§10.5](../../book/10-diffie-hellman-key-exchange.md) | b02 p.3-4 (§V comparison to RSA) |
| MITM attack on DH | – (not on slides) | [§10.6](../../book/10-diffie-hellman-key-exchange.md), [§13.1](../../book/13-certificates.md) | – |
| Public / private key, asymmetric encryption definition | asym s.16 | [§11.1](../../book/11-public-key-encryption.md) | – |
| Trapdoor one-way function | – | [§11.2](../../book/11-public-key-encryption.md) | – |
| RSA (encryption) | asym s.16 (example only) | [§11.3](../../book/11-public-key-encryption.md) | b02 p.1 (RSA relies on factoring) |
| ElGamal encryption | asym s.17-18 | [§11.4](../../book/11-public-key-encryption.md) | b02 §II (p.1-2) |
| Ephemeral key / fresh randomness per message | asym s.18 (y) | [§10](../../book/10-diffie-hellman-key-exchange.md) intro, [§11.4](../../book/11-public-key-encryption.md) | b02 §V.A (k must not be repeated) |
| Public key distribution / authenticity of pk | – | [§11.5](../../book/11-public-key-encryption.md), [ch. 13](../../book/13-certificates.md) | – |
| Session keys / hybrid encryption | asym s.16 ("slower than symmetric") | [§11.6](../../book/11-public-key-encryption.md) | Stallings 2.9 solution (key exchange use) |
| Digital signature (KeyGen, Sign, Verify) | asym s.19 | [§12.1](../../book/12-digital-signatures.md) | asym-crypto quiz p.7 |
| Signature vs. MAC | asym s.20-21 | [§12](../../book/12-digital-signatures.md) intro, [§8.2-8.3](../../book/08-message-authentication-codes-macs.md) | Stallings 2.5 solution (solution-asym-exercises p.3) |
| Non-repudiation / legally binding | asym s.21 | not in textbook (Stallings ch. 2) | Stallings 2.5 c-d solution |
| Signatures give no confidentiality | asym s.19 | [§12.1](../../book/12-digital-signatures.md) | Stallings 2.11 solution (p.4) |
| Hash-then-sign | asym s.22 | [§12.2](../../book/12-digital-signatures.md), [§12.4](../../book/12-digital-signatures.md) | – |
| RSA signatures | – | [§12.3](../../book/12-digital-signatures.md), [§12.4](../../book/12-digital-signatures.md) | – |
| Signature security (existential unforgeability game) | – | [§12.5](../../book/12-digital-signatures.md) | – |
| ElGamal signature scheme | – | not in textbook | b02 §III-IV (p.2-3) |
| Three uses of public-key crypto (encrypt, sign, key exchange) | asym s.2 | [§10](../../book/10-diffie-hellman-key-exchange.md)-[§12](../../book/12-digital-signatures.md) | Stallings 2.9 solution (p.4) |

## Assigned reading and exercises

**Required reading** (from course-README):
- Berkeley §10.1, §10.2, §10.3, §10.6 → [book/10-diffie-hellman-key-exchange.md](../../book/10-diffie-hellman-key-exchange.md)
- Berkeley §11.1, §11.4 → [book/11-public-key-encryption.md](../../book/11-public-key-encryption.md)
- Berkeley §12.1 → [book/12-digital-signatures.md](../../book/12-digital-signatures.md)
- Wikiversity: Introduction to group theory — https://en.wikiversity.org/wiki/Introduction_to_group_theory (external, not in repo)
- ElGamal paper (B02.pdf) → [sources/b02.md](sources/b02.md)

**Extra reading**: W. Diffie and M. Hellman, "New directions in cryptography", IEEE Trans. IT-22(6), 1976 — https://caislab.kaist.ac.kr/lecture/2010/spring/cs548/basic/B08.pdf (external, not in repo).

**Exercises** (solutions in [sources/solution-asym-exercises.md](sources/solution-asym-exercises.md)):
- *Group theory*: show (ℤ,+), 16-bit strings with XOR, and {0..19} with addition mod 20 are groups (neutral element & inverse) → solution p.1-2 §1. Show (ℤ,×) and lists with concatenation are not groups → p.2 §2. Implement an abstract group interface, integers/+ and 16-bit/XOR, test group laws, generic exponentiation → p.2 §3 (description only).
- *Diffie-Hellman* in (ℤ/241ℤ)*, g = 7 → p.2-3 §4:
  1. a = 237, b = 9 → A = 26, B = 85, shared secret **s = 148** (verified).
  2. Observed A = 26, B = 85 → same as (1), **s = 148**.
  3. Observed A = 44, B = 201 → brute-force DL: a = 165, b = 108, **s = 177** (verified).
- *Stallings & Brown* (text in [stallings/exercises.md](../../stallings/exercises.md)):
  - **Problem 2.5**: "compare the security services that are provided by digital signatures (DS) and message authentication codes (MAC)… a. (Message integrity) … b. (Replay) … c. (Sender authentication with cheating third party) … d. (Authentication with Bob cheating)". Solution p.3: (a) both detect; (b) neither (use timestamps); (c) DS: verify with each party's public key; MAC: only the true key holder can prove it; (d) DS: Alice makes Bob show the signed message, verifiable with Alice's key — non-repudiation; MAC: cannot be resolved (Bob could have made it).
  - **Review question 2.9**: "List and briefly define three uses of a public-key cryptosystem." Solution p.4: encryption/decryption, digital signature, key exchange.
  - **Review question 2.11**: "Do digital signatures provide confidentiality?" Solution p.4: No.

## Quiz

From [sources/asym-crypto.md](sources/asym-crypto.md) (no answers given) and in-slide quiz asym s.8. All answers are **(our answer)**.

| # | Question | Answer | Ref |
|---|---|---|---|
| s.8 | Which one is a group? A) (ℕ,+) B) (ℤ*,×) C) (ℤ,+) D) (ℤ*,+) | **C** (ℤ,+). A: no inverses; B: no multiplicative inverses (2·x = 1); D: not closed (1+(−1)=0) and no identity. (our answer) | asym s.6, s.8; solution p.1-2 |
| p.3 | Cyclic groups allow one to work with: finite sets / infinite sets / multiplicative group generators / additive group generators | **Finite sets** — the lecture defines cyclic groups over a finite group of order q, generated by one element. (our answer; ambiguous — cyclic groups can also be infinite, e.g. (ℤ,+), and generators can be written either way) | asym s.10 |
| p.4 | By applying the operation to a generator multiple times we obtain: identity / inverse of identity / the generator itself / all elements in the group | **All elements in the group** (our answer) | asym s.10-11 |
| p.5 | Asymmetric encryption is generally preferred over symmetric when the concern is: performance / key distribution / confidentiality / availability | **Key distribution** (asymmetric is slower; both give confidentiality) (our answer) | asym s.13, s.16; [§11.1](../../book/11-public-key-encryption.md), [§11.6](../../book/11-public-key-encryption.md) |
| p.6 | DH key exchange solves the problem of: finding cyclic groups / generating a key from public information / exchanging confidential messages / message authenticity | **Generate a key from public information** (slide 14's stated goal; DH gives no authenticity) (our answer) | asym s.14; [§10.3](../../book/10-diffie-hellman-key-exchange.md), [§10.6](../../book/10-diffie-hellman-key-exchange.md) |
| p.7 | Digital signatures are: faster than MAC / used for authentication / used for secrecy / used for key exchange | **Used for authentication** (our answer) | asym s.19; [§12.1](../../book/12-digital-signatures.md) |

(Pages 1-2 are course-status polls; page 8 is the leaderboard.)

## Gaps and pitfalls

- **Group theory is slides-only.** The Berkeley book never defines groups, abelian groups, order, cyclic groups or additive/multiplicative notation; use the slides (s.6-11), the exercise solutions and the Wikiversity link.
- **DDH and the names CDH/DL** (s.15) are slides-only; the book only says computing g^ab from g^a, g^b is "closely related to the discrete log problem" (§10.3) and states the CDH assumption without naming it (§11.2).
- **MITM on DH** (§10.6) is required reading but is *not* on the slides — classic exam question: unauthenticated DH is only secure against a passive eavesdropper; fix with signatures/certificates.
- **ElGamal roles swapped**: slides (s.18) — Alice is the receiver with private x and public g^x, Bob encrypts with fresh y and sends (g^y, c = g^xy·m). Book §11.4 — Bob is the receiver with b, B = g^b, Alice sends (g^r, m·B^r); decrypt R^−b·S. Paper B02 uses y_B = α^x_B, k, (c1, c2). Same scheme, different letters.
- **Range of exponents**: slides pick x ∈ ℤ*ₚ = {1..p−1}; book picks a ∈ {0..p−2} or 1..p−2. Not important but can confuse.
- **Slide 10 cites "Fermat's little theorem" for g^q = 1** in a general finite group of order q; strictly this is Lagrange's theorem (Fermat is the special case ℤ*ₚ, q = p−1). The book only has Euler's theorem (§12.3).
- **Slide 16 notation**: k is the *private* key and pk its "inverse" public key; the "security" line (any other key k' fails to decrypt) is an informal slide-only definition, not IND-CPA. The book notes textbook RSA and simplified ElGamal are **not** IND-CPA/semantically secure (§11.3-11.4).
- **Slide 16 lists DH as an encryption example** — DH is key exchange, not encryption (quiz p.6 tests this). ElGamal = DH + multiplying m by the shared key.
- **Slide 22 describes signing as "E(K_pri, h)"** (encrypt hash with private key). That is RSA-specific intuition; the general/correct view is Sign/Verify (§12.1). Do not say "signing = encryption with private key" generally. The 128-bit hash in the figure is dated (MD5-size).
- **Signatures ≠ confidentiality** (Stallings 2.11, quiz p.7); **MACs ≠ non-repudiation** (Stallings 2.5d) — both frequent exam traps. Neither MAC nor DS prevents replay (2.5b) — needs timestamps/nonces.
- Solution to Stallings 2.5c has a typo: "challenge both, Oscar and Bob" should read "Oscar and Alice".
- **ElGamal signature scheme** (paper §III) is only in B02, not in the book or slides; the book only covers RSA signatures (§12.2-12.4), which are not on the slides.
- Required reading lists §10.6 and §12.1 only; §11.2 (trapdoor functions), §11.5-11.6 (key distribution, session keys) and §12.2-12.5 are not assigned but explain slide 16 and 22.
