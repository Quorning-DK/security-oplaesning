# secure_channel.pdf

> Raw text extracted from `secure_channel.pdf` (10 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
The private key associated with a server's digital certificate is known to:




 0                  0                     0               0
the Root CA only   2. The Root and the   3. The client   4. None of the above
                   Intermediate CAs
```

## Page 2

```text
Which of the following does NOT typically rely on a PKI?




0                    0        0              0

Digital signatures   TLS     AES             EL Gamal
```

## Page 3

```text
In a PKI, what is a Data Collector?




 0                                   0                               0                                 0
There is not such a role in a PKI   It signs digital certificates   It revokes digital certificates   It issues digital certificates
```

## Page 4

```text
How can a digital certificate be revoked?




 0                              0                                0                                  0
By setting the certificate's   By removing the certificate from By broadcasting a Certificate      By adding the certificate to a
"revoked" field to 1           the certificate store            Revocation Alert to all root CAs   Certificate Revocation List
```

## Page 5

```text
How many entities sign an X.509v3 certificate?




 0                0                   0                           0
0 (None)         1, the issuing CA   2, the issuing CA and the   2 or more, depending on the
                                     RootCA                      number of intermediate CAs
```

## Page 6

```text
Which of the following fields are confidential in a certificate




0                0                         0                          0
Serial number   Issuer unique identifier   All fields are confidential None of these
```

## Page 7

```text
Which of these mechanisms is the most suitable against compromised CAs




0                 0                 0                   0

CRL              OCSP              OCSP with stapling   CRLsets
```

## Page 8

```text
Why does encryption in TLS 1.2 uses MAC rather than digital signatures?




0                  0                     0                  0

it's more secure   it's more efficient   it's more robust   None of these
```

## Page 9

```text
According to the TLS 1.2 Record protocol, the correct sequence that applies when a secure message is RECEIVED is




 0                             0                                 0                                 0
1. Decompression, integrity   2. Decryption, integrity check,   3. Integrity check, decryption,   4. Decryption, decompression,
check, decryption             Decompression                     decompression                     integrity check
```

## Page 10

```text
Quiz leaderboard




                             No results yet
       Top Quiz participants will be displayed here once there are results!
```
