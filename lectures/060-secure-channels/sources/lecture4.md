# lecture4.pdf

> Raw text extracted from `lecture4.pdf` (59 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
Secure Channels
    Rosario Giustolisi
```

## Slide 2

```text
Review
• Group Theory

• Diffie-Helmann Key Exchange
  • Protocol: computational hardness


• Asymmetric Cryptography
  • Definition: correctness and security
  • El-gamal: based on DH problem
  • Digital Signature: goals
```

## Slide 3

```text
Plan

• Bootstrapping trust
   • Digital certificates

• When heroes are actually villains
   • Certificate Revocation

• Transport Layer Security (TLS)
```

## Slide 4

```text
Syntax of protocol messages
      Can be Server or Client
 Atomic
 • Party names: A, B, M, TTP, …
 • Keys: ska, skb, … pka, pkb, … kab, kac, …
 • Nonces: Na, Nb, …
     • Random numbers that are used only once
 • Timestamps: T1, T2, …
     • Temporal marks


 Compounds
 • Concatenation: m, m’
 • Ciphertexts: {m}pka
```

## Slide 5

```text
Alice-Bob Notation
 • A number of steps of the following type
    • Step number (e.g. 1.)
    • Sender (e.g. A)
    • Right arrow (i.e.     )
    • Recipient (expected) (e.g. B)
    • Colon (i.e. :)
    • Step message (e.g. {A, B, Na}kab)
```

## Slide 6

```text
Bootstrapping Trust

                      source: Pest Control
```

## Slide 7

```text
  Digital Certificate
                  1. A        B : {A , PKa}PKb
How can Alice know whether PKb actually belongs to Bob?
Fix 1: Let’s assume that Alice stores PKb
```

## Slide 8

```text
  Digital Certificate
                    1. A        B : {A , PKa}PKb
How can Alice know whether PKb actually belongs to Bob?
Fix 1: Let’s assume that Alice stores PKb
     Problem: Alice would need to store all verification keys (even for
     parties she doesn’t know)
```

## Slide 9

```text
  Digital Certificate
                    1. A         B : {A , PKa}PKb
How can Alice know whether PKb actually belongs to Bob?
Fix 1: Let’s assume that Alice stores PKb
     Problem: Alice would need to store all verification keys (even for
     parties she doesn’t know)

Fix 2: Alice (and Bob) store one main PKca that certifies others PKi
```

## Slide 10

```text
       Digital Certificate
                         1. A         B : {A , PKa}PKb
     How can Alice know whether PKb actually belongs to Bob?
     Fix 1: Let’s assume that Alice stores PKb
          Problem: Alice would need to store all verification keys (even for
          parties she doesn’t know)

     Fix 2: Alice (and Bob) store one main PKca that certifies others PKi

CA      A : {A, PKa}SSKca
A       B : {A, PKa}SSKca
B       A : {Kab, B}PKa
A       B : {m}Kab
```

## Slide 11

```text
       Digital Certificate
                         1. A         B : {A , PKa}PKb
     How can Alice know whether PKb actually belongs to Bob?
     Fix 1: Let’s assume that Alice stores PKb
          Problem: Alice would need to store all verification keys (even for
          parties she doesn’t know)

     Fix 2: Alice (and Bob) store one main PKca that certifies others PKi

CA      A : {A, PKa}SSKca
A       B : {A, PKa}SSKca                   A        C : {A, PKa}SSKca
B       A : {Kab, B}PKa                     C        A : {Kac, C}PKa
A       B : {m}Kab                          A        C : {m’}Kac
```

## Slide 12

```text
       Digital Certificate
                         1. A         B : {A , PKa}PKb
     How can Alice know whether PKb actually belongs to Bob?
     Fix 1: Let’s assume that Alice stores PKb
          Problem: Alice would need to store all verification keys (even for
          parties she doesn’t know)

     Fix 2: Alice (and Bob) store one main PKca that certifies others PKi

CA      A : {A, PKa}SSKca
A       B : {A, PKa}SSKca                   A        C : {A, PKa}SSKca
B       A : {Kab, B}PKa                     C        A : {Kac, C}PKa
A       B : {m}Kab                          A        C : {m’}Kac

                 Who can construct that? What evidence does A have that B sent it?
```

## Slide 13

```text
Digital Certificate
  • Goal: link a public key to its owner

  • Process
     • Issuing: generation of the digital certificate
     • Making available: anyone should be able to get the certificate for a public key


  • Implemented through digital signatures

  • The standard certificate format is X.509
```

## Slide 14

```text
X.509v3 Certificate
```

## Slide 15

```text
Public-Key Infrastructure (PKI)
  • Fix 2: Alice and Bob store one main PKca that certifies others Pki

  • Single point of failure!
```

## Slide 16

```text
Public-Key Infrastructure (PKI)
  • Fix 2: Alice and Bob store one main PKca that certifies others Pki

  • Single point of failure!

  • Fix 3: A Root CA certifies others CAs, which certifies others CAs, … , which certifies
    PKca that certifies others Pki
```

## Slide 17

```text
The RCA’s public key
  • Stored in the client machine (e.g. Bob’s, web
    browser)

  • Installing a new RCA public key should be a super
    guarded process!

  • An attacker’s malware that maliciously installs one
    rogue RCA public key will give the user a green
    address bar or closed padlock on any rogue web
    page of the attacker!
```

## Slide 18

```text
Issuing requirements
 • Domain Validated (DV) certificate
    • CA requires to prove control over some domain name (e.g. responding from
      admin@mydomain.com)
    • Cheap and automated process
    • No legal entity bound to certificate

 • Extended Validation (EV) certificate
    • CA requires info from external sources, (e.g. government)
    • More expensive because manual check
    • Legal entity clearly bound
```

## Slide 19

```text
Invalid certificates
                       • Wrong name
                       • Self-signed
                       • Expired
                       • Untrusted root
                       • Weak cipher
                       ….


                       Check more on https://badssl.com/
```

## Slide 20

```text
Invalid certificates - wrong-name



                                    anotherdomain.com
```

## Slide 21

```text
Invalid certificates - self-signed

                                mydomain.com

                                mydomain.com
```

## Slide 22

```text
Invalid certificates
```

## Slide 23

```text
Invalid certificates
```

## Slide 24

```text
Invalid certificates




       Could a phishing website have a completely valid certificate for its own domain?
```

## Slide 25

```text
When heroes are actually villains

                                    source: https://knowyourmeme.com/
```

## Slide 26

```text
Certificate Revocation List (CRL)
• What if Bob’s signing key gets compromised?
```

## Slide 27

```text
Certificate Revocation List (CRL)
• What if Bob’s signing key gets compromised?




• CRLs are lists of certificates not to be used
• Signed by the same CA who issued the certificates
• Browsers periodically access CA servers to fetch recent
  CRLs
   • When?
   • What about resources?
```

## Slide 28

```text
Online Certificate Status Protocol (OCSP)
• Internet standard
• Alice, who whishes to communicate with Bob, sends an OCSP request to the CA to know
  whether Bob’s certificate has been revoked

• OCSP request per certificate
    • Less burden on network wrt CRL
    • Less burden on client wrt CRL
```

## Slide 29

```text
Online Certificate Status Protocol (OCSP)
• Internet standard
• Alice, who whishes to communicate with Bob, sends an OCSP request to the CA to know
  whether Bob’s certificate has been revoked

• OCSP request per certificate
    • Less burden on network wrt CRL
    • Less burden on client wrt CRL
    • What if the CA is not available?
    • What about Alice privacy?
```

## Slide 30

```text
Online Certificate Status Protocol (OCSP)
• Internet standard
• Alice, who whishes to communicate with Bob, sends an OCSP request to the CA to know
  whether Bob’s certificate has been revoked

• OCSP request per certificate
    • Less burden on network wrt CRL
    • Less burden on client wrt CRL
    • What if the CA is not available?
    • What about Alice privacy?


• OCSP Stapling
    • Bob responds to Alice’s request by appending a time-stamped OCSP response that is signed by CA
```

## Slide 31

```text
CRLsets and OneCRL

• As CRLs but hardcoded inside the browser
   • No burden on network
   • Less trust on CA reliability

• Google/Firefox generates the lists
   The Chromium source code that implements CRLSets is public.
   But the process by which they are generated is not.
```

## Slide 32

```text
Transport Layer Security (TLS)   source: NSA
The Internet Security Protocol
```

## Slide 33

```text
Transport Layer Security (TLS)
• The Internet security protocol

• The S in HTTPS

• Goal: provide confidentiality and data
  integrity between two communicating
  computer applications
   • Optionally, authentication (always, de facto)
```

## Slide 34

```text
Transport Layer Security (TLS)




                  Source: Google
```

## Slide 35

```text
Transport Layer Security (TLS)
History of TLS
• 1994. Secure Socket Layer (SSL) introduced by
  Netscape
• 1996. SSL 3.0 (RFC 6101)


• 1999. TLS 1.0 (TLS working group of IETF)
• 2006. TLS 1.1
• 2008. TLS 1.2
• August 2018. TLS 1.3 (RFC 8446)      NOW FASTER AND MORE SECURE!
```

## Slide 36

```text
Transport Layer Security (TLS)
• Goal: provide confidentiality and data
  integrity between two communicating
  computer applications
   • Optionally, authentication (always, de facto)
```

## Slide 37

```text
Transport Layer Security (TLS)
• Goal: provide confidentiality and data
  integrity between two communicating
  computer applications
   • Optionally, authentication (always, de facto)

• confidentiality: Symmetric encryption
```

## Slide 38

```text
Transport Layer Security (TLS)
• Goal: provide confidentiality and data
  integrity between two communicating
  computer applications
   • Optionally, authentication (always, de facto)

• confidentiality: Symmetric encryption
• data integrity: MAC
```

## Slide 39

```text
Transport Layer Security (TLS)
• Goal: provide confidentiality and data
  integrity between two communicating
  computer applications
   • Optionally, authentication (always, de facto)

• confidentiality: Symmetric encryption
• data integrity: MAC
• key agreement: DH
• authentication: Asymmetric encryption
```

## Slide 40

```text
Transport Layer Security (TLS)
                                                          TLS establishes a secure channel
• Goal: provide confidentiality and data
  integrity between two communicating                1         Exchange public keys

  computer applications
   • Optionally, authentication (always, de facto)
                                                     2        Establish shared secrets

• confidentiality: Symmetric encryption
• data integrity: MAC
                                                     3   Send encrypted authenticated data
• key agreement: DH
• authentication: Asymmetric encryption
```

## Slide 41

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 42

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 43

```text
TLS 1.2 Record Protocol
        Application Data



        Fragment


        Compress


        Add MAC


        Encrypt


        Append SSL
        Record Header



                           Figure 22.5 TLS Record Protocol Operation
```

## Slide 44

```text
TLS 1.3 Record Protocol
           Application Data



           Fragment


                                                                          AES-GCM
           Compress


           Add MAC

    AEAD
           Encrypt


           Append SSL
           Record Header



                              Figure 22.5 TLS Record Protocol Operation
```

## Slide 45

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 46

```text
TLS 1.2 Change Cipher Spec Protocol
• Used to signal that the communication is shifted from unencrypted to
  encrypted

• In the context of the Handshake protocol, it commands to switch to
  symmetric encryption

• Consists of a message with a single byte of value 1
```

## Slide 47

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 48

```text
TLS Alert Protocol
• Used to signal TLS-related alerts to the peer entity

• Fatal alerts -> TLS connection is immediately terminated
   • E.g. unexpected_message, bad_record_mac,
     decompression_failure

• Warning alerts -> TLS session may not be terminated
   • E.g. unsupported cert, cert revoked, cert expired
```

## Slide 49

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 50

```text
TLS Heartbeat Protocol
• Used to check that the peer entity is still alive



• Used to generate activity during idle periods, hence avoiding
  connection closure



• Not to be confused with Heartbleed (bug on TLS implementation
  of the Heartbeat protocol)
```

## Slide 51

```text
Transport Layer Security (TLS)
                      Change
        Handshake                  Alert             Heartbeat
                    Cipher Spec               HTTP
         Protocol                 Protocol           Protocol
                     Protocol

                            Record Protocol

                                  TCP

                                    IP




               Figure 22.4 SSL/TLS Protocol Stack
```

## Slide 52

```text
TLS Handshake Protocol
• Most complex, actual security protocol
• Establishes a master secret and derives secrets from it

• Runs prior to any application data trasmission

• TLS 1.2 consists of 4 phases and 2 round trip
• TLS 1.3 consists of 2 phases and 1 round trip
   • 0 round trip in case of TLS session resumption
```

## Slide 53

```text
TLS 1.2 Handshake Protocol
 • Phase 1, RTT: 1
 • Establishes cipher suite
     • Client offers ciphers she supports
 Cipher suite – combination of:
 • Public-key algorithms (e.g. RSA, DH_DSS, DH_RSA, …)
 • Symmetric-key algorithms (e.g. RC4, 3DES, AES, …)
 • HMAC algorithms (e.g. MD5, SHA-1, SHA-256, …)

 1. A         B : Na, cipher_suite
```

## Slide 54

```text
TLS 1.2 Handshake Protocol
 • Phase 2, RTT: 1
    • Server chooses ciphers (e.g. RSA, AES, SHA-256)
    • Server may send its certificate
    • Server may request client’s certificate




 1. A      B : Na, cipher_suite
 2. B      A : Nb, ciphers, {B, PKB}skCA
```

## Slide 55

```text
TLS 1.2 Handshake Protocol
 • Phase 3, RTT: 2
    • Client may send its certificate
    • client_key_exchange contains the pre-master-
      secret, which is encrypted with the server’s public key




 1. A      B : Na, cipher_suite
 2. B      A : Nb, ciphers, {B, PKB}skCA
 3. A      B : {A, PKA}skCA, {Kpms}pkB,
               {H(msg1|msg2|{Kpms}pkB)}Kab
            Kab:=H(Kpms|”master secret”|Na|Nb)
```

## Slide 56

```text
TLS 1.2 Handshake Protocol
  • Phase 4, RTT: 2
      • finished contains the hash of full traffic seen so far
      • From now on, everything should be encrypted using Kab
        derived from the pre-master-secret




 1.   A      B : Na, cipher_suite
 2.   B      A : Nb, ciphers, {B, PKB}skCA
 3.   A      B : {Kpms}pkB, {H(msg1|msg2|{Kpms}pkB)}Kab
 4.   B      A : {H(msg1|msg2|msg3)} Kab
              Kab:=H(Kpms|”master secret”|Na|Nb)
```

## Slide 57

```text
TLS 1.2 vs TLS 1.3




                     SECURE



       SECURE
```

## Slide 58

```text
Attacks on TLS
 • Beast (chosen plaintext attack)
 • Crime (cookie hijacking)
 • Breach (confidentiality attack)
 • Heartbleed (server memory overread)
 • Poodle (downgrade attack)
 • SMACK (message skipping attack)
 • FREAK (weak cipher export)


   Attack on TLS design
   Attack on TLS implementations
```

## Slide 59

```text
Security is only as good as your weakest link




                     source: NSA
```
