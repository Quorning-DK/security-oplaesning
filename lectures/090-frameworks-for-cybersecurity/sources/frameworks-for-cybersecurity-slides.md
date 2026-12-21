# frameworks-for-cybersecurity-slides.pdf

> Raw text extracted from `frameworks-for-cybersecurity-slides.pdf` (77 pages). Images/diagrams are not included; if a slide looks empty it was mostly a picture.


## Slide 1

```text
Frameworks for Cybersecurity




 Original slides by Oksana Kulyk


                                   11/09/2025 · 1
```

## Slide 2

```text
Plan

• Diamond model to describe cyberattack

• MITRE ATT&CK to describe what attackers do and how
  defenders can spot them.

• Intro to digital forensics (examination of digital evidence)




                                                           11/09/2025 · 2
```

## Slide 3

_(no extractable text)_

## Slide 4

_(no extractable text)_

## Slide 5

_(no extractable text)_

## Slide 6

_(no extractable text)_

## Slide 7

_(no extractable text)_

## Slide 8

_(no extractable text)_

## Slide 9

_(no extractable text)_

## Slide 10

_(no extractable text)_

## Slide 11

_(no extractable text)_

## Slide 12

_(no extractable text)_

## Slide 13

_(no extractable text)_

## Slide 14

_(no extractable text)_

## Slide 15

_(no extractable text)_

## Slide 16

_(no extractable text)_

## Slide 17

```text
Adversary (Who):
    The attacker behind the ransomware. We do not know their real identity, but we have some indicators of their presence:
    - Ransom note demanding 0.8 BTC
    - Bitcoin address: 3GxJ6s4r9Df2W4e2
    - Motive: financial gain / extortion
Capability (What):
    Tools or techniques used:
    - Malware file: 'Important information for candidates.pdf.exe'
    - SHA1: d9a548e1153ef059eeaf291d04a198ce346939b6
    - Function: encrypts files, exfiltrates data
Infrastructure (How):
    Resources used by attacker:
    - Email: info@electoralparty.com
    - Exfiltration IP: 92.263.12.145
    - Bitcoin wallet for ransom: 3GxJ6s4r9Df2W4e2
Victim (Whom):
    Target of attack:
    - Local political party's office
    - Impact: data encrypted and stolen, operations disrupted
    - Threat: public exposure if ransom not paid
```

## Slide 18

_(no extractable text)_

## Slide 19

```text
MITRE ATT&CK; Digital forensics




                                  11/09/2025 · 19
```

## Slide 20

```text
MITRE ATT&CK




               11/09/2025 · 20
```

## Slide 21

```text
Mitre ATT&CK
 •   What it is: ”globally-accessible knowledge base of adversary tactics and
     techniques based on real-world observations”

 •   Main components: Tactics, techniques, subtechniques

 •   Main platform: Enterprise (14 tactics, 211 techniques, 468 subtechniques)
      • Extensions: Mobile, ICS (Industrial Control System)

 •   Other components: Adversary group, software (as tool or malware),
     mitigation

 •   Use cases
       • Systematise description of cyberattacks
       • Plan detection/mitigation measures for specific attack methods
       • Plan red team exercises/adversary simulation (more on that next week)



                                                                                 11/09/2025 · 21
```

## Slide 22

```text
Tactics, techniques, subtechniques (Enterprise)
 Reconnaissance         •   Tactics: what the adversary tries to achieve; “the reason for
 Resource Development       performing an action”
 Initial Access
                        •   Techniques: how does an adversary achieve this action
 Execution

 Persistence            •   Subtechniques: concretization of technique
 Privilege Escalation
                        •   Further concretization: Procedures (e.g. use of a specific tool)
 Defense Evasion

 Credential Access      •   Note: tactics in ATT&CK framework are unordered, and an
 Discovery
                            attack does not have to include all tactics

 Lateral Movement

 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                    11/09/2025 · 22
```

## Slide 23

```text
Tactic: Reconnaisance
Reconnaissance         •   Goal: gather information that can help to plan and execute
Resource Development       the attack → See also the Reconnaissance stage of cyber kill
                           chain
Initial Access

Execution              •   Example of a technique/subtechnique: Gather victim’s
Persistence                identity information/Employee names (T1589.003)
                             • Possible sources: company websites, social media,
Privilege Escalation
                                 previous data breaches…
Defense Evasion              • Identified employees can be further targetted
Credential Access

Discovery
                       •   Attack example: An attacker wants to target the ApexSoft
                           company. From the search on LinkedIn for posts mentioning
Lateral Movement           ApexSoft, the attacker learns that James Stephens has
Collection                 recently gotten a job at ApexSoft as an intern developer.
Command and Control
                           From James’s LinkedIn profile the attacker learns James’s
                           personal email address, and from his Facebook profile, the
Exfiltration
                           attacker learns that James is a fan of Warhammer 40K.
Impact

                                                                                11/09/2025 · 23
```

## Slide 24

```text
Tactic: Resource development
Reconnaissance         •   Goal: acquire resources that can assist in performing the
Resource Development       attack → See also the Infrastructure/Capabilities
                           components of the diamond model
Initial Access

Execution              •   Example of a technique/subtechnique: Compromise
Persistence                Infrastructure/Domains (T1584.001)
                             • Compromise a legitimate domain for further operations
Privilege Escalation
                                 (e.g. sending out phishing emails)
Defense Evasion              • Might increase perceived trustworthiness of the
Credential Access                domain
Discovery
                       •   Attack example: Attacker finds a Warhammer 40K fan web
Lateral Movement           site ”grimdarkzone.net” that has very bad security and
Collection                 compromises it. The attacker hopes that since the website is
Command and Control
                           several years old and has a lot of Warhammer-related
                           content published over the years, it will not cause suspicions.
Exfiltration

Impact

                                                                                  11/09/2025 · 24
```

## Slide 25

```text
Tactic: Initial access
 Reconnaissance         •   Goal: get an initial foothold in the targeted system, which can
 Resource Development       then be expanded to broader access → see also the
                            Weaponisation/Delivery stages of the cyber kill chain
 Initial Access

 Execution              •   Example of a technique/subtechnique:
 Persistence                Phishing/Spearphishing link (T1566.002)
                             • Requires reconnaissance to craft believable phishing
 Privilege Escalation
                                 emails
 Defense Evasion             • Requires target clicking on the link and
 Credential Access               accessing/downloading the content (e.g. malware)
 Discovery

 Lateral Movement       •   Attack example: James gets an email sent by
 Collection                 admin@grimdarkzone.net, advertising a new fan-made game
 Command and Control
                            published on the website.

 Exfiltration

 Impact

                                                                                   11/09/2025 · 25
```

## Slide 26

```text
Tactic: Execution
 Reconnaissance         •   Goal: execute attacker-defined commands on a target host
 Resource Development       → see also the Execution stage of cyber kill chain
 Initial Access
                        •   Example of a technique/subtechnique: User
 Execution                  Execution/Malicious File (T1204.002)
 Persistence                 • Requires active user involvement, due to insider threat
                                 or social engineering
 Privilege Escalation
                             • Requires downloading or otherwise obtaining the file
 Defense Evasion                 beforehand
 Credential Access

 Discovery
                        •   Attack example: James visits the grimdarkzone.net website,
                            downloads the file grimdarkgame.exe and starts it on his
 Lateral Movement           work computer.
 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                11/09/2025 · 26
```

## Slide 27

```text
Tactic: Persistence
 Reconnaissance         •   Goal: establish ways to maintain the initial foothold for
 Resource Development       future access → see also the Installation stage of the cyber
                            kill chain
 Initial Access

 Execution              •   Example of a technique/subtechnique: Valid Accounts/Cloud
 Persistence                Accounts (T1078.004)
                             • Requires access to account credentials
 Privilege Escalation
                             • Might be less detectable compared to use of persistent
 Defense Evasion                 malware or other system modifications
 Credential Access

 Discovery
                        •   Attack example: The executed grimdarkgame.exe file
                            accesses James’s work password stored in browser in
 Lateral Movement           plaintext. The attacker discovers that the password allows
 Collection                 access to James’s email account as well as cloud storage
 Command and Control
                            environment used by ApexSoft employees.

 Exfiltration

 Impact

                                                                                  11/09/2025 · 27
```

## Slide 28

```text
Tactic: Privilege escalation
 Reconnaissance         •   Goal: use the initial compromise to get higher access
 Resource Development       privileges
 Initial Access
                        •   Example of a technique/subtechnique: Account
 Execution                  Manipulation/Additional Cloud Roles (T1098.003)
 Persistence                 • Can modify privileges of existing account or create a
                                new account with extended privileges
 Privilege Escalation
                             • Exploits access management misconfiguration that
 Defense Evasion                often violates least privilege principle
 Credential Access

 Discovery
                        •   Attack example: Attacker identifies a configuration in the
                            company’s cloud environment that allows all developers,
 Lateral Movement           including James, to assign themselves any permissions. The
 Collection                 attacker uses this misconfiguration to assign James's
 Command and Control
                            permissions for full access to the environment.

 Exfiltration

 Impact

                                                                                    11/09/2025 · 28
```

## Slide 29

```text
Tactic: Defense evasion
 Reconnaissance         •   Goal: avoid detection before completing the objectives of the
 Resource Development       attack → see also anti-forensics
 Initial Access
                        •   Example of a technique/subtechnique: Impair
 Execution                  Defenses/Disable or Modify Cloud Logs (T1562.008)
 Persistence                 • Requires corresponding privileges
                             • Too much tampering (e.g. disabling all logs for an
 Privilege Escalation
                                 extended period) can still lead to detection
 Defense Evasion

 Credential Access      •   Attack example: After gaining admin privileges, the attacker
 Discovery
                            disables further logging of activities from James’s account

 Lateral Movement

 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                  11/09/2025 · 29
```

## Slide 30

```text
Tactic: Credential access
 Reconnaissance         •   Goal: obtain credentials to user accounts
 Resource Development
                        •   Example of a technique/subtechnique: Unsecured
 Initial Access
                            Credentials/Credentials in Files (T1552.001)
 Execution                   • Can be accessible either due to user mistake, broken
 Persistence                     trust assumptions or misconfiguration
                             • Another example of T1555 technique: Credentials from
 Privilege Escalation
                                 Web Browsers, see attack example for Persistence
 Defense Evasion

 Credential Access      •   Attack example: Browsing through the code repositories
 Discovery
                            stored in the cloud environment, the attacker finds a private
                            repository that contains a script with hard-coded credentials
 Lateral Movement           to a work account of a user named “s.walker”.
 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                  11/09/2025 · 30
```

## Slide 31

```text
Tactic: Discovery
 Reconnaissance         •   Goal: get a better understanding of the target’s system,
 Resource Development       including assets and infrastructure, that help in progressing
                            towards the attack’s objectives
 Initial Access

 Execution              •   Example of a technique/subtechnique: Account
 Persistence                Discovery/Cloud Accounts (T1087.004)
                             • Requires either access privileges or cloud
 Privilege Escalation
                                 misconfiguration (e. g. exposing information to public)
 Defense Evasion             • Can be used for further lateral movement
 Credential Access

 Discovery
                        •   Attack example: The attacker finds out that “s.walker” is the
                            account of Steve Walker, the IT admin of ApexSoft. Further
 Lateral Movement           exploring the cloud environment, the attacker furthermore
 Collection                 identifies the account of Susanne Crowley, the CEO. The
 Command and Control
                            attacker furthermore discovers that Susanne almost never
                            uses the cloud storage, concluding that she stores most
 Exfiltration
                            sensitive information locally on her computer.
 Impact

                                                                                   11/09/2025 · 31
```

## Slide 32

```text
Tactic: Lateral movement
Reconnaissance         •   Goal: move further through the target environment,
Resource Development       identifying and ensuring access to accounts/assets relevant
                           for the attack objective
Initial Access

Execution              •   Example of a technique: Internal Spearphishing (T1534)
Persistence                 • Using valid accounts and further identified information
                               to send out phishing messages
Privilege Escalation
                            • Harder to detect than valid phishing
Defense Evasion

Credential Access      •   Attack example: Using obtained passwords, the attacker logs
Discovery
                           into Steve’s email account using the web interface. The
                           attacker sends an email to Susanne from Steve’s account with
Lateral Movement           an attached file vnc.exe, claiming that this is a new security
Collection                 tool that provides better protection of employee devices
Command and Control
                           against unauthorised access, and that all the employees
                           should install the tool as soon as possible. Susanne runs the
Exfiltration
                           file on her computer, providing access to the attacker.
Impact

                                                                                 11/09/2025 · 32
```

## Slide 33

```text
Tactic: Collection
 Reconnaissance         •   Goal: gather data of interest to the attacker
 Resource Development
                        •   Example of a technique/subtechnique: Email
 Initial Access
                            Collection/Remote Email Collection (T1114.002)
 Execution                   • Requires previous access to email account
 Persistence                 • Requires ability to access email remote, e.g. via web
                                  interface without IP restrictions
 Privilege Escalation

 Defense Evasion        •   Attack example: The attacker logs into Susanne’s account
 Credential Access          using the web interface and downloads all her emails
 Discovery

 Lateral Movement

 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                11/09/2025 · 33
```

## Slide 34

```text
Tactic: Command and control
Reconnaissance         •   Goal: establish communication from the target’s
Resource Development       compromised system back to the attacker for further
                           instructions/manipulations → see also the Command and
Initial Access
                           Control stage of the cyber kill chain
Execution

Persistence            •   Example of a technique/subtechnique: Remote Access
                           Tools/Remote Desktop Software (T1219.002)
Privilege Escalation
                            • Tools commonly used for non-malicious intent (e.g. by
Defense Evasion                  IT for monitoring/tech support)
Credential Access           • Less detectable than explicit malware
Discovery
                       •   Attack example: Running the vnc.exe file received from
Lateral Movement           ”Steve” allowed the attacker full remote control over
Collection                 Susanne’s computer
Command and Control

Exfiltration

Impact

                                                                               11/09/2025 · 34
```

## Slide 35

```text
Tactic: Exfiltration
 Reconnaissance         •   Goal: obtain data relevant for the attack’s objectives → see
 Resource Development       also Action on Objectives stage of the cyber kill chain
 Initial Access
                        •   Example of a technique/subtechnique: Exfiltration Over Web
 Execution                  Service/Exfiltration to Cloud Storage (T1567.002)
 Persistence                 • Requires attacker access to the cloud storage
                             • Can be helpful in obscuring the network
 Privilege Escalation
                                  communication (e.g. if the specific cloud storage is
 Defense Evasion                  already used by the target)
 Credential Access

 Discovery
                        •   Attack example: The attacker located sensitive business data
                            found on Susanne’s computer and uploaded it to Susanne’s
 Lateral Movement           cloud storage, to which the attacker already has access
 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                  11/09/2025 · 35
```

## Slide 36

```text
Tactic: Impact
 Reconnaissance         •   Goal: Fulfill the attack’s objective → see also the Action on
 Resource Development       Objectives stage of the cyber kill chain
 Initial Access
                        •   Example of a technique: Financial Theft (T1657) → Can
 Execution                  include stealing financial information, conducting fraudulent
 Persistence                transactions, blackmail…
 Privilege Escalation
                        •   Attack example: Susanne is contacted by the attacker, telling
 Defense Evasion            her that the sensitive data of ApexSoft operations, as well as
 Credential Access          Susanne’s emails, have been stolen. Susanne is told to pay a
 Discovery
                            ransom fee, otherwise the attacker threatens to publish the
                            stolen data.
 Lateral Movement

 Collection

 Command and Control

 Exfiltration

 Impact

                                                                                   11/09/2025 · 36
```

## Slide 37

```text
Mapping to ATT&CK from narrative
 •   Mapping attacker’s activity to ATT&CK based   ”…The attacker targetted James S., a
     on existing narrative                         new employee who announced his
                                                   starting internship at ApexSoft on his
 •   Requires someone already analysing and        social media shortly before the attack.
     reporting the results                         The attacker used the knowledge of
                                                   James’s interest in the Warhammer 40k
 •   Example: Description of the ApexSoft attack   universe, of which James extensively
     in media                                      posted online. The attacker sent a
                                                   phishing email to James advertising a
                                                   new Warhammer-based game hosted
                                                   on grimdark.net – a fan website that
                                                   was compromised by the attacker in
                                                   preparation of targetting ApexSoft.”




                                                                                    11/09/2025 · 37
```

## Slide 38

```text
Mapping to ATT&CK from narrative

 ”…The attacker targetted James S., a
 new employee who announced his             T1589.003 (Gather victim’s identity
 starting internship at ApexSoft on his    information/Employee names)
 social media shortly before the attack.
 The attacker used the knowledge of
 James’s interest in the Warhammer 40k
 series, of which James extensively
                                            T1589.003 (Phishing)
 posted online. The attacker sent a
 phishing email to James advertising a
 new Warhammer-based game hosted
                                            T1584.001 (Compromise Infrastructure/Domains)
 on grimdarkzone.net – a fan website
 that was compromised by the attacker
 in preparation of targetting ApexSoft.”




                                                                                     11/09/2025 · 38
```

## Slide 39

```text
Mapping to ATT&CK from raw data
 •   Mapping attacker’s activity to       2025-07- Logs in from Copenhagen, IP
     ATT&CK based on data collected       25 9:15  81.132.12.265
     from the system
                                          …         …
 •   Requires expertise in digital
     forensics → more on that later

 •   Example: Following the attack on     2025-07- Receives an email from
                                          25 12:48 admin@grimdark.net with a link to
     ApexSoft, the online activity of
     James’s account has been analysed.            grimdarkzone.net/grimdarkgame.exe
     The following timeline has been      2025-07- Logs in from Bucharest, IP
     created:                             26 10:34 88.262.156.42

                                          2025-07- Changes his cloud storage access
                                          26 12:21 privileges to ”admin”



                                                                                      11/09/2025 · 39
```

## Slide 40

```text
Mapping to ATT&CK from raw data
  2025-   Logs in from Copenhagen, IP
  07-25   81.132.12.265
  9:15
  …       …


  2025-   Receives an email from
  07-25   admin@grimdark.net with a link to
  12:48   grimdarkzone.net/grimdarkgame.exe
  2025-   Logs in from Bucharest, IP
  07-26   88.262.156.42
  10:34
                                               unusual behaviour
  2025-   Changes his cloud storage access
  07-26   privileges to ”admin”
  12:21


                                                                11/09/2025 · 40
```

## Slide 41

```text
Mapping to ATT&CK from raw data
  2025-   Logs in from Copenhagen, IP
  07-25   81.132.12.265
  9:15
  …       …


  2025-   Receives an email from
  07-25   admin@grimdark.net with a link to    Possibly: T1566.002
  12:48   grimdarkzone.net/grimdarkgame.exe   (Phishing/Spearphishing link)
  2025-   Logs in from Bucharest, IP
  07-26   88.262.156.42
  10:34
  2025-   Changes his cloud storage access
  07-26   privileges to ”admin”                T1098.003 (Account
  12:21                                       Manipulation/Additional Cloud Roles)


                                                                                11/09/2025 · 41
```

## Slide 42

```text
Mini-exercise




  •   Discuss in groups (10 minutes): Which techniques you can identify for each
      tactic from this attack?




                                                                                   11/09/2025 · 42
```

## Slide 43

```text
Initial Access:
     T1566.001 — Spearphishing Attachment
     Delivered malware as 'Important information for candidates.pdf.exe' via email (info@electoralparty.com).
Execution:
     T1204.002 — Malicious File
     User executed the disguised .exe which ran the malware.
Defense Evasion:
     T1036 — Masquerading
     Filename used to appear as a PDF (…pdf.exe).
     T1027 — Obfuscated Files or Information (possible).
Collection:
     T1005 — Data from Local System
     Sensitive data copied or prepared for exfiltration.
Exfiltration / C2:
     T1041 — Exfiltration Over C2 Channel
     Encrypted data sent to external IP 92.263.12.145.
     T1071 — Application Layer Protocols (general outbound comms).
Impact:
     T1486 — Data Encrypted for Impact
     Files encrypted and ransom demanded (0.8 BTC to 3GxJ6s4r9Df2W4e2).
```

## Slide 44

```text
Detection and mitigation measures
 •   Suggestions on how to detect and mitigate a
     specific technique/subtechnique

 •   44 mitigations and 41 data sources enabling
     detection

 •   Example: T1566.002 (Phishing/Spearphishing link)
       • Mitigation: Restrict Web-Based Content
         (M1021), e.g. by only allowing downloads
         from trusted websites
       • Detection: Network traffic (DS0015), e.g.
         noticing connections to suspicious websites




                                                        11/09/2025 · 44
```

## Slide 45

```text
Extension: D3FEND
  • Model: understand the system being defended
  • Harden: make it harder to conduct attacks
  • Detect: identify an ongoing/completed attack
  • Isolate: prevent attacker from reaching other
    system/network components
  • Deceive: lure an attacker into a controlled
    environment
  • Evict: remove attacker’s presence from the
    system/network
  • Restore: recover from the attack




                                                    https://d3fend.mitre.org

                                                                          11/09/2025 · 45
```

## Slide 46

```text
Summary
 • MITRE ATT&CK offers a knowledge base of tactics, techniques and subtechniques
   that can be used in a cyberattack

 • Can be used by both attackers (including red team) and defenders

 • Once specific tactics/techniques are identified, ATT&CK/D3FEND can be used to
   determine fitting detection/mitigation measures


                                    Questions?




                                                                            11/09/2025 · 46
```

## Slide 47

```text
Digital Forensics and Incident Response




                                          11/09/2025 · 47
```

## Slide 48

```text
Digital forensics
  • What it is: examination of digital
    evidence

  • Focus of this course: evidence related
    to cyberattacks

  • Other uses
  • Other kinds of cyber-facilitated crimes
    (e.g. illegal dark net markets)
  • Other kinds of crimes that involve
    digital evidence (e.g. communication
    history)




                                              11/09/2025 · 48
```

## Slide 49

```text
Digital forensics and cybersecurity
  • Detect ongoing or past attacks
  • Identify root causes of attacks
  • Collect evidence for attribution and law
    enforcement

  • Relevant concept: chain of custody

  • Related concepts: intrusion detection,
    incident response

  • Often includes looking for indicators of
    compromise




                                               11/09/2025 · 49
```

## Slide 50

```text
Indicators of compromise
  • ”Technical artifacts or observables that
    suggest that an attack is imminent or is
    currently underway or that a compromise
    may have already occurred.” (NIST)

  • Examples
       • IP addresses
       • Hash values of files
       • Specific executed commands
       • …

  • Can be changed by adversary/become
    outdated → more in next week’s lecture




                                               11/09/2025 · 50
```

## Slide 51

```text
Data sources: Network communications
 •   Evidence of
       • Network connections
       • Transferred data

 •   Specifics to look at
       • IP addresses/domains of suspicious
          connections
       • Unusual requests, e.g. multiple failed login
          attempts
       • Irregularities in transferred data, e.g. large
          outcoming traffic hinting at possible data
          exfiltration




                                                          11/09/2025 · 51
```

## Slide 52

```text
Data sources: Email
  •   Evidence of
        • Receiving phishing emails
        • Sending emails
        • Communication showing insider threat

  •   Specifics to look at
        • Sender of suspicious email
        • Recipients of suspicious email (e.g. to
           identify other possible victims)
        • Content, including URLs
        • Attachments




                                                    11/09/2025 · 52
```

## Slide 53

```text
Data sources: Host
  •   Evidence of
        • File system changes
        • Run processes
        • Connected devices (e.g. USB sticks)
        • Events, e.g. user logins

  •   Specifics to look into
        • Presence of suspicious files
        • Sensitive files accessed/deleted
        • Suspicious websites visited
        • Unusual login activity
        • Suspicious processes running
        • Malware




                                                11/09/2025 · 53
```

## Slide 54

```text
Data sources: Mobile
  • Malware affecting mobile devices, including
    malicious apps


  • Evidence of personal communications
    (insider threat and phishing)

  • Other evidence of malicious behavior, e.g.
    web browsing activity

  • Might overlap with cloud forensics




                                                  11/09/2025 · 54
```

## Slide 55

```text
Data sources: Cloud
  • Similar to on-premise systems: storage
    contents, user access, network
    connections…


  • Increasingly relevant with more
    organisations relying on cloud

  • Challenges
  • Complexity of locating and accessing data in
    large, distributed systems
  • Limited access to physical devices
  • Possible legal issues e.g. if access to detailed
    system logs is needed




                                                       11/09/2025 · 55
```

## Slide 56

```text
Data sources: Cyber-physical systems
  • Specialized assets: Programmable Logic
    Controller (PLC),…


  • Increasingly important as critical
    infrastructure, especially in light of
    geopolitical threats

  • Challenges
  • Availability might be a bigger issue
  • Legacy systems are more common
  • Skill set requires understanding both the
    “cyber” and the “physical” part




                                                11/09/2025 · 56
```

## Slide 57

```text
Data sources: Online
  • Online presence of organisation/employees
  • Can be used to better understand
    reconnaisance phase (e.g. new followers,
    increased views of certain posts…)
  • Can be used as a starting point for phishing
  • Communications and related activities can
    be relevant for insider threat

  • Dark net forums and similar communities
    (including cyber threat intelligence
    communities), e.g. as evidence of published
    leaks




                                                   11/09/2025 · 57
```

## Slide 58

```text
Tools
  •   Specific data sources
        • Memory – Volatility
        • File – Autopsy
        • Network – Wireshark
        • …
        → See also specific distributions, e.g. SIFT workstation

  •   Integrated: EDR (end-point detection and response)
      solutions

  •   Assisting investigation, e.g. Maltego

  •   See also NIST tool catalog: https://toolcatalog.nist.gov




                                                                   11/09/2025 · 58
```

## Slide 59

```text
Example: Attack on NovaTech




                              11/09/2025 · 59
```

## Slide 60

_(no extractable text)_

## Slide 61

_(no extractable text)_

## Slide 62

```text
Example: Attack on NovaTech
 •   You are a digital investigator working for
     NovaTech that recently had their research data                  Timeline:
     leaked and posted on a dark web forum on May
     3rd, 2025. You are asked to investigate the leak     2025-   Leaked data published
                                                          05-03
     and its causes. You are told that Jane Browne, the
                                                          16:34
     head of NovaTech research, is the only one who
     had access to the leaked data.                       2025-   Investigation started
                                                          05-05
 •   Discussion: knowing how the attack happened,         9:00
     which indicators should you expect to find and
     where?




                                                                                          11/09/2025 · 62
```

## Slide 63

```text
Attack on NovaTech: Jane’s laptop
  • Network: communication with an external IP 258.146.42.78 transferring large
    amounts of data
  • Host:
     • Running process ”pwned.exe”
     • New registry entry setting ”pwned.exe” to run each time during user’s login
     • A file ”report.docx” accessed at the same time the registry entry was created
  • Email: a received email from John Smith with ”report.docx” as attachment




                                                                              11/09/2025 · 63
```

## Slide 64

```text
Attack on NovaTech: Timeline
 2025-04-25 11:12   Email received by jane.browne@novatech.com from john.smith@novatech.com with
                    ”report.docx” as attachment

 2025-04-25 12:30   ”report.docx” created on Jane’s laptop


 2025-04-25 12:35   ”report.docx” last accessed on Jane’s laptop


 2025-04-25 12:35   ”pwned.exe” created on Jane’s laptop


 2025-04-25 12:35   ”pwned.exe” added to registry on Jane’s laptop


 2025-04-25 12:36   Communication with 258.146.42.78 established on Jane’s laptop


 2025-05-03 16:34   Leaked data published


 2025-05-05 9:00    Investigation started



                                                                                               11/09/2025 · 64
```

## Slide 65

```text
Attack on NovaTech: John’s laptop
  • Network: communication with an external IP 258.146.42.78
  • Host:
     • Running process ”pwned.exe”
     • New registry entry setting ”pwned.exe” to run each time during user’s login
     • A file ”Wine Experience.docx” created shortly before the registry entry was
        created
     • A file ”report.docx” created shortly after the registry entry was created
  • Email:
     • A received email from victor@wineexperience.com with ”Wine
        Experience.docx” as attachment
     • A sent email to Jane Browne with ”report.docx” as attachment




                                                                             11/09/2025 · 65
```

## Slide 66

```text
Attack on NovaTech: Timeline
                    Email received by john.smith@novatech.com from victor@wineexperience.com with ”Wine Experience.docx” as
 2025-04-25 11:12   attachment

                    ”Wine Experience.docx” created and last accessed on John’s laptop
 2025-04-25 11:14
                    ”pwned.exe” created and autorun registry entry added on John’s laptop
 2025-04-24 11:15
                    Communication with IP 258.146.42.78 established on John’s laptop
 2025-04-24 11:16
                    ”report.docx” created on John’s laptop
 2025-04-24 15:30
                    Email send from john.smith@novatech.com to jane.browne@novatech.com with ”report.docx” as attachment
 2025-04-24 15:47
                    Email received by jane.browne@novatech.com from john.smith@novatech.com with ”report.docx” as attachment
 2025-04-25 11:12
                    …
 …
                    Leaked data published
 2025-05-03 16:34
                    Investigation started
 2025-05-05 9:00

                                                                                                                        11/09/2025 · 66
```

## Slide 67

```text
Attack on NovaTech: Further possible steps
  •   Network: IP 258.146.42.78
       • Check if the IP is connected to other known attacks
       • Check whether there have been any other connections to the IP within NovaTech
          systems

  •   Host: pwned.exe, report.docx, Wine Experience.docx
       • Check if the identified suspicious files are in public malware databases
       • Check if the files are present elsewhere within NovaTech systems
       • Analyse the files to get other useful information

  •   Email: victor@wineexperience.com, john.smith@novatech.com,
      jane.browne@novatech.com
        • Check if any other employee has received email from victor@wineexperience.com
        • Check if any other employee received emails from either John or Jane with suspicious
           attachments within the attack timeline

  •   …

                                                                                         11/09/2025 · 67
```

## Slide 68

```text
Digital investigations process

                                       • Triggered by an event in need of investigation
                  • Protect              (cyberattack, suspicious behavior, request
   Collection     • Acquire
                  • Ensure               from third parties…)

                                       • Might involve different levels of procedural
                  • Recover              rigour (internal investigation of suspicious
                  • Navigate             incident vs. crime investigation by law
 Interpretation
                  • Identify/extract
                  • Analyse              enforcement)



    Report




                                                                                    11/09/2025 · 68
```

## Slide 69

```text
Process: Collection

                                       •   Protect data from further modification
                  • Protect                  • Consider volatility, i.e. how quickly the data changes
   Collection     • Acquire                     (e.g. ongoing network connections vs. hard drive
                  • Ensure
                                                contents)
                                             • Can be a trade-off to stopping the attack as fast as
                                                possible (turning devices off the moment attack is
                  • Recover
                                                detected is not always useful)
                  • Navigate
 Interpretation
                  • Identify/extract
                  • Analyse            •   Acquire data
                                             • Creating images of storage devices and memory
                                                snapshots
                                             • Obtaining logs → be proactive in ensuring that you
    Report                                      have enough data to aquire (see optional readings)

                                       •   Ensure data integrity after acquiring it (e.g. by comparing
                                           hash values of original files vs. acquired image)


                                                                                             11/09/2025 · 69
```

## Slide 70

```text
Process: Interpretation

                                       • Recover deleted data (if needed)
                  • Protect
   Collection     • Acquire
                  • Ensure             • Understand the collected data

                                       • Identify/extract relevant data, narrowing the scope
                  • Recover              as needed —> pivoting might be needed later
 Interpretation
                  • Navigate               • Specific timeline (e.g. if attack time is known)
                  • Identify/extract
                  • Analyse                • Specific users/devices/applications
                                           • Specific files/keywords (e.g. access to
                                              sensitive data)
                                           • Specific file hashes, IP addresses and other
    Report
                                              IoC




                                                                                  11/09/2025 · 70
```

## Slide 71

```text
Process: Interpretation (2)

                                       • Perform the analysis of extracted data
                  • Protect
                                          • Correlating data from multiple sources
   Collection     • Acquire
                  • Ensure                • Using a framework, e.g. mapping found data
                                              to CKC stages, Diamond Model aspects,
                                              MITRE ATT&CK tactics/techniques…
                  • Recover               • Creating a timeline for the attack
                  • Navigate
 Interpretation
                  • Identify/extract
                  • Analyse            → Be aware of biases and alternative explanations
                                       (see also Lecture 1)


    Report




                                                                                 11/09/2025 · 71
```

## Slide 72

```text
Process: Report

                                       • Consider your audience
                  • Protect
   Collection     • Acquire
                  • Ensure             • Be transparent about your sources/decisions,
                                         including uncertainities and knowledge gaps
                  • Recover
                                       • Be aware about your process and chain of custody
                  • Navigate
 Interpretation
                  • Identify/extract     (especially if the evidence might be required for law
                  • Analyse              enforcement)



    Report




                                                                                    11/09/2025 · 72
```

## Slide 73

```text
Anti-forensic methods
 • Goals
    • Avoid detection of the attack as long
       as possible
    • Avoid attribution (more on that next
       week)

 • Methods
    • File deletion with secure methods
       (simple deletion can be recoverable)
    • Log file manipulation
    • Tampering system time, e.g. to disrupt
       timeline creation
    • See also “Defense evasion” ATT&CK
       tactics


                                               11/09/2025 · 73
```

## Slide 74

```text
Intrusion detection
  •   Goal: detect a cyberattack during (or shortly
      after)

  •   Network-/host intrusion detection systems:
      installed either on a network router, or
      individual machine(s) or both

  •   Upon detection, decide on course of action (see
      also Lecture 2)
        • Block, potentially alerting the attacker
        • Redirect to a ”safe” environment
        • Alert the security team/the user
        • ….                                            Source: Suricata.io




                                                                              11/09/2025 · 74
```

## Slide 75

```text
Intrusion detection approaches
 • Rule-based: relying on concrete specification
    • Known malicous indicators
    • Known malicious behavior
    • Deviations from accepted behaviour

 • Anomaly-based: relying on training the system to recognise unusual behaviour →
   depends on quality of training data/model

 • Problems: reliability of detection methods
     • False negatives → attacks get undetected
     • False positives → too many notifications lead to fatigue and ”cry wolf” effect




                                                                               11/09/2025 · 75
```

## Slide 76

```text
Incident response

             • Decide how urgent the threat is and what the first-response steps should be
  Triage


             • Isolate the threat to prevent further damage (by blocking further network communication,
  Contain      resetting accounts, removing files…)

             • Understand what happened and how
  Analyse



             • Remove the threat from the system (measures similar to Contain)
 Remediate



             • Resume ”business as normal”
  Recover




   + Notify the relevant stakeholders (can also be a legal obligation, e.g. due to GDPR)


                                                                                                   11/09/2025 · 76
```

## Slide 77

```text
Summary
 • Digital forensics utilises a number of data sources to collect and interpret digital
   evidence related to a cyberattack

 • Intrusion detection relies on these data sources to detect cyberattacks during their
   execution

 • Indicators of compromise are commonly used in digital forensics/intrusion
   detection to identify malicious activity

 • Incident response process involves multiple steps, including determining first-
   response steps, analysing and stopping the attack, recovering from the attack and
   notifying relevant stakeholders

                                        Questions?


                                                                                   11/09/2025 · 77
```
