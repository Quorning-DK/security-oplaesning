# aac24.pdf

> Raw text extracted from `aac24.pdf` (45 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
Authentication, and Access
         Control
         Rosario Giustolisi
```

## Slide 2

```text
Wiseflaw
```

## Slide 3

```text
Wiseflaw
```

## Slide 4

```text
Authentication vs Access Control




                                   4
```

## Slide 5

```text
Authentication

Why?




                 5
```

## Slide 6

```text
Authentication
Definition
Verify a claim of identity


Examples
Authentication of a server (TLS/Certificates), an identity (e-passport), being a human being (captcha), etc.


Factors
• Knowledge - something you know – password, PIN, key, etc..
• Possession - something you have – smartcard, smart token
• Inherence - something you are – fingerprint, iris, typing dynamics


                                                                                                     6
```

## Slide 7

```text
Knowledge-based Authentication




                                 7
```

## Slide 8

```text
Knowledge-based Authentication




  Guessing




                                 8
```

## Slide 9

```text
Knowledge-based Authentication




  Guessing   Snooping




                                 9
```

## Slide 10

```text
Knowledge-based Authentication




  Guessing   Snooping   Spoofing




                                   10
```

## Slide 11

```text
Knowledge-based Authentication




  Guessing   Snooping   Spoofing   Sniffing




                                              11
```

## Slide 12

```text
Knowledge-based Authentication




  Guessing   Snooping   Spoofing   Sniffing   Server Breach




                                                              12
```

## Slide 13

```text
Knowledge-based Authentication




   Guessing   Snooping    Spoofing   Sniffing   Server Breach




Combinations of attacks

How about solutions?                                            13
```

## Slide 14

```text
Knowledge-based Authentication




  Guessing       Snooping   Spoofing   Sniffing   Server Breach


   •   Long passwords
   •   HTTPS
   •   Login rate limits
   •   Password hashing
   •   MFA
   •   Password wallets                                           14
```

## Slide 15

```text
How to choose a good password?
From Bruce Schneier:
1. Choose a personal sentence (easy to memorize for the user).
2. Take initial letters
3. Combine it with some personal tricks (easy to memorize for the
   user) so that it modifies the sentence to create a robust password.
4. Use it as a master password in a password manager.

e.g.: When I was in Grade 4, I forged my dad’s signature =
W1wiG4,,,1fmds)
                                                                         15
```

## Slide 16

```text
Top initial access vectors ‘25 vs ‘24 - IBM
```

## Slide 17

```text
Passkey (WebAuth)
```

## Slide 18

```text
Passkey registration
Who may add a credential to Alice's account?
• Alice first proves control of her existing account.
• Her authenticator creates a credential (key) for e.g. www.example.com
• The server validates it and binds it to her account.

Authenticator / passkey provider         Server
Private key                              Credential ID + public key
                                         + Alice's account
```

## Slide 19

```text
Cookie-based Authentication
```

## Slide 20

```text
Inherence-based authentication




                                 20
```

## Slide 21

```text
Fingerprint

• Pattern ridges on hands and feets, which are determined before
  birth.

• Pattern ridges are unique and don’t change over the years.

• Well-known method in forensics, used as signature in ancient
  Babylon.


                                                                   21
```

## Slide 22

```text
Fingerprint
Three basic schemes
• Loop (60%), curve pattern, ridges enter and exit the same side
• Arch (5%), not very curve pattern, ridges enter and exit on opposite
  sides
• Whorl (35%), circular pattern, ridges do not exit




                                                                         22
```

## Slide 23

```text
Fingerprint
Fingerprint detection
• Advanced algorithm for digital image recognition
• Identify minutiae
   • Ridge ending
   • Ridge bifurcation




                                                     23
```

## Slide 24

```text
Multi Factor Authentication
• Are a password and a security question two factors?

• What about a security key unlocked with a PIN?
```

## Slide 25

```text
Access Control


                 25
```

## Slide 26

```text
Authentication vs Access Control




                                   26
```

## Slide 27

```text
Access Control
Definition
Process by which use of system resources are regulated according a security policy.


Examples
Authorisation to network services, user spaces, disc quotas, file access, etc.


Mechanisms
1. Authentication
2. Policies (Models)
3. Policy implementations
                                                                                  27
```

## Slide 28

```text
Security policies
Examples Subject Modality Operation Resource
1. Alice can read any public file
2. Alice can write own public files
3. Bob cannot write own public files
4. Alice can downgrade any file
5. Charlie can read any file
6. Alice cannot execute Charlie’s files
7. Alice cannot write Charlie’s files
8. Alice cannot write password files
9. Alice must change password when expires
10. Alice cannot {read, write, execute} any file if password expired

                                                                       28
```

## Slide 29

```text
Security policies
Inconsistency
• Contradiction: can(x) ∧ cannot(x)

Example
4. Alice can downgrade any file
7. Alice cannot write Charlie’s files




                                        29
```

## Slide 30

```text
Security policies – Can you find more?
Examples Subject Modality Operation Resource
1. Alice can read any public file
2. Alice can write own public files
3. Bob cannot write own public files
4. Alice can downgrade any file
5. Charlie can read any file
6. Alice cannot execute Charlie’s files
7. Alice cannot write Charlie’s files
8. Alice cannot write password files
9. Alice must change password when expires
10. Alice cannot {read, write, execute} any file if password expired

                                                                       30
```

## Slide 31

```text
Access Control Models
Model                           Controller

Discretionary Access Control    Data Owner

Mandatory Access Control        Operating System

RoleBased Access Control        Administrator

AttributeBased Access Control   Administrator + Environment




                                                              31
```

## Slide 32

```text
Security policies: DAC (Discretionary Access Control)
Discretionary Access Control
• Typically implemented by DB and OS
• Subject can change permission on own files
   • chmod +x file
• Subject can pass permission on to any other subject
   • chmod 666 file
   • chown user_name file




                                                        32
```

## Slide 33

```text
Security policies: DAC (Discretionary Access Control)
8. Alice cannot write password files
9. Alice must change password when expires
10. Alice cannot {read, write, execute} any file if password expired




                                                                       33
```

## Slide 34

```text
Security policies: DAC (Discretionary Access Control)
8. Alice cannot write password files
9. Alice must change password when expires
10. Alice cannot {read, write, execute} any file if password expired

Some extra bits…
• SetUID: executables run as the owner of the file
• SetGID: executables run as the group of the file

• find / -perm /6000
                                                                       34
```

## Slide 35

```text
Implementation mechanisms: ACM
Access Control Matrix
• Represents the state of permissions
• Rows are subjects
• Columns are objects
• ACM[s,o] represents permissions of s over o
• Size of the matrix is proportional to the system




                                                     35
```

## Slide 36

```text
Implementation mechanisms: ACM
Example


                File1        File2   File3        File4
      Alice     read,write   read                 execute
      Bob       read                 read,write
      Charlie                read                 read, execute




                                                                  36
```

## Slide 37

```text
Implementation mechanisms: ACL and CaL
Access Control List
• Each column of ACM with the specific object




Capability List
• Each row of ACM with the specific subject


                                                37
```

## Slide 38

```text
Implementation mechanisms: ACL and CaL
Access Control List
• Each column of ACM with the specific object




                                                Pros and Cons?
Capability List
• Each row of ACM with the specific subject


                                                             38
```

## Slide 39

```text
Security policies: MAC (Mandatory Access Control)


Mandatory Access Control
• Used only by
   • Military (e.g. Bell-LaPadula, Biba)
   • Highly secure operating systems (e.g. SELinux, AppArmor, Tomoyo)

• Two principles to rule them all
   • All that is not permitted is denied by default
   • Subject, permissions, and objects are grouped

                                                                        39
```

## Slide 40

```text
Security policies: MAC (Mandatory Access Control)
• Bell-LaPadula (confidentiality)
   • No read up: Subject A can read resource R iif class(R) ≤ class(A)
   • No write down: Subject A can write resource R iif class(A) ≤ class(R)

         TOP SECRET                                Write R


         SECRET


         CONFIDENTIAL
                                    Read R

         UNCLASSIFIED

                                                                             40
```

## Slide 41

```text
Security policies: MAC (Mandatory Access Control)
• Biba (integrity)
   • Read up: Subject A can read resource R iif class(A) ≤ class(R)
   • Write down: Subject A can write resource R iif class(R) ≤ class(A)

         HIGHEST INTEGRITY                         Read R


         HIGH INTEGRITY


         LOW INTEGRITY
                                   Write R

         LOWEST INTEGRITY

                                                                          41
```

## Slide 42

```text
Security policies: DAC + MAC

• Systems may utilize more than one AC policy

• Android utilizes both DAC and SELinux
   • DAC allows users and application developers to control access to resources
     based on user-defined permissions (e.g. allow or deny access to location,
     camera, etc.)
   • SELinux enforces security policies and controls how processes interact with
     each other and with system resources. SELinux policies cannot be altered by
     users or applications.

                                                                                   42
```

## Slide 43

```text
Security policies: RBAC
Role-Based Access Control
• Realises non-mandatory security policies (but can co-exist with MAC)
   • Based on permissions associated to each role
   • Can be modified

• Role
   • user, administrator, guest

• Increasingly used by enterprises

                                                                         43
```

## Slide 44

```text
Security policies: RBAC




                          44
```

## Slide 45

```text
Security policies: ABAC
Attribute-Based Access Control
• Focus on attributes associated to
   • Subject (e.g. department, job title, application, etc.)
   • Object (e.g file, patientName, fileSize, password, etc.)
   • Environment (e.g. Intranet, Danmark, time, etc.)

   Example: ITdepartmentUser can change any user password if ITdepartmentUser is in Danmark
            AND password is expired



• Dynamic and fine-grained model

                                                                                              45
```
