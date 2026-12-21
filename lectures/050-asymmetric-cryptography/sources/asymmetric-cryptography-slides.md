# asymmetric-cryptography-slides.pdf

> Raw text extracted from `asymmetric-cryptography-slides.pdf` (22 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
 Asymmetric
Cryptography
```

## Slide 2

```text
Plan
• Group Theory

• Asymmetric cryptography for Confidentiality and Integrity and
  Authenticity
   • Diffie-Hellman Key Exchange
   • El Gamal
   • Digital signature
```

## Slide 3

```text
Motivation
```

## Slide 4

```text
 Group
Theory Theory

Mentimeter
```

## Slide 5

```text
Group Theory: Why?                      Abstract group (many operations):
                                        g · g=g2, ga · gb=ga+b, h=gt, ha=gt*a
• Abstraction makes our lives easier!   gm · hr=c, c=gm+t*r

                                        Group Representation for an elliptic
                                        curve point (secp256k1):
                                        g=(x,y) such that y2 = x3 + 7 mod
                                        11579208923731619542357098500868790785326
                                        9984665640564039457584007908834671663


                                        Concrete Numbers for an element:
                                        x=
                                        (55066263022277343669578718895168534326250
                                        603453777594175500187360389116729240)
                                        y=
                                        (32670510020758816978083085130507043184471
                                        273380659243275938904335757337482424)
```

## Slide 6

```text
(Abelian) Groups
• An abelian group is a pair (G, ◦) where G is a set and a binary
  operation ◦ defined on G such that:
   • (Closure) For all g, hÎG, g◦h is in G
   • There is an identity eÎG such that e◦g=g for gÎG
   • Every gÎG has an inverse hÎG such that h◦g = e
   • (Associativity) For all f, g, hÎG, f◦(g◦h) = (f◦g)◦h
   • (Commutativity) For all g, hÎG, g◦h = h◦g

• The order of a finite group G is the number of elements in G
```

## Slide 7

```text
 Group Operation
• The group operation can be written additively or multiplicatively
   • I.e., instead of g◦h, write g+h or g · h=gh
   • Does not mean that the group operation corresponds to (integer) addition or
     multiplication

• Identity denoted by 0 or 1, respectively
   • In multiplicative groups, identity can also be written g0
• Inverse of g denoted by –g or g-1, respectively
• Group exponentiation: m · a or am, respectively
```

## Slide 8

```text
Quiz: Which one is a group?
 • A) natural numbers under addition (ℕ, +)
 • B) non-zero integers under multiplication (ℤ*, ×)
 • C) integers under addition (ℤ, +)
 • D) non-zero integers under addition (ℤ*, +)
```

## Slide 9

```text
Cyclic Groups
 Cyclic groups
```

## Slide 10

```text
Cyclic Groups

• Let (G, ·) be a finite group of order q (written multiplicatively).
• Let g be some element of G.
• Consider the set <g> = {g0, g1, …}.
• We know gq = 1 = g0,(Fermat’s little theorem) so the set has ≤ q elements.
• If the set <g> has q elements (all elements in the group), then we say g
  is a generator of (G, ·).
• A generator g “generates” all elements in the group when the group
  operation is applied to itself multiple times.
• If a group has a generator, then we say this is a cyclic group.
```

## Slide 11

```text
Example: Multiplicative Group over positive
non-zero Integers modulo a prime p (ℤ p, ·)
                                     *

• ℤ*p is the set of positive non-zero integers modulo p: {1,…,p-1}
   • Remember that “a mod b” means the remainder of the division of a by b.
• The operation in this group is multiplication mod p, denoted by ·
• Concrete example (but useless for cryptography) (ℤ*5, ·) :
   • ℤ*5={1,2,3,4}
   • Closure: 1·1=1, 1·2=2, 1·3=3, 1·4=4, 2·2=4, 2·3=1, 2·4=3, 3·3=4, 3·4=2, 4·4=1
   • Identity: 1 (property of integer multiplication), or 10=1, 20=1, 30=1, 40=1
   • Inverse: 1·1=1, 2·3=1, 4·4=1, also expressed as 1-1=1, 2-1=3, 3-1=2, 4-1=4
   • Associativity and commutativity: properties of integer multiplication
   • Generator: 2 (notice that 21=2, 22=2·2=4, 23=2·2·2=3, 24=2·2·2·2=1)
```

## Slide 12

```text
Asymmetric Cryptography
confidentiality and authentication
                                     Source: pinterest
```

## Slide 13

```text
Limitations of symmetric cryptography
• Sender and Receiver should meet in person and choose k

• Need a key for each pair of agents who want to
  communicate securely

• How to share a secret key securely between two agents
  over an insecure network?
```

## Slide 14

```text
Diffie-Hellman Key Exchange
Goal: generate a secret key from public information

    Alice                                                        Bob
    1. choose a random x∈ ℤ*p                                    1. choose a random y ∈ ℤ*p
    2. compute gx mod p                                          2. compute gy mod p
                                                      gX mod p

                                                      gy mod p

    3. compute (gy)x mod p                                       3. compute (gx)y mod p
```

## Slide 15

```text
Diffie-Hellman Key Exchange
Goal: generate a secret key from public information

    Alice                                                          Bob
    1. choose a random x∈ ℤ*p                                      1. choose a random y ∈ ℤ*p
    2. compute gx mod p                                            2. compute gy mod p
                                                      gX mod p

                                                      gy mod p

    3. compute (gy)x mod p                                         3. compute (gx)y mod p


• Given gx it is hard to find x (DL problem)
• Given gx and gy it is hard to find gxy (Computational DH problem)
• Given gx , gy , gxy , and a random z it is hard to distinguish gxy from z (Decisional DH)
```

## Slide 16

```text
Asymmetric Cryptography
Definition
• Every key k (private) has an inverse key denoted as pk (public)
• It is hard to compute k from public info (including pk)
• The public key can be used to create a ciphertext by encrypting a plaintext. The private key can be used to
  decrypt the ciphertext back to plaintext.

• Goal: confidentiality

• Correctness: 𝒟(ℰ(m,pk),k) = m
• Security: ∀k’. k’ ≠ pk ⟶ 𝒟(ℰ(m,pk),k’) ≠ m

• Examples:
    • RSA, ElGamal,DH, ECC …
    • Typical key lenght: 256 (ECC) to 3072 (RSA) bits
    • Slower than symmetric crypto
```

## Slide 17

```text
            ElGamal
            Goal: exchange confidential information without a shared secret key

                Alice
                1. choose a priv_key
reusable!
                2. compute pub_key
                                                               pub_key            Bob
                                                               c                  1. compute c=ℰ(m, pub_key)

                3. compute m= 𝒟(c, priv_key)
```

## Slide 18

```text
ElGamal
Goal: exchange confidential information without a shared secret key
                   private key
    Alice                                                                  Bob
    1. choose a random x∈ ℤ*p                                              1. choose a random y ∈ ℤ*p
    2. compute gx mod p                                                    2. compute gy mod p
                                                   gX mod p            ℰ   3. compute (gx)y mod p
                public key
                                                                           4. compute c=gxy · m mod p
                                                   gy mod p, c
                                                                                       plaintext
                                                                      ciphertext
                           %          &"!   · ' '() *
𝒟 3. compute ! "    =                                   =m
            & '() *                     &"! '() *
```

## Slide 19

```text
Digital Signature
• Goal: integrity + authenticity
   • No message secrecy
• Based on asymmetric crypto
   • Secret/signing key to create the signature
   • Public/verification key to verify the signature
• An algorithm 𝜎 = sign(m,sk)
• An algorithm d = ver(𝜎,m,vk)
• (sk,vk) = KeyGen()

• Correctness: ver(sign(m,sk),m,vk) = true
```

## Slide 20

```text
Digital Signature
Why don’t just use MAC?
```

## Slide 21

```text
Digital Signature
Why don’t just use MAC?
• Only Alice (signer) can sign

• Distinction between signer and verifier

• Legally binding as handwritten signatures
```

## Slide 22

```text
Digital Signature
                        M                                        signed doc

                                 H(M)      h      E(K pri , h)     {h}Kpri
            Signing

                                         128 bits                   M




                       {h}Kpri                               h'
                                   D(Kpub ,{h})

           Verifying    M
                                                                              h = h'?

                                        H(doc)               h
```
