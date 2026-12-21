# AES.pdf

> Raw text extracted from `AES.pdf` (7 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
                                           20.3 / ADVANCED ENCRYPTION STANDARD                         635

20.3 ADVANCED ENCRYPTION STANDARD

   The Advanced Encryption Standard (AES) was issued as a federal information
   processing standard FIPS 197 (Advanced Encryption Standard, November 2001).
   It is intended to replace DES and triple DES with an algorithm that is more secure
   and efficient.

   Overview of the Algorithm
   AES uses a block length of 128 bits and a key length that can be 128, 192, or 256 bits.
   In the description of this section, we assume a key length of 128 bits, which is likely
   to be the one most commonly implemented.
         Figure 20.3 shows the overall structure of AES. The input to the encryption and
   decryption algorithms is a single 128-bit block. In FIPS 197, this block is depicted as
   a square matrix of bytes. This block is copied into the State array, which is modified
   at each stage of encryption or decryption. After the final stage, State is copied to an
   output matrix. Similarly, the 128-bit key is depicted as a square matrix of bytes. This
   key is then expanded into an array of key schedule words; each word is 4 bytes and
   the total key schedule is 44 words for the 128-bit key. The ordering of bytes within
   a matrix is by column. So, for example, the first 4 bytes of a 128-bit plaintext input
   to the encryption cipher occupy the first column of the in matrix, the second 4 bytes
   occupy the second column, and so on. Similarly, the first 4 bytes of the expanded key,
   which form a word, occupy the first column of the w matrix.
         The following comments give some insight into AES:
       1. One noteworthy feature of this structure is that it is not a Feistel structure.
          Recall that in the classic Feistel structure, half of the data block is used to
          modify the other half of the data block, then the halves are swapped. AES does
          not use a Feistel structure but processes the entire data block in parallel during
          each round using substitutions and permutation.
       2. The key that is provided as input is expanded into an array of forty-four 32-bit
          words, w[i]. Four distinct words (128 bits) serve as a round key for each round.
       3. Four different stages are used, one of permutation and three of substitution:

          • Substitute Bytes: Uses a table, referred to as an S-box,3 to perform a byte-
            by-byte substitution of the block
          • Shift Rows: A simple permutation that is performed row by row
          • Mix Columns: A substitution that alters each byte in a column as a function
            of all of the bytes in the column
          • Add Round key: A simple bitwise XOR of the current block with a portion
            of the expanded key
       4. The structure is quite simple. For both encryption and decryption, the cipher
          begins with an Add Round Key stage, followed by nine rounds that each includes

   3
    The term S-box, or substitution box, is commonly used in the description of symmetric ciphers to refer to
   a table used for a table-lookup type of substitution mechanism.
```

## Page 2

```text
636    CHAPTER 20 / SYMMETRIC ENCRYPTION AND MESSAGE CONFIDENTIALITY

                         Plaintext                   Key                      Plaintext


                     Add Round Key                   [0, 3]                Add Round Key




                                                                                               Round 10
                      Substitute Bytes            Expand Key              Inverse Sub Bytes


                        Shift Rows                                        Inverse Shift Rows
       Round 1




                       Mix Columns                                        Inverse Mix Cols


                      Add Round Key                  [4, 7]                Add Round Key




                                                                                               Round 9
                                                                          Inverse Sub Bytes


                                                                          Inverse Shift Rows


                      Substitute Bytes


                        Shift Rows
       Round 9




                       Mix Columns                                        Inverse Mix Cols


                      Add Round Key                 [36, 39]               Add Round Key


                      Substitute Bytes                                    Inverse Sub Bytes


                                                                                               Round 1
       Round 10




                        Shift Rows                                        Inverse Shift Rows


                      Add Round Key                 [40, 43]               Add Round Key


                        Ciphertext                                           Ciphertext
                      (a) Encryption                                       (b) Decryption

      Figure 20.3        AES Encryption and Decryption


                     all four stages, followed by a tenth round of three stages. Figure 20.4 depicts the
                     structure of a full encryption round.
                  5. Only the Add Round Key stage makes use of the key. For this reason, the cipher
                     begins and ends with an Add Round Key stage. Any other stage, applied at the
                     beginning or end, is reversible without knowledge of the key and so would add
                     no security.
                  6. The Add Round Key stage by itself would not be formidable. The other three
                     stages together scramble the bits, but by themselves would provide no security
```

## Page 3

```text
                                                                       20.3 / ADVANCED ENCRYPTION STANDARD                                                         637
         State



    Sub Bytes         S        S        S        S        S        S        S        S        S        S         S         S         S         S         S         S



         State




    Shift Rows




         State



 Mix Columns                       M                                   M                                   M                                       M



         State

                 r0       r1       r2       r3       r4       r5       r6       r7       r8       r9       r10       r11       r12       r13       r14       r15

Add Round Key



         State

Figure 20.4           AES Encryption Round

                because they do not use the key. We can view the cipher as alternating operations
                of XOR encryption (Add Round Key) of a block, followed by scrambling of
                the block (the other three stages), followed by XOR encryption, and so on. This
                scheme is both efficient and highly secure.
             7. Each stage is easily reversible. For the Substitute Byte, Shift Row, and Mix
                Columns stages, an inverse function is used in the decryption algorithm. For the
                Add Round Key stage, the inverse is achieved by XORing the same round key to
                the block, using the result that A ⊕ A ⊕ B = B.
             8. As with most block ciphers, the decryption algorithm makes use of the expanded
                key in reverse order. However, the decryption algorithm is not identical to the
                encryption algorithm. This is a consequence of the particular structure of AES.
             9. Once it is established that all four stages are reversible, it is easy to verify that
                decryption does recover the plaintext. Figure 20.3 lays out encryption and decryp-
                tion going in opposite vertical directions. At each horizontal point (e.g., the dashed
                line in the figure), State is the same for both encryption and decryption.
            10. The final round of both encryption and decryption consists of only three stages.
                Again, this is a consequence of the particular structure of AES and is required
                to make the cipher reversible.
```

## Page 4

```text
638   CHAPTER 20 / SYMMETRIC ENCRYPTION AND MESSAGE CONFIDENTIALITY

       Algorithm Details
       We now look briefly at the principal elements of AES in more detail. A more detailed
       description is given in [STAL17].
       SUBSTITUTE BYTES TRANSFORMATION The forward substitute byte transformation,
       called SubBytes, is a simple table lookup. AES defines a 16 # 16 matrix of byte values,
       called an S-box (see Table 20.2a), that contains a permutation of all possible 256 8-bit
       values. Each individual byte of State is mapped into a new byte in the following way:
       The leftmost 4 bits of the byte are used as a row value, and the rightmost 4 bits are
       used as a column value. These row and column values serve as indexes into the S-box
       to select a unique 8-bit output value. For example, the hexadecimal value4 5956 refer-
       ences row 9, column 5 of the S-box, which contains the value 52A6. Accordingly, the
       value 5956 is mapped into the value 52A6.
             Here is an example of the SubBytes transformation:
             The S-box is constructed using properties of finite fields. The topic of finite
       fields is beyond the scope of this book; it is discussed in detail in [STAL17].

                        EA      04      65     85                     87     F2     4D      97

                        83      45     5D      96                    EC      6E     4C      90

                        5C      33      98     B0                    4A      C3      46     E7

                        F0      2D     AD      C5                    8C      D8      95     A6


              The inverse substitute byte transformation, called InvSubBytes, makes use
       of the inverse S-box shown in Table 20.2b. Note, for example, that the input 52A6
       produces the output 5956, and the input 5956 to the S-box produces 52A6.
              The S-box is designed to be resistant to known cryptanalytic attacks. Specifi-
       cally, the AES developers sought a design that has a low correlation between input
       bits and output bits and the property that the output cannot be described as a simple
       mathematical function of the input.
       SHIFT ROW TRANSFORMATION For the forward shift row transformation, called
       ShiftRows, the first row of State is not altered. For the second row, a 1-byte circular
       left shift is performed. For the third row, a 2-byte circular left shift is performed. For
       the third row, a 3-byte circular left shift is performed. The following is an example
       of ShiftRows:

                        87      F2     4D      97                     87     F2     4D      97

                        EC      6E     4C      90                    6E      4C      90     EC

                        4A      C3      46     E7                     46     E7     4A      C3

                        8C      D8      95     A6                    A6      8C     D8      95




       4
        In FIPS 197, a hexadecimal number is indicated by enclosing it in curly brackets. We use that convention.
```

## Page 5

```text
                                        20.3 / ADVANCED ENCRYPTION STANDARD                 639
Table 20.2 AES S-Boxes
                                         (a) S-box

                                                     y
           0    1   2    3    4    5      6    7         8    9    A    B    C    D    E    F
      0   63   7C   77   7B   F2   6B    6F   C5         30   01   67   2B   FE   D7   AB   76
      1   CA   82   C9   7D   FA   59    47   F0         AD   D4   A2   AF   9C   A4   72   C0
      2   B7   FD   93   26   36   3F    F7   CC         34   A5   E5   F1   71   D8   31   15
      3   04   C7   23   C3   18   96    05   9A         07   12   80   E2   EB   27   B2   75
      4   09   83   2C   1A   1B   6E    5A   A0         52   3B   D6   B3   29   E3   2F   84
      5   53   D1   00   ED   20   FC    BI   5B         6A   CB   BE   39   4A   4C   58   CF
      6   D0   EF   AA   FB   43   4D    33    85        45   F9   02   7F   50   3C   9F   A8
 x    7   51   A3   40   8F   92   9D    38    F5        BC   B6   DA   21   10   FF   F3   D2
      8   CD   0C   13   EC   5F   97    44    17        C4   A7   7E   3D   64   5D   19   73
      9   60   81   4F   DC   22   2A    90    88        46   EE   B8   14   DE   5E   0B   DB
      A   E0   32   3A   0A   49   06    24   5C         C2   D3   AC   62   91   95   E4   79
      B   E7   C8   37   6D   8D   D5    4E   A9         6C   56   F4   EA   65   7A   AE   08
      C   BA   78   25   2E   1C   A6    B4   C6         E8   DD   74   1F   4B   BD   8B   8A
      D   70   3E   B5   66   48   03    F6   0E         61   35   57   B9   86   C1   1D   9E
      E   E1   F8   98   11   69   D9    8E    94        9B   1E   87   E9   CE   55   28   DF
      F   8C   A1   89   0D   BF   E6    42    68        41   99   2D   0F   B0   54   BB   16




                                   (b) Inverse S-box

                                                     y
           0    1   2    3    4    5      6    7         8    9    A    B    C    D    E    F
      0   52   09   6A   D5   30   36    A5    38        BF   40   A3   9E   81   F3   D7   FB
      1   7C   E3   39   82   9B   2F    FF    87        34   8E   43   44   C4   DE   E9   CB
      2   54   7B   94   32   A6   C2    23   3D         EE   4C   95   0B   42   FA   C3   4E
      3   08   2E   A1   66   28   D9    24   B2         76   5B   A2   49   6D   8B   D1   25
      4   72   F8   F6   64   86   68    98    16        D4   A4   5C   CC   5D   65   B6   92
      5   6C   70   48   50   FD   ED    B9   DA         5E   15   46   57   A7   8D   9D   84
      6   90   D8   AB   00   8C   BC    D3   0A         F7   E4   58   05   B8   B3   45   06
 x    7   D0   2C   1E   8F   CA   3F    0F    02        C1   AF   BD   03   01   13   8A   6B
      8   3A   91   11   41   4F   67    DC   EA         97   F2   CF   CE   F0   B4   E6   73
      9   96   AC   74   22   E7   AD    35    85        E2   F9   37   E8   1C   75   DF   6E
      A   47   F1   1A   71   1D   29    C5    89        6F   B7   62   0E   AA   18   BE   1B
      B   FC   56   3E   4B   C6   D2    79    20        9A   DB   C0   FE   78   CD   5A   FA
      C   1F   DD   A8   33   88   07    C7    31        B1   12   10   59   27   80   EC   5F
      D   60   51   7F   A9   19   B5    4A   0D         2D   E5   7A   9F   93   C9   9C   EF
      E   A0   E0   3B   4D   AE   2A    F5   B0         C8   EB   BB   3C   83   53   99   61
      F   17   2B   04   7E   BA   77    D6    26        E1   69   14   63   55   21   0C   7D
```

## Page 6

```text
640   CHAPTER 20 / SYMMETRIC ENCRYPTION AND MESSAGE CONFIDENTIALITY

             The inverse shift row transformation, called InvShiftRows, performs the circular
       shifts in the opposite direction for each of the last three rows, with a 1-byte circular
       right shift for the second row, and so on.
             The shift row transformation is more substantial than it may first appear. This
       is because the State, as well as the cipher input and output, is treated as an array of
       four 4-byte columns. Thus, on encryption, the first 4 bytes of the plaintext are cop-
       ied to the first column of State, and so on. Further, as will be seen, the round key is
       applied to State column by column. Thus, a row shift moves an individual byte from
       one column to another, which is a linear distance of a multiple of 4 bytes. In addi-
       tion, note the transformation ensures that the 4 bytes of one column are spread out
       to four different columns.
       M IX C OLUMN T RANSFORMATION The forward mix column transformation,
       called MixColumns, operates on each column individually. Each byte of a column
       is mapped into a new value that is a function of all 4 bytes in the column. The
       mapping makes use of equations over finite fields. The following is an example of
       MixColumns:

                     87     F2    4D    97                 47    40    A3     4C

                     6E    4C     90    EC                 37    D4    70     9F

                     46     E7    4A    C3                 94    E4    3A     42

                     A6    8C     D8    95                ED     A5    A6    BC


            The mapping is designed to provide a good mixing among the bytes of each
       column. The mix column transformation combined with the shift row transformation
       ensures that after a few rounds, all output bits depend on all input bits.
       ADD ROUND KEY TRANSFORMATION In the forward add round key transformation,
       called AddRoundKey, the 128 bits of State are bitwise XORed with the 128 bits of
       the round key. The operation is viewed as a column-wise operation between the four
       bytes of a State column and one word of the round key; it can also be viewed as a
       byte-level operation. The following is an example of AddRoundKey:

         47    40    A3     4C          AC    19     28    57          EB    59     8B    1B

         37    D4     70    9F          77    FA    D1     5C          40    2E    A1     C3
                                  +                              =
         94    E4    3A     42          66    DC     29    00          F2    38     13    42

         ED    A5    A6     BC          ED    A5    A6     BC          1E    84     E7    D2


             The first matrix is State, and the second matrix is the round key.
             The inverse add round key transformation is identical to the forward add round
       key transformation, because the XOR operation is its own inverse.
             The add round key transformation is as simple as possible and affects every bit
       of State. The complexity of the round key expansion, plus the complexity of the other
       stages of AES, ensure security.
```

## Page 7

```text
                                               20.4 / STREAM CIPHERS AND RC4          641
   AES KEY EXPANSION The AES key expansion algorithm takes as input a 4-word
   (16-byte) key and produces a linear array of 44 words (156 bytes). This is sufficient
   to provide a 4-word round key for the initial Add Round Key stage and each of the
   10 rounds of the cipher.
         The key is copied into the first four words of the expanded key. The remainder
   of the expanded key is filled in four words at a time. Each added word w[i] depends
   on the immediately preceding word, w[i - 1], and the word four positions back,
   w[i - 4]. A complex finite-field algorithm is used in generating the expanded key.


20.4 STREAM CIPHERS AND RC4

   A block cipher processes the input one block of elements at a time, producing an
   output block for each input block. A stream cipher processes the input elements
   continuously, producing output one element at a time, as it goes along. Although
   block ciphers are far more common, there are certain applications in which a stream
   cipher is more appropriate. Examples are given subsequently in this book. In this
   section, we look at perhaps the most popular symmetric stream cipher, RC4. We begin
   with an overview of stream cipher structure, then examine RC4.

   Stream Cipher Structure
   A typical stream cipher encrypts plaintext 1 byte at a time, although a stream cipher
   may be designed to operate on 1 bit at a time or on units larger than a byte at a time.
   Figure 2.3b is a representative diagram of stream cipher structure. In this structure, a
   key is input to a pseudorandom bit generator that produces a stream of 8-bit numbers
   that are apparently random. A pseudorandom stream is one that is unpredictable
   without knowledge of the input key and that has an apparently random character.
   The output of the generator, called a keystream, is combined 1 byte at a time with
   the plaintext stream using the bitwise exclusive-OR (XOR) operation. For example,
   if the next byte generated by the generator is 01101100 and the next plaintext byte
   is 11001100, then the resulting ciphertext byte is:

                                11001100         plaintext
                            ⊕ 01101100           key stream
                                10100000         ciphertext

        Decryption requires the use of the same pseudorandom sequence:

                                10100000         ciphertext
                            ⊕ 01101100           key stream
                                11001100         plaintext

         With a properly designed pseudorandom number generator, a stream cipher
   can be as secure as block cipher of comparable key length. The primary advantage of
   a stream cipher is that stream ciphers are almost always faster and use far less code
```
