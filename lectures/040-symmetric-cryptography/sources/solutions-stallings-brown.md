# Solutions - Stallings Brown.pdf

> Raw text extracted from `Solutions - Stallings Brown.pdf` (2 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
Solutions – Symmetric Crypto
Ques on 2.1:
   -   How is cryptanalysis diﬀerent from brute-force a ack?

Answer:

Cryptanalysis, one of the approaches to a ack symmetric encryp on, relies on the nature of the
encryp on algorithm plus some knowledge of the general characteris cs of the plaintext or even
some sample plaintext-ciphertext pairs.

Brute-force a ack, on the other hand, tries every possible key on a piece of ciphertext un l an
intelligible transla on into plaintext is obtained.



Ques on 2.5:
   -   What is one-way hash func on?

Answer:

One-way hash func on is an alterna ve to Message Authen ca on Code (MAC). Like MAC, oneway
hash func on too accepts a variable-size message as input and produces a ﬁxed-size message
digest as output. It diﬀers from MAC in several aspects, for instance, it does not take a secret key
as input like MAC. Moreover, the messages are typically padded out to an integer mul ple of some
ﬁxed length (e.g., 1024 bits) and the padding includes the value of the length of the original
message in bits. The length ﬁeld is a security measure to increase the diﬃculty for an a acker to
produce an alterna ve message with the same hash value.



Problem 2.1:
   a. Typically, in prac ce, the length of the message is greater than the block size of the
      encryp on algorithm. The simplest approach to handle such encryp on is known as
      electronic codebook (ECB) mode. Explain this mode. Men on a scenario where it cannot be
      applied. Explain brieﬂy why it is not a secure mode of encryp on.

Answer:

   a. Divide the message M into p blocks (m1, m2, … , mp) of n-bit each and apply the same
      encryp on algorithm E with the same key k. The corresponding ciphertext C will be
      produced by appending the outputs of E, i.e., C = Ek(m1)||Ek(m2)||…||Ek(mp).
```

## Page 2

```text
   b. If the message length is not the mul ple of block length the ECB mode cannot be applied.
   c. The main ﬂaw of the ECB encryp on is that it can reveal informa on about the plaintext by
      merely observing ciphertexts. Speciﬁcally, the problem with ECB mode is that encryp ng
      the same of plaintext using ECB mode always produces the same block of ciphertext. This
      can allow an a acker to detect whether two messages are same or diﬀerent.



Problem 2.6:
   b. Suppose H(M) is a cryptographic hash func on that maps a message of an arbitrary bit
      length on to an n-bit hash value. Brieﬂy explain the primary security requirements of the
      hash func on H. Assume that H outputs 16-bit hash values. How many random messages
      would be required to ﬁnd two diﬀerent messages M and M’ such that H(M) = H(M’).

Answer:

1. There are three main security requirements of hash func ons:
    a. Pre-image resistance: For any given hash value h, it is computa onally infeasible to ﬁnd x
       such that H(x) = h.
    b. b. Second pre-image resistance: For any given message x, it is computa onally infeasible to
       ﬁnd x' such that x ≠ x' and H(x) = H(x').
   c. c. Collision resistance: It is computa onally infeasible to ﬁnd any two messages x and x'
       such that x ≠ x' with H(x) = H(x').
2. The number of messages required will be 28, with high probability.


Problem 2.7
Exercise with the toy tetragraph hash ( h). Refer to the pdf for the full descrip on.

   a. Draw ﬁgures of the overall h logic and the compression func on logic.
   b. Calculate the hash func on for the 48-le er message “I leave twenty million dollars to my
      friendly cousin Bill.”
   c. To demonstrate the weakness of h, ﬁnd a 48-le er block that produces the same hash as
      that just derived. Hint: Use lots of As

Answer:

   a. N/A.
   b. BFQG
   c. Simple algebra is all you need to generate a result:
      AYHGDAAAAAAAAAAAAAAAAAAA
      AAAAAAAAAAAAAAAAAAAAAAAA
```
