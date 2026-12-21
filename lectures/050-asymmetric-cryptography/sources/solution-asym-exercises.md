# solution_asym_exercises.pdf

> Raw text extracted from `solution_asym_exercises.pdf` (4 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
      Group Theory and Diffie–Hellman Exercises



1. Groups
1.1 Integers with addition
   • Closure: the sum of two integers is an integer.

   • Neutral element: 0, since x + 0 = 0 + x = x.

   • Inverse: for x, the inverse is −x, because x + (−x) = 0.

   • Associativity and Commutativity: from integer addition.

Hence (Z, +) is a group.

1.2 16-bit strings with XOR
Represent 16-bit strings as integers from 0 to 216 − 1, with operation bitwise
XOR ⊕.

   • Closure: XOR of two 16-bit strings is a 16-bit string.

   • Set:{0, 1, . . . , 216 − 1}.

   • Neutral element: 0 (all-zero bits), since a ⊕ 0 = a.

   • Inverse each element is its own inverse, because a ⊕ a = 0.

   • Associativity and Commutative: using a truth table or boolean alge-
     bra.

Hence ({0, 1}16 , ⊕) is a group.

1.3 Numbers 0–19 with wrap-around addition
This is the additive group Z20 .

   • Set: {0, 1, . . . , 19}.

   • Operation: (x + y) mod 20.

   • Closure: addition modulo 20 stays in the set.

                                      1
```

## Page 2

```text
   • Neutral element: 0.

   • Inverse: for x, the inverse is (−x) mod 20.

   • Associativity and Commutativity: inherited from integer addition.

Thus (Z20 , +) is a group.


2. Not groups
2.1 Integers with multiplication
Closure, associativity, and identity (1) hold. However, most integers lack a
multiplicative inverse in Z: e.g. no integer x satisfies 2x = 1. Hence (Z, ·) is
not a group.

2.2 Lists with concatenation
Same as before, no general list has an inverse under concatenation, except
the empty list. Therefore, lists under concatenation do not form a group.


3. Group implementation (in Python)
We can implement an abstract interface for groups with:

   • A binary operator op.

   • A neutral element identity.

   • An inverse operator inv.

Concrete implementations:

  1. Integers with addition.

  2. 16-bit bit strings with XOR.

We can also implement exponentiation g k using repeated squaring in any
group. All group axioms were checked in code for these examples and passed.


4. Diffie–Hellman
Work in (Z/241Z)× with generator g = 7.




                                       2
```

## Page 3

```text
4.1 Alice (a = 237) and Bob (b = 9)
                   A = g a mod 241 = 7237 ≡ 26     (mod 241),
                    B = g b mod 241 = 79 ≡ 85     (mod 241).
Shared secret:

                     s = g ab mod 241 = B a mod 241 = 148.

4.2 Alberte and Benjamin, observed A = 26, B = 85
Shared secret:

                     s = Ab mod 241 = 269 mod 241 = 148.

4.3 Observed A = 44, B = 201
Secrets:
                     a = 165    since 7165 ≡ 44   (mod 241),
                    b = 108    since 7108 ≡ 201   (mod 241).
Shared secret:
                              s = Ab mod 241 = 177.

2.5 Stalling
   • a Will be detected with both (i) DS and (ii) MAC.

   • b. Won’t be detected by either (Remark: use timestamps).

   • c.

           – (i) DS: Bob simply has to verify the message with the public
             key from both. Obviously, only Alice’s public key results in a
             successful verification.
           – ii) MAC: Bob has to challenge both, Oscar and Bob, to reveal
             their secret key to him (which he knows anyway). Only Bob can
             do that.

   • d.

           – (i) DS: Alice has to force Bob to prove his claim by sending her
             a copy of the message in question with the signature. Then Alice
             can show that message and signature can be verified with Bob’s
             public key ) Bob must have generated the message.
           – (ii) MAC: No, Bob can claim that Alice generated this



                                        3
```

## Page 4

```text
2.9 stalling
Encryption/decryption: The sender encrypts a message with the recipient’s
public key. Digital signature: The sender ”signs” a message with its private
key. Signing is achieved by a cryptographic algorithm applied to the message
or to a small block of data that is a function of the message. Key exchange:
Two sides cooperate to exchange a session key. Several different approaches
are possible, involving the private key(s) of one or both parties.

2.11 stalling
No, digital signatures do not provide confidentiality, i.e., the message being
sent is safe from alteration but not safe from eavesdropping.




                                      4
```
