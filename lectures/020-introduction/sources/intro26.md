# intro26.pdf

> Raw text extracted from `intro26.pdf` (56 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
Introduction
to Security
```

## Slide 2

```text
Plan - overall

• Security is important

• Security is hard

• Security is fun
```

## Slide 3

```text
Plan - today

• What are we protecting, and for whom?

• What harm are we trying to prevent?

• What access, motivation, and capability do they have?

• What assumptions must remain true?

• What tradeoffs are acceptable?

• Which design choices should we challenge?

• What remains unknown or accepted?
```

## Slide 4

```text
Plan - today

• About this course

• Security model and goals

• Security principles
```

## Slide 5

```text
           The principal security requirements
           and attacker models

           The fundamental cryptographic
           tools in cybersecurity
Contents
           Primary security protocols and
           Internet standards (PKI, TLS)

           Practical techniques for penetrating
           and hardening IT-systems
```

## Slide 6

```text
Books
None!

Mainly online
```

## Slide 7

```text
             Lectures

             DIY Security on the command-
             line
Learning
Activities
             Exercises

             Mini-projects (crypto, defense+
             offense)
```

## Slide 8

```text
             You must submit and have
             approved 1 mid-course mini-
             project.

Mandatory    You must submit and have
Activities   approved 1 final project

             You must be present and
             participate actively in the course
             conclusion workshop
```

## Slide 9

```text
             mid-project will be
             individual

Mandatory
Activities
             final project in group

             Prepare by doing
             exercises from LearnIT
```

## Slide 10

```text
              Written

Examination
              Prepare by doing
              exercises from
              Learnit
```

## Slide 11

```text
Communication
• Use the Learnit forum for topics of public interest
• Use the Learnit anonymous private communication for feedback

• “No-email” policy: Post to the forum.
   (Unless your question is somehow private)


• Lectures: Rosario
• Exercises: Amira, Bryce, Jon, Phi, Suraiya.

• Feel free to drop by 4C03 unannounced.
```

## Slide 12

```text
Schedule
```

## Slide 13

```text
       7.5 ECTS

Load   12 hr/week

       We want those 12 hours
```

## Slide 14

```text
Tips
• Do the work (and the extra-work)!
• Read the material, do the exercises, play and fail…

• Emphasise learning and using the vocabulary
• Adversary, party, resource, trust, …
```

## Slide 15

```text
             ITU hacking club
Extra        https://itunderground.dk/


activities   Danish cybersecurity championships
             https://nationalcybersikkerhed.dk/opgaver/
```

## Slide 16

```text
Questions?
```

## Slide 17

```text
Help us improve the
course.
Tell us what supports or
blocks your learning.
Otherwise we’ll just keep doing it wrong.
```

## Slide 18

```text
Security Model
```

## Slide 19

```text
Is this system
secure?
```

## Slide 20

```text
                 The protection
What is
Cybersecurity?   of computer
                 systems
```

## Slide 21

```text
                 The protection of
                 computer systems
What is
Cybersecurity?
                 Protection from
                 whom?
```

## Slide 22

```text
                 The protection of
                 computer systems

What is
Cybersecurity?
                 Protection from whom?


                 Beware the adversary!
```

## Slide 23

```text
Who is the
adversary?
```

## Slide 24

```text
Vandals
```

## Slide 25

```text
Activists
```

## Slide 26

```text
Criminals
```

## Slide 27

```text
States
```

## Slide 28

```text
Top initial access vectors ‘24 - Google
```

## Slide 29

```text
Top initial access vectors ‘25 - Google
```

## Slide 30

```text
Top initial access vectors ‘25 vs ‘24 - IBM
```

## Slide 31

```text
Growth of vulnerabilities - IBM
```

## Slide 32

```text
Styrelsen for Samfundssikkerhed (The Danish Resilience Agency)
Current threat assessment 2025
• The threat of cyber espionage against Denmark is VERY HIGH. Russia and China, in particular, regularly carry out
cyberattacks against Danish organisations in an attempt to access information concerning foreign and security policy, as well
as information relevant to Denmark's defence.

• The threat of cyber crime against Denmark remains VERY HIGH. Cybercriminals continuously target victims in Denmark
with various cyberattacks, ranging from extensive ransomware attacks to the theft of sensitive information and fraud
targeting individual citizens.

• The threat of cyber activism against Denmark is HIGH, Pro-Russian hackers, in particular, regularly target Danish
organisations with DDoS attacks. In some cases, they also attempt to manipulate operational technology (OT), as when a
Danish water utility was attacked in late 2024. Some pro-Russian hacker groups are likely to have links to the Russian state.

• The threat of destructive cyber attacks is MEDIUM. This is primarily due to Russia's willingness to take risks in its use of
hybrid measures, which may take the form of wiper attacks and attacks against operational technology with limited effects.

• The threat of cyber terrorism is NONE. SAMSIK assesses that no militant extremist actors currently have either the capacity
or the intention to carry out cyberterrorism against Denmark.




  https://samsik.dk/wp-content/uploads/2025/11/Cybertruslen-mod-Danmark-2025.pdf
```

## Slide 33

```text
Security Assumptions
Each (technical/non-technical) assumption is a potential vulnerability
```

## Slide 34

```text
Which security
assumptions?
```

## Slide 35

```text
Security Assumptions
Each (technical/non-technical) assumption is a potential vulnerability




Stuxnet demonstrated how a technical boundary can fail.
```

## Slide 36

```text
Security Assumptions
Each (technical/non-technical) assumption is a potential vulnerability




Stuxnet demonstrated how a technical boundary can fail.
```

## Slide 37

```text
              Password must be at least 16 characters

              Password must have:
              • English uppercase characters (A - Z)
              • English lowercase characters (a - z)
Security      • Punctuation (eg. !, $, #, %)

Assumptions   • Numbers (0 - 9)

              Password must be changed every 3 months

              Password must not be copied and pasted

              …
```

## Slide 38

```text
              Password must be at least 16 characters

              Password must have:
              • English uppercase characters (A - Z)
              • English lowercase characters (a - z)
Security      • Punctuation (eg. !, $, #, %)

Assumptions   • Numbers (0 - 9)

                 Assumptions
              Password           will be
                       must be changed    broken!
                                       every 3 months

              Password must not be copied and pasted

              …
```

## Slide 39

```text
Security Goals
```

## Slide 40

```text
Confidentiality


• Attacks: eavesdropping, man-in-the-middle
```

## Slide 41

```text
Integrity
• Attacks: masquerading, message tampering,
replaying

• July 17, 1586: Thomas Phelippes confounds the Babington
  plot to murder Queen Elisabeth and install Queen Mary as
  regent.

• He intercepted and decrypted a letter, then added:

• “I would be glad to know the names and qualities of the six
  gentlemen which are to accomplish the [deed], ...”
```

## Slide 42

```text
Availability

Attacks: Denial of Service, distributed denial of
service

• December 19-21, 2018: Gatwick drone disruption cost
  easyJet nearly $20 million
```

## Slide 43

```text
Which security
goals?
```

## Slide 44

```text
Security Goals
• What does it mean that a system is secure?


                                        ?

                          accountability verifiability

                        privacy         non-repudiation

                     authentication         access control
                  confidentiality integrity          availability
```

## Slide 45

```text
Security is impossibly hard

   • You must defend against all possible
     attacks
   • Adversary needs to find just one attack
     that works
   • No perfect security
      • (…all possible attacks)


   • Security is measured in the resources
     required of the adversary
```

## Slide 46

```text
Security
Principles
```

## Slide 47

```text
Economy of Mechanism
• “Keep it simple.”

• aka. “simplicity”

• General engineering principle:
  Complex designs yield complex failure analysis.
```

## Slide 48

```text
Open design
• “The security of a system should not depend on the
  secrecy of its protection mechanisms.”

• aka “Kerckhoff’s principle”

• The adversary knows the system (Claude Shannon).

• Systems are hard to build—more scrutiny, less
  defects.

• Hard case: DRM. The user has the device. Sony
  compromises(!) consumers machines in 2005.
```

## Slide 49

```text
  Minimum exposure
• “Minimise the attack surface a system presents to
  the adversary.”

• Reduce external interfaces
  (If you don’t need it, turn it off.)

• Limit information

• Limit window of opportunity.
```

## Slide 50

```text
Least privilege
• “Any component should operate using the least
  set of privileges necessary.”

• I don't have access to ITU mail servers.

• Keynote does not run as root.
```

## Slide 51

```text
 Fail-safe defaults
• “The system should start in and return to a
  secure state in the event of a failure.”

• allowlist, denylist.

• If you lose connectivity to the authentication
  server, don’t let anyone in while it’s down.

• E.g., allowlist ports for firewalls
```

## Slide 52

```text
Complete mediation
• “Access to any object must be monitored and
  controlled.”

• The Maginot line: strong fortifications not extending
  all the way did not help.

• E.g., OS access control to files can be circumvented
  if you have access to the physical disk. (Use crypto,
  then.)
```

## Slide 53

```text
No single point of failure
• “Build redundant security mechanisms whenever
  feasible.”

• aka “defence in depth.”

• Key technique: separation of duties
```

## Slide 54

```text
Psychological acceptability
• “Design usable security mechanisms”

• …let users circumvent them

• Help the user to make the right choice
```

## Slide 55

```text
Which security
goals?
```

## Slide 56

```text
              • Adversary: state-sponsored cyber attacks
              • Assumptions: as few as possible
Wrapping up   • Goals: as many as possible
              • Principles: as many as possible
```
