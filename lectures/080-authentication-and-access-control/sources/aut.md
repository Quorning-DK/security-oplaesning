# aut.pdf

> Raw text extracted from `aut.pdf` (6 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
86   CHAPTER 3 / USER AUTHENTICATION


           LEARNING OBJECTIVES
           After studying this chapter, you should be able to:
           ◆ Discuss the four general means of authenticating a user’s identity.
           ◆ Explain the mechanism by which hashed passwords are used for user
             authentication.
           ◆ Understand the use of the Bloom filter in password management.
           ◆ Present an overview of token-based user authentication.
           ◆ Discuss the issues involved and the approaches for remote user
             authentication.
           ◆ Summarize some of the key security issues for user authentication.


       In most computer security contexts, user authentication is the fundamental building
       block and the primary line of defense. User authentication is the basis for most types
       of access control and for user accountability. User authentication encompasses two
       functions. First, the user identifies herself to the system by presenting a credential,
       such as user ID. Second, the system verifies the user by the exchange of authentica-
       tion information.
              For example, user Alice Toklas could have the user identifier ABTOKLAS. This
       information needs to be stored on any server or computer system that Alice wishes
       to use, and could be known to system administrators and other users. A typical item
       of authentication information associated with this user ID is a password, which is kept
       secret (known only to Alice and to the system)1. If no one is able to obtain or guess
       Alice’s password, then the combination of Alice’s user ID and password enables
       administrators to set up Alice’s access permissions and audit her activity. Because
       Alice’s ID is not secret, system users can send her e-mail, but because her password
       is secret, no one can pretend to be Alice.
              In essence, identification is the means by which a user provides a claimed iden-
       tity to the system; user authentication is the means of establishing the validity of the
       claim. Note user authentication is distinct from message authentication. As defined in
       Chapter 2, message authentication is a procedure that allows communicating parties
       to verify that the contents of a received message have not been altered, and that the
       source is authentic. This chapter is concerned solely with user authentication.
              This chapter first provides an overview of different means of user authentica-
       tion, then examines each in some detail.


 3.1 DIGITAL USER AUTHENTICATION PRINCIPLES

       NIST SP 800-63-3 (Digital Authentication Guideline, October 2016) defines digi-
       tal user authentication as the process of establishing confidence in user identities
       that are presented electronically to an information system. Systems can use the

       1
        Typically, the password is stored in hashed form on the server and this hash code may not be secret, as
       explained subsequently in this chapter.
```

## Page 2

```text
                                           3.1 / DIGITAL USER AUTHENTICATION PRINCIPLES                            87
         authenticated identity to determine if the authenticated individual is authorized
         to perform particular functions, such as database transactions or access to system
         resources. In many cases, the authentication and transaction, or other authorized
         function, take place across an open network such as the Internet. Equally authen-
         tication and subsequent authorization can take place locally, such as across a local
         area network. Table 3.1, from NIST SP 800-171 (Protecting Controlled Unclassified
         Information in Nonfederal Information Systems and Organizations, December 2016),
         provides a useful list of security requirements for identification and authentication
         services.

         A Model for Digital User Authentication
         NIST SP 800-63-3 defines a general model for user authentication that involves
         a number of entities and procedures. We discuss this model with reference to
         Figure 3.1.
               The initial requirement for performing user authentication is that the user
         must be registered with the system. The following is a typical sequence for registra-
         tion. An applicant applies to a registration authority (RA) to become a subscriber
         of a credential service provider (CSP). In this model, the RA is a trusted entity that
         establishes and vouches for the identity of an applicant to a CSP. The CSP then
         engages in an exchange with the subscriber. Depending on the details of the over-
         all authentication system, the CSP issues some sort of electronic credential to the
         subscriber. The credential is a data structure that authoritatively binds an identity
         and additional attributes to a token possessed by a subscriber, and can be verified
         when presented to the verifier in an authentication transaction. The token could
         be an encryption key or an encrypted password that identifies the subscriber. The



Table 3.1   Identification and Authentication Security Requirements (NIST SP 800-171)
                                           Basic Security Requirements:
  1 Identify information system users, processes acting on behalf of users, or devices.
  2 Authenticate (or verify) the identities of those users, processes, or devices, as a prerequisite to allowing
    access to organizational information systems.
                                          Derived Security Requirements:
  3 Use multifactor authentication for local and network access to privileged accounts and for network access
    to non-privileged accounts.
  4 Employ replay-resistant authentication mechanisms for network access to privileged and non-privileged accounts.
  5 Prevent reuse of identifiers for a defined period.
  6 Disable identifiers after a defined period of inactivity.
  7 Enforce a minimum password complexity and change of characters when new passwords are created.
  8 Prohibit password reuse for a specified number of generations.
  9 Allow temporary password use for system logons with an immediate change to a permanent password.
 10 Store and transmit only cryptographically-protected passwords.
 11 Obscure feedback of authentication information.
```

## Page 3

```text
88   CHAPTER 3 / USER AUTHENTICATION


                  Registration, credential issuance,
                          and maintenance
       Registration                                                Authenticated session
                          Identity proofing          Subscriber/                                  Relying
        authority
                          User registration           claimant                                   party (RP)
          (RA)
                                                                    Au
                                                                       the
              Registration                   ial e                          nt        Authenticated
              confirmation                 nt nc                           Ex icat            assertion
                                       e de sua                              ch d  e
                                      r s
                                   , c /i                                      an pr
                               k en tion                                          ge oto
                             To istra                                                    co
                                                                                            l
                                g
                             Re
        Credential                                                  Token/credential
          service                                                                                  Verifier
                                                                       Validation
      provider (CSP)
                                                                           E-Authentication using
                                                                            token and credential

     Figure 3.1   The NIST SP 800-63-3 E-Authentication Architectural Model


        token may be issued by the CSP, generated directly by the subscriber, or provided
        by a third party. The token and credential may be used in subsequent authentica-
        tion events.
              Once a user is registered as a subscriber, the actual authentication process can
        take place between the subscriber and one or more systems that perform authen-
        tication and, subsequently, authorization. The party to be authenticated is called a
        claimant, and the party verifying that identity is called a verifier. When a claimant
        successfully demonstrates possession and control of a token to a verifier through an
        authentication protocol, the verifier can verify that the claimant is the subscriber
        named in the corresponding credential. The verifier passes on an assertion about the
        identity of the subscriber to the relying party (RP). That assertion includes identity
        information about a subscriber, such as the subscriber name, an identifier assigned
        at registration, or other subscriber attributes that were verified in the registration
        process. The RP can use the authenticated information provided by the verifier to
        make access control or authorization decisions.
              An implemented system for authentication will differ from or be more com-
        plex than this simplified model, but the model illustrates the key roles and functions
        needed for a secure authentication system.

        Means of Authentication
        There are four general means of authenticating a user’s identity, which can be used
        alone or in combination:
           • Something the individual knows: Examples include a password, a personal
             identification number (PIN), or answers to a prearranged set of questions.
           • Something the individual possesses: Examples include electronic keycards,
             smart cards, and physical keys. This type of authenticator is referred to as a
             token.
```

## Page 4

```text
                                         3.1 / DIGITAL USER AUTHENTICATION PRINCIPLES           89
             • Something the individual is (static biometrics): Examples include recognition
               by fingerprint, retina, and face.
             • Something the individual does (dynamic biometrics): Examples include recog-
               nition by voice pattern, handwriting characteristics, and typing rhythm.
                 All of these methods, properly implemented and used, can provide secure user
          authentication. However, each method has problems. An adversary may be able to
          guess or steal a password. Similarly, an adversary may be able to forge or steal a token.
          A user may forget a password or lose a token. Further, there is a significant admin-
          istrative overhead for managing password and token information on systems and
          securing such information on systems. With respect to biometric authenticators, there
          are a variety of problems, including dealing with false positives and false negatives,
          user acceptance, cost, and convenience. Multifactor authentication refers to the use
          of more than one of the authentication means in the preceding list (see Figure 3.2).
          The strength of authentication systems is largely determined by the number of factors
          incorporated by the system. Implementations that use two factors are considered to
          be stronger than those that use only one factor; systems that incorporate three factors
          are stronger than systems that only incorporate two of the factors, and so on.

          Risk Assessment for User Authentication
          Security risk assessment in general will be dealt with in Chapter 14. Here, we introduce
          a specific example as it relates to user authentication. There are three separate concepts
          we wish to relate to one another: assurance level, potential impact, and areas of risk.


                               Authentication
                                logic using                                  Authentication
                                 first factor                                 logic using
                                                                             second factor
                       ol on




                                                                   ol on
                     oc ti




                                                                 oc ti
                   ot ica




                                                               ot ica
                 pr ent




                                                             pr ent
                     h




                                                                h
                  ut




                                                              ut
                A




                                                            A




                                  Pass                                       Pass


                          Fail                                        Fail
 Client                                         Client




Figure 3.2    Multifactor Authentication
```

## Page 5

```text
90   CHAPTER 3 / USER AUTHENTICATION

       ASSURANCE LEVEL An assurance level describes an organization’s degree of cer-
       tainty that a user has presented a credential that refers to his or her identity. More
       specifically, assurance is defined as (1) the degree of confidence in the vetting process
       used to establish the identity of the individual to whom the credential was issued, and
       (2) the degree of confidence that the individual who uses the credential is the individ-
       ual to whom the credential was issued. SP 800-63-3 recognizes four levels of assurance:
          • Level 1: Little or no confidence in the asserted identity’s validity. An example
            of where this level is appropriate is a consumer registering to participate in a
            discussion at a company website discussion board. Typical authentication tech-
            nique at this level would be a user-supplied ID and password at the time of the
            transaction.
          • Level 2: Some confidence in the asserted identity’s validity. Level 2 credentials
            are appropriate for a wide range of business with the public where organi-
            zations require an initial identity assertion (the details of which are verified
            independently prior to any action). At this level, some sort of secure authentica-
            tion protocol needs to be used, together with one of the means of authentication
            summarized previously and discussed in subsequent sections.
          • Level 3: High confidence in the asserted identity’s validity. This level is appro-
            priate to enable clients or employees to access restricted services of high value
            but not the highest value. An example for which this level is appropriate:
            A patent attorney electronically submits confidential patent information to the
            U.S. Patent and Trademark Office. Improper disclosure would give competitors
            a competitive advantage. Techniques that would need to be used at this level
            require more than one factor of authentication; that is, at least two independent
            authentication techniques must be used.
          • Level 4: Very high confidence in the asserted identity’s validity. This level is
            appropriate to enable clients or employees to access restricted services of very
            high value or for which improper access is very harmful. For example, a law
            enforcement official accesses a law enforcement database containing crimi-
            nal records. Unauthorized access could raise privacy issues and/or compromise
            investigations. Typically, level 4 authentication requires the use of multiple fac-
            tors as well as in-person registration.

       POTENTIAL IMPACT A concept closely related to that of assurance level is potential
       impact. FIPS 199 (Standards for Security Categorization of Federal Information and
       Information Systems, 2004) defines three levels of potential impact on organizations
       or individuals should there be a breach of security (in our context, a failure in user
       authentication):
          • Low: An authentication error could be expected to have a limited adverse effect
            on organizational operations, organizational assets, or individuals. More spe-
            cifically, we can say that the error might: (1) cause a degradation in mission
            capability to an extent and duration that the organization is able to perform its
            primary functions, but the effectiveness of the functions is noticeably reduced;
            (2) result in minor damage to organizational assets; (3) result in minor financial
            loss to the organization or individuals; or (4) result in minor harm to individuals.
```

## Page 6

```text
                                            3.1 / DIGITAL USER AUTHENTICATION PRINCIPLES             91
              • Moderate: An authentication error could be expected to have a serious adverse
                effect. More specifically, the error might: (1) cause a significant degradation in
                mission capability to an extent and duration that the organization is able to per-
                form its primary functions, but the effectiveness of the functions is significantly
                reduced; (2) result in significant damage to organizational assets; (3) result in
                significant financial loss; or (4) result in significant harm to individuals that does
                not involve loss of life or serious life-threatening injuries.
              • High: An authentication error could be expected to have a severe or cata-
                strophic adverse effect. The error might: (1) cause a severe degradation in or
                loss of mission capability to an extent and duration that the organization is not
                able to perform one or more of its primary functions; (2) result in major damage
                to organizational assets; (3) result in major financial loss to the organization or
                individuals; or (4) result in severe or catastrophic harm to individuals involving
                loss of life or serious life-threatening injuries.

          AREAS OF RISK The mapping between the potential impact and the appropriate
          level of assurance that is satisfactory to deal with the potential impact depends on
          the context. Table 3.2 shows a possible mapping for various risks that an organiza-
          tion may be exposed to. This table suggests a technique for doing risk assessment.
          For a given information system or service asset of an organization, the organization
          needs to determine the level of impact if an authentication failure occurs, using the
          categories of impact, or risk areas, that are of concern.
                For example, consider the potential for financial loss if there is an authentica-
          tion error that results in unauthorized access to a database. Depending on the nature
          of the database, the impact could be:
              • Low: At worst, an insignificant or inconsequential unrecoverable financial
                loss to any party, or at worst, an insignificant or inconsequential organization
                liability.
              • Moderate: At worst, a serious unrecoverable financial loss to any party, or a
                serious organization liability.
              • High: Severe or catastrophic unrecoverable financial loss to any party; or severe
                or catastrophic organization liability.

Table 3.2   Maximum Potential Impacts for Each Assurance Level
                                                                   Assurance Level Impact Profiles
 Potential Impact Categories for Authentication Errors            1         2          3         4
 Inconvenience, distress, or damage to standing or reputation   Low      Mod       Mod        High
 Financial loss or organization liability                       Low      Mod       Mod        High
 Harm to organization programs or interests                     None     Low       Mod        High
 Unauthorized release of sensitive information                  None     Low       Mod        High
 Personal safety                                                None     None      Low        Mod/
                                                                                              High
 Civil or criminal violations                                   None     Low       Mod        High
```
