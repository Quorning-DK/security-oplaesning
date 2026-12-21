# lecture3.pdf

> Raw text extracted from `lecture3.pdf` (51 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
 Symmetric
Cryptography
```

## Slide 2

```text
Plan
• Symmetric cryptography for Confidentiality
   • Caesar’s cipher
   • Perfect secrecy
   • Block cipher
• Hash and MAC for Integrity
   • Hash definitions
   • MAC
   • Applications
• Availability: Crypto doesn’t really help 
```

## Slide 3

```text
Motivation
```

## Slide 4

```text
Motivation




             Source: https://uniwise.eu/solutions/wiseflow
```

## Slide 5

```text
Fundamentals
• Science of transforming a given string into a different one that is
  semantically equivalent (encryption) because the latter can be transformed
  back to the original one (decryption)

• An algorithm c = ℰ(m,k) to encrypt a plaintext m producing a
  ciphertext c
• An algorithm m = 𝒟(c,k’) to decrypt a ciphertext c producing a
  plaintext m
• It is not necessarily k=k’
   • k = KeyGen() being a random string

• Symmetric vs Asymmetric (aka Public key)
```

## Slide 6

```text
Symmetric Cryptography
confidentiality

                         Source: vsco.co
```

## Slide 7

```text
Symmetric Cryptography
Definition
• The same key as the one that was used to create a ciphertext by encrypting a plaintext
  shall be used to decrypt the ciphertext back as the plaintext

• Goal: confidentiality

• Correctness: 𝒟(ℰ(m,k),k)= m
• Security (only partial): ∀k’.k’≠ k⟶𝒟(ℰ(m,k),k’)≠ m

• Examples:
    • Caesar’s cipher, DES, 3DES, AES
    • Typical key length: 128/256 bits
    • Good performance
```

## Slide 8

```text
Caesar cipher

• k = KeyGen()
• c = ℰ(m,k)
• m = 𝒟(c,k)




                 Source: pinterest
```

## Slide 9

```text
Caesar cipher

• k = KeyGen() : rotation of the wheel
   • E.g. A->F, then B->G, C->H, F->K etc.
• c = ℰ(m,k) : look at the inner wheel
• m = 𝒟(c,k) : look at the outer wheel




                                             Source: pinterest
```

## Slide 10

```text
Caesar cipher
• Example

• ABCDEFGHIJKLMNOPQRSTUVWXYZ
• A->N, B->O, C->P, …, N->A, O->B, etc.  key : shift(13)

• ℰ(hamburgers the cornerstone of any nutritious breakfast, shift(13)) =
   unzohetref gur pbearefgbar bs nal ahgevgvbhf oernxsnfg
```

## Slide 11

```text
Caesar cipher
Key-space is too small: unzohetref gur pbearefgbar bs nal ahgevgvbhf oernxsnfg



+1            tmyngdsqde ftq oadzqdefazq ar mzk zgfdufuage ndqmwrmef             +13   hamburgers the cornerstone of any nutritious breakfast
+2            slxmfcrpcd esp nzcypcdezyp zq lyj yfectetzfd mcplvqlde             +14   gzlatqfdqr sgd bnqmdqrsnmd ne zmx mtsqhshntr aqdzjezrs
+3            rkwlebqobc dro mybxobcdyxo yp kxi xedbsdsyec lbokupkcd             +15   fykzspecpq rfc amplcpqrmlc md ylw lsrpgrgmsq zpcyidyqr
+4            qjvkdapnab cqn lxawnabcxwn xo jwh wdcarcrxdb kanjtojbc             +16   exjyrodbop qeb zlokbopqlkb lc xkv krqofqflrp yobxhcxpq
+5            piujczomza bpm kwzvmzabwvm wn ivg vcbzqbqwca jzmisniab             +17   dwixqncano pda yknjanopkja kb wju jqpnepekqo xnawgbwop
+6            ohtibynlyz aol jvyulyzavul vm huf ubaypapvbz iylhrmhza             +18   cvhwpmbzmn ocz xjmizmnojiz ja vit ipomdodjpn wmzvfavno
+7            ngshaxmkxy znk iuxtkxyzutk ul gte tazxozouay hxkgqlgyz             +19   bugvolaylm nby wilhylmnihy iz uhs honlcnciom vlyuezumn
+8            mfrgzwljwx ymj htwsjwxytsj tk fsd szywnyntzx gwjfpkfxy             +20   atfunkzxkl max vhkgxklmhgx hy tgr gnmkbmbhnl ukxtdytlm
+9            leqfyvkivw xli gsvrivwxsri sj erc ryxvmxmsyw fvieojewx             +21   zsetmjywjk lzw ugjfwjklgfw gx sfq fmljalagmk tjwscxskl
+10           kdpexujhuv wkh fruqhuvwrqh ri dqb qxwulwlrxv euhdnidvw             +22   yrdslixvij kyv tfievijkfev fw rep elkizkzflj sivrbwrjk
+11           jcodwtigtu vjg eqtpgtuvqpg qh cpa pwvtkvkqwu dtgcmhcuv             +23   xqcrkhwuhi jxu sehduhijedu ev qdo dkjhyjyeki rhuqavqij
+12           ibncvshfst uif dpsofstupof pg boz ovusjujpvt csfblgbtu             +24   wpbqjgvtgh iwt rdgctghidct du pcn cjigxixdjh qgtpzuphi
                                                                                 +25   voapifusfg hvs qcfbsfghcbs ct obm bihfwhwcig pfsoytogh
```

## Slide 12

```text
Caesar cipher – Brute force
Key-space is too small: unzohetref gur pbearefgbar bs nal ahgevgvbhf oernxsnfg



+1            tmyngdsqde ftq oadzqdefazq ar mzk zgfdufuage ndqmwrmef             +13   hamburgers the cornerstone of any nutritious breakfast
+2            slxmfcrpcd esp nzcypcdezyp zq lyj yfectetzfd mcplvqlde             +14   gzlatqfdqr sgd bnqmdqrsnmd ne zmx mtsqhshntr aqdzjezrs
+3            rkwlebqobc dro mybxobcdyxo yp kxi xedbsdsyec lbokupkcd             +15   fykzspecpq rfc amplcpqrmlc md ylw lsrpgrgmsq zpcyidyqr
+4            qjvkdapnab cqn lxawnabcxwn xo jwh wdcarcrxdb kanjtojbc             +16   exjyrodbop qeb zlokbopqlkb lc xkv krqofqflrp yobxhcxpq
+5            piujczomza bpm kwzvmzabwvm wn ivg vcbzqbqwca jzmisniab             +17   dwixqncano pda yknjanopkja kb wju jqpnepekqo xnawgbwop
+6            ohtibynlyz aol jvyulyzavul vm huf ubaypapvbz iylhrmhza             +18   cvhwpmbzmn ocz xjmizmnojiz ja vit ipomdodjpn wmzvfavno
+7            ngshaxmkxy znk iuxtkxyzutk ul gte tazxozouay hxkgqlgyz             +19   bugvolaylm nby wilhylmnihy iz uhs honlcnciom vlyuezumn
+8            mfrgzwljwx ymj htwsjwxytsj tk fsd szywnyntzx gwjfpkfxy             +20   atfunkzxkl max vhkgxklmhgx hy tgr gnmkbmbhnl ukxtdytlm
+9            leqfyvkivw xli gsvrivwxsri sj erc ryxvmxmsyw fvieojewx             +21   zsetmjywjk lzw ugjfwjklgfw gx sfq fmljalagmk tjwscxskl
+10           kdpexujhuv wkh fruqhuvwrqh ri dqb qxwulwlrxv euhdnidvw             +22   yrdslixvij kyv tfievijkfev fw rep elkizkzflj sivrbwrjk
+11           jcodwtigtu vjg eqtpgtuvqpg qh cpa pwvtkvkqwu dtgcmhcuv             +23   xqcrkhwuhi jxu sehduhijedu ev qdo dkjhyjyeki rhuqavqij
+12           ibncvshfst uif dpsofstupof pg boz ovusjujpvt csfblgbtu             +24   wpbqjgvtgh iwt rdgctghidct du pcn cjigxixdjh qgtpzuphi
                                                                                 +25   voapifusfg hvs qcfbsfghcbs ct obm bihfwhwcig pfsoytogh
```

## Slide 13

```text
Mono-alphabetic substitution
• Idea: Let’s do a random permutation
• k = KeyGen()
   • E.g. A->N, B->F, C->S, …
• c = ℰ(m,k)
• m = 𝒟(c,k)

• What about the key space?
```

## Slide 14

```text
Mono-alphabetic substitution
• Idea: Let’s do a random permutation
• k = KeyGen()
   • E.g. A->N, B->F, C->S, …
• c = ℰ(m,k)
• m = 𝒟(c,k)

• What about the key space?
• 26!=26*25* 24*23* … * 1 > 4*1026
```

## Slide 15

```text
Mono-alphabetic substitution
```

## Slide 16

```text
Perfect Secrecy
• Vernam cipher or One-time pad
• Idea: use the properties of XOR (⊕) to
  encrypt and decrypt

• k=KeyGen(): random
• c=ℰ(m,k)= km ⊕ k
• m=𝒟(c,k)= m ⊕ k ⊕ k = m                  Source: Bansky
```

## Slide 17

```text
Perfect Secrecy
• Vernam cipher or One-time pad
• Idea: use the properties of XOR (⊕) to encrypt and decrypt

• k= KeyGen(): random
• c= ℰ(m,k)= m ⊕ k
• m= 𝒟(c,k)= m ⊕ k ⊕ k = m

• 01010111010111010101010  k
• ℰ(1101010000111101011, k) = 1101010000111101011 ⊕
                              0101011101011101010
                              1000001101100000001
```

## Slide 18

```text
Perfect Secrecy
• Knowing the ciphertext tells you nothing about the message
   • For each ciphertext exists a key that maps to any plaintext

• Problem 1: key length = message length
   • The encryption of a 500GB hard drive would require 500GB RAM!
• Problem 2: the key can be used only once. Why?

• What do we need?
```

## Slide 19

```text
Cipher

• Security: A (block) cipher is secure if it is a good pseudorandom
  permutation function.

Pseudorandom permutation (very informal)
• The output of a secure cipher cannot be distinguished from a random
  permutation


                   How can we build a secure cipher?
```

## Slide 20

```text
  Confusion




Make the connection between ciphertext and key as complicated as possible
```

## Slide 21

```text
Diffusion




     Flipping a single bit of the plaintext (statistically)
     produces a flipping of half of the bits in the ciphertext
```

## Slide 22

```text
AES
• Advanced Encryption Standard
   • State-of-the-art symmetric encryption algorithm
• Block length= 128 bits
   • Messages that are not multiple of block length are padded.
• Key length= 128, 192, or 256 bits
• Number of rounds= 10, 12, or 14
   • Each round consists of layers
• NSA classifies as TOP SECRET AES192 and AES256
   • No practical attack known on AES, when correctly implemented
• We focus on AES128
```

## Slide 23

```text
AES
Byte Substitution layer (S-Box)




      Diffusion layer




    Key Addition layer
```

## Slide 24

```text
                                           AES(K,M) // |M|=128 and |K|=128
                                                (K0,…,K10)<- KeySchedule(K)
AES                                             s ← M ⊕ K0
                                                for r=1 to 10
      Byte Substitution layer (S-Box)                s ← S(s)
                                                     s ← ShiftRows(s)
              Diffusion layer                        if r ≤ 9 then
                                                             s ← MixCols(s)
            Key Addition layer                       s ← s ⊕ Kr
                                                Return s

                                                                 s
                                                     s00   s10       s20   s30
                                                     s01   s11       s21   s31
      The state s is arranged in a 4x4 matrix
                                                     s02   s12       s22   s32
                                                     s03   s13       s23   s33
```

## Slide 25

```text
AES

      AES(K,M) // |M|=128 and |K|=128
           (K0,…,K10)<- KeySchedule(K)
           s ← M ⊕ K0
           for r=1 to 10
                s ← S(s)
                s ← ShiftRows(s)
                if r ≤ 9 then
                        s ← MixCols(s)
                s ← s ⊕ Kr
           Return s
```

## Slide 26

```text
AES – Byte Substitution layer (S-Box)
• An S-box has the following property
     • Identical i.e. same s-boxes per round
     • Nonlinear i.e. S(s)+S(s’) ≠ S(s+s’)
     • Bijective i.e. ∃1 1-to-1 mapping of input and
       output bytes
           • S-box can be uniquely reversed
     • Implemented as a lookup table


           s                                  s
EA    04       65   85             87    F2       4D   97
83    45       5D   96     S       EC   6E        4C   90
5C    33       98   B0            4A    C3        46   E7
F0    2D       AD   C5             8C   D8        95   A6
```

## Slide 27

```text
AES – Diffusion Layer
• Diffusion over all input state bits
      • ShiftRows provides permutation of the data
      • Linear i.e. ShiftRows(s)+ShiftRows(s’) = ShiftRows(s+s’)
             • Similarly applies to MixCols



             s                                       s
s00    s10       s20   s30               s00   s10       s20   s30
s01    s11       s21   s31   ShiftRows   s11   s21       s31   s01
s02    s12       s22   s32               s22   s32       S02   s12
s03    s13       s23   s33               s33   S03       s13   s23
```

## Slide 28

```text
AES – Diffusion Layer
• Diffusion over all input state bits
      • ShiftRows provides permutation of the data
      • Linear i.e. ShiftRows(s)+ShiftRows(s’) = ShiftRows(s+s’)
             • Similarly applies to MixCols
      • MixCols provides mix of blocks of 4 bytes

             s                                       s
s00    s10       s20   s30               s00   s10       s20   s30   02   03   01   01             s0
s01    s11       s21   s31   ShiftRows   s11   s21       s31   s01   01   02   03   01   MixCols   s1
s02    s12       s22   s32               s22   s32       S02   s12   01   01   02   03             s2
s03    s13       s23   s33               s33   S03       s13   s23   03   01   01   02             s3
```

## Slide 29

```text
AES – Key Addition Layer


                  s                               Kr                       s
      s00   s10       s20   s30       k00   k10    k20   k30   s00   s10       s20   s30
      s01   s11       s21   s31       k11   k21    k31   k01   s01   s11       s21   s31
                                  ⊕
      s02   s12       s22   s32       k22   k32    k02   k12   s02   s12       s22   s32
      s03   s13       s23   s33       k33   k03    k13   k23   s03   s13       s23   s33
```

## Slide 30

```text
AES
• S-Boxes provide confusion
• ShiftRows and MixCols provide diffusion
• Key Addition Layer protects against inverting attacks

AES is considered secure because
• conjectured to be a good pseudorandom permutation function
• got no serious cryptoanalysis attacks so far
```

## Slide 31

```text
Perfect Secrecy
• Knowing the ciphertext tells you nothing about the message
   • For each ciphertext exists a key that maps to any plaintext

• Problem 1: key length = message length
   • The encryption of a 500GB hard drive would require 500GB RAM!
• Problem 2: the key can be used only once. Why?
```

## Slide 32

```text
Block Cipher
• Problem 1: key length = message length
   • Idea: agree on a short key and generate fixed-length permutations from the key
• Problem 2: the key can be used only once.
   • Idea: use a random value on each encryption (aka initialisation vector)

• Multiple variants of block cipher exists
```

## Slide 33

```text
Cipher Block Chaining
```

## Slide 34

```text
Can CBC detect ciphertext changes?
• An attacker flips one bit in the ciphertext.
• Will decryption fail?
• Which plaintext block or blocks will change?
• Will the receiver know that tampering occured?
```

## Slide 35

```text
Secure decryption returns data or FAIL

AEAD = authenticated encryption with associated data
Seal(k, n, m, a) -> (c, tag)
Transmit: (n, c, a, tag)
Open(k, n, c, a, tag) -> m or FAIL
• m: encrypted and authenticated
• a: authenticated, not encrypted
• n: public, e.g. IV

           How can a short tag authenticate a long message?
```

## Slide 36

```text
Hash and MAC
integrity

               Source: Bansky
```

## Slide 37

```text
Hash functions
Common building block of security mechanisms
  • compare by hash

  • virus protection

  • OTP

  • storing passwords

  • fundamental ingredient for many crypto primitives
```

## Slide 38

```text
Hash functions
Definition (Hash function)
   • A function ℋ that takes an arbitrary block of data and returns a fixed-size bit
     string (digest)

    E.g. ℋ(‘fox’)                                 = b99c21513df8309c021977902526e2f3881758a1
    E.g. ℋ(‘The red fox jumps over the blue dog’) = 0504e140d01c8c8cad73ac18873fd7944e236f90
    E.g. ℋ(‘The red fox bumps over the blue dog’)= 78e883a20497df7af2ba0d4dff062a26137c024d
    E.g. ℋ(‘The red fox jumps over the blue dogs’)= 8ee7cb3ea20307bbb68bee60fd1c3068aa28b455

• Goal: integrity. How?
```

## Slide 39

```text
Cryptographic Hash functions
Cryptographic hash function requirements
  • Pre-image resistance (one-way): Given h=ℋ(m) is infeasible to find m

  • Second pre-image resistance: Given m1 is infeasible to find m2 ≠ m1.ℋ(m1) =
    ℋ(m2)
     • Second pre-image implies pre-image resistance (why?)

  • Collision resistance: It is infeasible to find ℋ(m1) = ℋ(m2) and m1 ≠ m2
     • Collision resistance implies second pre-image resistance (why?)
```

## Slide 40

```text
Hash functions: Application
Storing passwords

                    UserID       password
                    okku         qwerty949
                    rosg         incorrect
                    rikj         asdfg
                    maca         944aaa
                    debois       asdfg

  • What if db is compromised?
```

## Slide 41

```text
Hash functions: Application
Storing passwords

                    UserID   ℋ(password)
                    okku     1977902526e2f3881758a1
                    rosg     73ac18873fd7944e236f90
                    rikj     ba0d4dff062a26137c024d
                    maca     68bee60fd1c3068aa28b45
                    debois   ba0d4dff062a26137c024d

  • Fixed?
```

## Slide 42

```text
Hash functions: Application
Storing passwords

                    UserID   ℋ(password)
                    okku     1977902526e2f3881758a1
                    rosg     73ac18873fd7944e236f90
                    rikj     ba0d4dff062a26137c024d
                    maca     68bee60fd1c3068aa28b45
                    debois   ba0d4dff062a26137c024d
```

## Slide 43

```text
Hash functions: Application
Storing passwords - Salting

                  UserID      Salt      ℋ(password|salt)
                  okku        4738295   3881758a11977902526e2f
                  rosg        3727283   jej48929dj38d833838ddj39
                  rikj        3838759   dkkeoe33392lj39d84939dk
                  maca        9048040   4849dj29d9ke93304kf94k4
                  debois      2872900   48d83jj9d2kk334449dk9s9
```

## Slide 44

```text
Message Authentication Codes (MAC)
• Goal: integrity + authenticity
   • No confidentiality!
```

## Slide 45

```text
Message Authentication Codes (MAC)
• Goal: integrity + authenticity
   • No confidentiality!


• An algorithm tag = mac(m,k)
• An algorithm d = ver(tag,m,k)
   • k = KeyGen() being a random string

• Correctness: ver(mac(m,k),m,k) = true
```

## Slide 46

```text
HMAC
```

## Slide 47

```text
HMAC




       MAC = ℋ (k ⊕ const1) | ℋ(k ⊕ const2|m)
       • const1 and const2 constants and public
```

## Slide 48

```text
MAC Application
Smart Token
```

## Slide 49

```text
Does a valid tag solve everything?
AEAD provides:
• Confidentiality
• Integrity and data-origin authentication
Examples: AES-GCM and ChaCha20-Poly1305

AEAD does not provide:
• Replay or ordering protection
• Metadata privacy or availability
```

## Slide 50

```text
Encrypt-then-MAC or MAC-then-Encrypt?
```

## Slide 51

```text
What is missing?




            Source: https://uniwise.eu/solutions/wiseflow
```
