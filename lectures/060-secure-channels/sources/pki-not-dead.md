# pki_not_dead.pdf

> Raw text extracted from `pki_not_dead.pdf` (19 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
                                     PKI
                                       :It
                                         ’sNotDe
                                               ad,
                                                 Jus
                                                   tRe
                                                     sti
                                                       ng
                                                   Peter Gutmann
                                                University of Auckland
Abstract
Despite enthusiastic predictions in the trade press, an X.509-style PKI has so far failed to eventuate to any significant
degree. This paper looks at some of the reasons behind this, examining why a pure X.509-style PKI may never appear
outside a few closed, highly-controlled environments such as government agencies. On the other hand there are many
instances in which situation- and application-specific uses of certificates can be employed in a manner that avoids the
sho rt
     comi n gsofX. 50 9’so ne -size-(mis)fits-all approach. The paper examines a number of these situation-specific
approaches to working with certificates, and concludes with a collection of useful design rules to consider before
embarking on a PKI project.

1. Introduction
After some false starts, X.509 has slowly evolved into its current incarnation as an extremely flexible PKI model,
especially when its capabilities are being described by X.509 proponents. However, like other flexible objects such as
rubber screwdrivers and styrofoam broadswords, it sacrifices a little bit of utility in trying to be all things to all people.
Its main problem is that generic, all-purpose identity certificates issued by third-party CAs are not, in general, what the
marketplace is demanding. Instead, the marketplace has developed, and continues to develop, more economically
efficient, useful, and imaginative business models.
Unfortunately the original problem that X.509 certificates were designed to solve, access control to an X.500 directory,
is nothing like the problem or problems that need to be solved today. This creates a severe impedance mismatch
between real-world business demands and the traditional X.509 model, as real-world usage must be shoe-horned into
the X.509 model in order to work with certificates. An additional complication is the fact that the X.509 model, tied to
X.500/LDAP directories, hierarchical structures (with cross- and bridge-certification as proposed band-aids), offline
revocation, and assorted other design decisions stemming from its X.500 origins, is unsuited for real-world use
[1][2][3][4], which would instead typically use or require the use of standard business tools and methods such as
relational databases, a non-hierarchical organisation, and online validity/authorisation checking.
The solution to this problem (or solutions, since there are many possibilities) is to adapt the PKI design to the real
world rather than trying to constrain the real world to match the PKI. The problem-solving literature distinguishes
thesetwoa   p proachesa s“ strong”a nd“  we ak”me  thods,wh  er
                                                              es  tr
                                                                   on gme  th odsa reon esd  esi
                                                                                               g nedtos olveas  p ecifictyp
                                                                                                                          e
of problem while weak methods are general-purpose, one-size-misfits-all ones: “     As  tr
                                                                                         o ngme  thod,likeas p ec if
                                                                                                                   ics izeof
wrench, is designed to fit and do an optimal job on one kind of problem; a weak method, like a monkey wrench, is
designe dtoa   dj
                usttoamu   lti
                             plicityofp  roblems ,bu tsolven on eoft h emo  pt i
                                                                               ma lly”[ 5]. A related concept is that of
cognitive fit, matching the tools and techniques that are used to the task to be accomplished [6][7].
The remainder of this paper discusses some of the problems inherent in the weak approach used by the standard X.509
PKI model, and proposes a variety of alternative approaches that range from simple workarounds through to designing
the application to sidestep the problem entirely. Although it is sometimes claimed that many of these issues are known,
this knowledge exists mostly as folklore among PKI theoreticians. No PKI standard, no RFC, no vendor whitepaper
ever mentions these issues. To those not steeped in PKI lore (and folklore), they are virtually unknown. This paper
exists to correct this situation.

2. Background
The pre-history of PKIg    oesb ackt oDi ffi
                                           ea  ndHe  l
                                                     lma  n’ss emi
                                                                 n alpape ro npu blic-key cryptography [8], which
proposed a key directory called a Public File that u se rsc ouldcons ul
                                                                      tt of i
                                                                            n dothe rusers’p ubl i
                                                                                                 ck ey s.Th ePu bl icFile
protected all communications with users by signing them, and would today be called a trusted directory. Realising
some of the shortcomings of this approach, which include the potential performance bottleneck, the fact that it presents
a very tempting target for attackers, and the fact that disablingacce s
                                                                      st ot hed ire
                                                                                  c tor
                                                                                      ya lsod isab le
                                                                                                    su sers
                                                                                                          ’a b i
                                                                                                               lityt o
communicate securely, Kohnfelder in 1978 proposed the concept of certificates [9]. These separate the signing and
lookup functions by allowing a CA to bind a name to a key through a digital signature and then store the resulting
certificate in a repository. Since the repository no longer needs to be trusted and can be replicated, made fault-tolerant,
and given various other desirable properties, this removes many of the problems associated with a trusted directory.


                                                              1
```

## Page 2

```text
2.1 X.509
Somey   earsa ft
               e rKoh  nfelder’st hes
                                    iswa  spu  blished, t
                                                        h eu seofc ertif
                                                                       ica t
                                                                           eswa  si
                                                                                  n cor
                                                                                      p oratedi ntoX. 50 0,ag  l
                                                                                                               oba l
directory of named entities administered by monopoly telcos. The X.500 directory proposed a hierarchical database
model (at a time when the rest of the world had abandoned this approach for the more powerful relational model), with
the path through the directory being defined by a series of relative distinguished name (RDN) components that together
form a distinguished name (DN). At the end of the path is an entry that contains one or more attributes containing the
actual data. In order to protect access to the directory, various access-control mechanisms were proposed, ranging from
simple password-based measures (with or without hashing to protect the password) to the then relatively novel
approach of using digital signatures for access control. In the case of signature-based access control, it was envisaged
that each portion of the directory would have CAs attached to it that would create certificates for access control
purposes. An example of this configuration is shown in Figure 1.

                                          C=NZ
                                          National CA
                                       RD
                                          N
                                                        O=University of Auckland
                                                        Organisational CA
                                   DN           N
                                           RD
                                                                      OU=Computer Science
                                                                      Departmental CA
                                       RD
                                          N
                                                        CN=end user
                                    Figure 1: X.500 directory and certificate model
The original X.509v1 certificate structure very clearly shows these origins. There is an issuer DN and a subject DN (to
place the certificate in the directory), a validity period, and a public key. There is no indication of whether the
certificate belongs to a CA or an end entity (since this information is implicit from the directory), what the key in the
certificate can be used for (there was only one use, directory authentication), what policy the certificate was issued
under (again, there was only one policy, for authentication), or any of the other information without which no current
certificate can be complete. This information was explicitly excluded from certificates because the only intended use
was for directory access control [10]. Although no real directories of this type were ever seriously deployed, PKI
designers and users have had to live with the legacy of this approach ever since.
One of the main conceptual problems of this approach was that it turned simple public keys into capabilities, tickets
that control access rights and that an end entity can use to demonstrate their access to an object. Capabilities have the
problem that they make access review (deciding who has access to what, since a capability can be easily passed on to
others) and revocation extremely tricky [11]. A standard (if clunky) way to address this issue is to change the name of
the object referred to in the capability in order to render it invalid. If selective revocation is requires, this can be
performed by using multiple alias names for an object, one per capability.
X.50  0triedtoa  ddresst her ev ocati
                                    onp  ro blemt hrou ghc ert
                                                             ificat
                                                                  er evo c at
                                                                            ionlist
                                                                                  s( CRLs  ),adigita la nalog u eof1  97 0’ s
                                                                                                                            -
era credit-card blacklists, which in turn were modelled after even earlier cheque blacklists. The standard was rather
vague as to how this was supposed to work, and left all the details up to the CA and/or directory. Other options that
were provided included simply replacing the revoked certificate with the new one, notifying the certificate own     e r“ by
some off-l inepr oc edure” ,an dv ari
                                    ou sot h erapp roach es[12]. The issue of revocation of capabilities/certificates is in
fact so thorny that an entire section of this paper has been devoted to it.




                                                              2
```

## Page 3

```text
                                                                     Fe
                                                       tch             tc h
                                                     Fe
                                              Cert                            CRL
                                                             Check
                                                  Check


                                          Signature

                                        Figure 2: X.509 certificate usage model
The final form taken by the X.509 certificate usage model, in this case for general digital signature verification rather
than direct directory authentication, is shown in Figure 2. The relying party, wishing to verify a signature, fetches a
certificate from a repository, fetches the CRL from the same or another repository, checks the certificate against the
CRL, and finally checks the signature against the certificate. Originally the repository was intended to be the X.500
direc tory,i nprac ti
                    cea sapp liedt odayi t’sanyth i
                                                  ngf  romf  latf i
                                                                  le s,arelat
                                                                            ion ald at
                                                                                     a base, Be rkeleyDB,a   ndtheWi  nd ows
registry, through to a hardcoded local certificate or a certificate included with the data it authenticates. Occasionally, it
really is fetched from a directory.

2.2 Identity vs. Authorisation Certificates
A certificate (or in more general terms a capability) is typically used to address the authorisation problem in distributed
environments, being requi  redtoa  nswe rthequ es ti
                                                   on“   IsuserUp   ermi tt
                                                                          e dtope rformop  erationOonr   e sourc
                                                                                                               eR?”   .A
concrete example of this type of question is “Isu serBo   ba ll
                                                              owe  dtomov   e$1 00 0ou tofb a nka  c
                                                                                                   c ount12 3-456-7 8 9?”.
Implementing this type of operation requires three different mechanisms, authentication, authorisation, and audit, more
usually known as AAA. Pre-PKI protocols like Kerberos were originally designed with the three AAA heads.
Kerberos had taken care of the first and was halfway through the second when, as one author puts i     t
                                                                                                       ,“ public-key
cryptog raph yc amea  l
                      on g .The nwea   l
                                       ld isappea redd  ownar   abbith olef ortwe ntyy ears,a ndwe  ’vejus teme rgedn  ow.
The effect of public key was that we went back and did authentication again, but never re-did authorisation, or did audit
atall”[ 13]. As a result, conventional X.509 PKI provides authentication, but neither authorisation or audit, and even
aft
  ert wod  e cade sofwor  kthere’ss ti
                                     lln osig nofe  i
                                                    th eroft h eset wor equ ir
                                                                             eme n tsev enappe a rin
                                                                                                   gont  heX. 50 9r ad ar
                                                                                                                        .
In abstract terms, an X.509 certificate can be thought of as a signed n-tuple that asserts a predicate p(x1, x2, x3,… xn)
over the fields it contains. Unfortunately, there is no way to indicate exactly what that predicate is. Some examples of
required predicates might include has_read_access_to or can_withdraw_money_from, while the only real predicate that
an X.509 certificate can offer is the tautological is_an_X509_certificate [14]. SPKI certificates, in contrast, assert a
user-defined predicate specified by the issuer of the certificate, so that the relying party can make meaningful
authorisation decisions based on the contents of the certificate [18][19]. These predicates may be arbitrarily complex,
going beyond the basic can_withdraw_money_from example given above to more specialised forms such as
can_withdraw_money_from_account_X_up_to_$Y_per_day, a predicate useful for handling ATM withdrawals. In
addition, SPKI contains the necessary mechanisms for automatically evaluating and processing these authorisation
decisions ( SPKId   oesn’te venre quirepu b li
                                             c-keye  ncryption,i t’spos sibl etoi mpl eme ntite nt
                                                                                                 ir
                                                                                                  elywi ths  ymme  tr
                                                                                                                    ic
cryptography [15]). The X.509 world, consisting purely of identity certificates, provides no equivalent for this
capability.

2.3 Problems with Identity Certificates
The abstract model given in section 2.1, while simple, hides a great many problems. The biggest of these is reflected in
the simple phrase“fetchesac  ertifi
                                  ca t
                                     ef romar   epo
                                                  s i
                                                    to ry”.Si nc eth econceptofag lobaldistri
                                                                                            bu tedd  i
                                                                                                     recto ry( ore ven
ale ssambi ti
            ou slocaldirectory)wa  sn ev errealised,there’sn oc leari deawh eretofetchac ert
                                                                                           ifi
                                                                                             c atef rom,a  n dify ou
hav eac erti
           ficatethere’
                      sno clear idea where to fetch its CRL from. This is a well-known PKI issue, and is termed the


                                                              3
```

## Page 4

```text
“Wh  ichd  ir
            e ctory ?”p roblem.Th   es olutiontha twasa  dop t
                                                             ed,an dthatwor ksr easona blywe  l
                                                                                              li npr acti
                                                                                                        c e
                                                                                                          ,wa  stoincl
                                                                                                                     u de
any certificates that might be needed wherever they might be needed. For example, an S/MIME signature usually
include swi  t
             hi  tallthec erti
                             ficate sne ededt ov eri
                                                   fyi t,an danSSLs   er
                                                                       ver’sc ommu  nicationt ot hec l
                                                                                                     ien tusuallyincludes
with it the certificates needed to protect those communications. Obtaining a new certificate is handled either by out-of-
band means (for example mailing a user and asking for the certificate) or by a lazy update mechanism in which
app li
     c ationsk e epc op iesofa nyc  ert
                                      ificatesthe yma yc  omea crossi ncaseth ey’reu sefulin the future. This approach
nicely solves the certificate distribution problem, at the expense of moving the load across to an even harder problem,
the certificate revocation problem, which is covered in section 3.
Even if th eu serknowswh    i
                            chd  irec
                                    torytolo oki n,th er
                                                       e ’
                                                         sn owa yt ode termin ewh  ichDNs    houl
                                                                                                dbeu   sedt ofinda
certificate,o rwh i
                  chofan   umb  e rofidenti
                                          caln a mesy ou ’researchingonb  elon gst oth ep ersonwh  osek eyy ou’ r
                                                                                                                e
interested in. This is another standard PKIissu e,th e“Wh  ichJohnSmi  th?”p robl em.Asar    e s
                                                                                               ult,thep ost-X.500 form
of X.509 which is in use today turns a key distribution problem into an equally intractable name distribution problem.
Al thou ghi t’spossiblet odisambi  guatename st hrou gha dh ocme asu re
                                                                      ss ucha sa  ddingt hel astfourdi git
                                                                                                         so fau  s
                                                                                                                 er’s
social security number to the DN (as was used in one project which found that there were people with the same first,
middle, and last name in the same OU), the result is a DN which is unique but useless for name lookups since no third
pa rt
    ywi  llk nowh owt  oc onstru ctit
                                    .X. 501’sn a med  esignc r
                                                             it
                                                              eriawou  ldh avema   det hi
                                                                                        n gse venmor  ed i
                                                                                                         f f
                                                                                                           icultbymor  e
or less disallowing name forms that were amenable to automated processing [16], but the issue was resolved in an
amicable manner by everyone ignoring the design criteria.
The naming problem has been solved in a similar manner both within the X.509 framework and outside it with other
certificate designs such as PGP and SPKI/SDSI. SDSI realised that globally unique names would never work except in
a few special cases, and that all that was needed was a name that was meaningful within a limited community [17]. For
ex amp  l
        ewh  ilethen ame“  Joh nSmi   th”isme aningle sswh e nthec ommu   ni
                                                                           tyis“ USA”  ,it
                                                                                         ’sme ani
                                                                                                n gfu
                                                                                                    l when the
co mmu  n i
          tyi srestrict
                      edt o“ Pe op lewh  oarea l
                                               lowe dt ol ogont  othisf i
                                                                        leserver”.SPKIt   h e
                                                                                            npair
                                                                                                edSDSIn  ame swi th
the concept of using the public key as an identifier to provide global uniqueness [18][19].
PGP solved the problem in a less rigorous, but equally effective, manner. Users were allowed to choose any kind of
identifier they wanted for certificates, which generally consisted of an email address and a user name to go with the
address. Since the email address was unique, and PGP was used mostly for email communications, this worked out
reasonably well. For identifying keys internally, PGP also used the public key.
Both PGP and SPKI in effect employ the same conceptual model, using a locally meaningful identifier within a specific
domain  .IfPGP’  sc asethedoma  i
                                ni  simp licitl
                                              ys  e
                                                  tto“e ma iladdre sses” ,wi t
                                                                             hSPKIi   tc anbei  mpliedb ythere st
                                                                                                                r i
                                                                                                                  cted
community in which the certificate is used, for example to authenticate to a particular server. Other examples of such
schemes are credit card numbers, bank account numbers, and social security/tax identifiers that, although they may be
easily confused when presented without any disambiguating context, are meaningful in the particular domain of
application.
X. 509,o nt heoth erh a nd,c ouldn’ta dopt such a simple solution. Since X.509 was intended to be all things to all
people, taking a restricted application domain and creating an application-specific solution for it was out of the
question. On the other hand X.500 DNs fitted no real-world doma      i
                                                                     n ,andwe  r en’tun derst
                                                                                            oodbyt   h
                                                                                                     ev  a
                                                                                                         stma   jori
                                                                                                                   tyof
people using them. The result was that, except for a few carefully managed, centrally-controlled schemes, users
employed a de facto local naming scheme in which they crammed anything they felt like into the DN, so that it became
a (mostly) meaningless blob whose sole purpose was to uniquely identify a public key (the only generally meaningful
element might be, as with PGP, an email address or URL and a user name). As a somewhat extreme example of this,
the author recently encountered a collection of certificates that appeared to originate from Sweden because the
administrator who set up the system had copied a magic DN formula from something else that was (presumably)
located in Sweden. In the resulting certificates, only the common names and email addresses made any sense.
X.509v3 also added an alternative identifier, again based on the public key.
All three approaches, two by design and one by coincidence, therefore eventually found the same solution of using a
locally unique identifier such as an email address and user name within an (implicit or explicit) specific domain, and a
(probabilistically) globally unique blob derived from the public key. The identification issue was therefore mostly
resolved, leading to the next problem: Revocation.




                                                            4
```

## Page 5

```text
3. Revocation
Ash   asa lr
           e adybe  enme  n ti
                             o nede  ar l
                                        ier,c ertifi
                                                   cater evoc ationi  sso me thingt hatdoe sn’
                                                                                             tr e
                                                                                                allywor k, particul
                                                                                                                  arlywh  e n
attempts are made to implement it in the manner envisaged in X.509 [20]. The main reason for this is that the use of
CRLs violates the cardinal rule of data-dr     ivenp rog rammi  n gwh  ichi st hato nceyouh  aveemi  t
                                                                                                     tedad a t
                                                                                                             umy  ouc a n’t
take it back [21]. Viewing the certificate issue/revocation cycle as a proper transaction-processing (TP)-style
transaction, the certificate issue becomes a PREPARE and the revocation a COMMIT, however this means that nothing
can be done with the certificate in between the two because this would destroy the atomicity and consistency properties
of the transaction (TP mechanisms provide a useful analytical model for examining certificate management operations,
and will be the subject of a future paper [22]). Allowing for other operations with the certificate before the transaction
has been committed results in non-deterministic behaviour, with the semantics of the certificate being reduced to a
situ ationd e scri
                 b eda s“ Th isc ertificatei sg oo dun tilt
                                                          h ee x pira t
                                                                      iond  ate,un l
                                                                                   e s
                                                                                     sy ouh earo t
                                                                                                 h erwise
                                                                                                        ”[  23] which is of
little value to relying parties. It is for this reason that digital signature laws such as the UNCITRAL Model Law on
Electronic Signatures [24]don     ’te v ent ou cht heser evoc ation -related issues. This problem is complicated by the
existence of two schools of thought on how revocation information should be reported, the accuracy school, which
holds that the indicated revocation time should be the time reported by the user (even if it leads to backdated
revocations), and the consistency school, which holds that the indicated revocation time should be the time of CRL
issue (even if it leads to losses due to delays in marking a certificate as revoked). Neither of these options are
particularly palatable.

3.1 Problems with CRLs
CRLs have a number of problems that make them difficult to work with and unreliable as a certificate status
propagation mechanism (at a recent conference that covered PKI implementation experiences, speakers for large
organisations such as Boeing and J.P.Morgan specifically singled out revocation as a major problem area [25][26]).
The general problem t   h atnee
                              dst ob  esolved,andt heon etha tCRLsdon  ’treallys olve,ist hatcrit
                                                                                                icalap pli
                                                                                                         ca t
                                                                                                            ions
(which usually mean ones where a lot of money is involved, but can be extended arbitrarily to cover whatever the
relying parties consider important enough) require prompt revocation from a CRL-centric world view, or require real-
time certificate status information from a more general world view. Attempting to do this with CRLs runs into a
number of problems.
The CRL concept is based on the credit-card blacklistst   ha
                                                           twe  reu sedi nthe197 0’si nwh  ichc reditcardc  ompa nies
would periodically print booklets of cancelled card numbers and distribute them to merchants. The merchants were
expected to check any cards they handled against the blacklist before accepting them. The same problems that affected
credit-cardbl acklist
                    sthe na reaffectingCRLst   oda y:t h eblacklistsaren ’ti
                                                                           ssu
                                                                             edf requ  entl
                                                                                          ye  nought ob ee  ff
                                                                                                             ec t
                                                                                                                ive
against an attacker who has compromised a card or private key, they cost a lot to distribute, checking is time-
consuming, and they are easily rendered ineffective through a denial-of-service attack (to ensure that your card is never
blocked through a blacklist, make sure the blacklist is never delivered).
When a CA issues a CRL, it bundles up a blacklist of revoked certificates along with an issue date and a second date
indic ati
        n gwh  ent hen extb lacklistwi  llbec omea  v ail
                                                        able.Ar   elyi
                                                                     ngpa  rt
                                                                            yt h atdoe sn’th av eac  urrentCRLi  se xpec ted
to fetch the current one and use that to check the validity of the certificate. In practice this rarely occurs because users
an d/ora p pli
             c at
                ion sdon ’tkn owwh    eretog  ofo raCRL(    the“ Wh ichdi rectory”p ro blemc  ov eredi ns ect
                                                                                                            ion2.3), or it
takes so long to fetch and check that users disable it (in one widely-used application enabling CRL checking resulted in
every operation that used a certificate being stalled for a minute while the application groped around for a CRL, after
which it timed out and processing continued as before), or they simply c    a n’tbeb  othere da ndpu  tthingsof fu nt
                                                                                                                    ilthe  y
ca n’td oa ny t
              h i
                nga  nymo  re( assumi  ngt heye ve nk  nowt h esig ni
                                                                    fi
                                                                     c anceofar   evok edc e r
                                                                                             tificatea ndd on ’tj
                                                                                                                u s
                                                                                                                  tinterp  r
                                                                                                                           et
the failure to perform as an error in the application) [27]. Other applications treat all certificates from a CA as invalid
once the current CRL has expired, possibly a move to force users to fetch new CRLs rather than just ignoring the whole
issue, although in this case the problem was solved when users discovered that if they simply deleted the CRL their
ap plicationwou  ld“ wor k”a g ain.I  na dditi
                                             o n,mos  tCRL-using applications will continue to use the current CRL (no
matter how out of date it is) until its expiry date, turning the revocation check into an empty ritual in which the same
obsolete information (the default Microsoft CRL interval, for example, is a full week) is consulted again and again to
d etermin eac  ert
                 ificat
                      e ’s“cu rrent”v  alidi
                                           ty[ 28].
Moving beyond the user interface problems (which will inevitably affect any certificate status mechanism, no matter
hows oph isticated),t
                    herea rean u mbe rofpr ac t
                                              ica liss
                                                     ueswi  t
                                                            hCRLs  .I no rde rt
                                                                              og  u arante etimelystatusu pdates,it’s
necessary to issue CRLs as frequently as possible, however the more often a CRL is issued the higher the load on the



                                                              5
```

## Page 6

```text
server that holds the CRL, on the network over which it is transmitted, and (to a lesser extent) on the client that fetches
it. Issuing a CRL once a minute provides moderately timely revocation (although still not timely enough for cases such
as Federal Reserve loans where interest is calculated by the minute) at the expense of a massive amount of overhead as
each relying party downloads a new CRL once a minute. This also provides a wonderful opportunity for a denial of
service attack on the CA in which an attacker can prevent the CRL from being delivered to others by repeatedly asking
fori tthems e l
              ves.Ont  heot herh andd ela yingth ei s
                                                    su ancet ooncea  nh  ouro ron ceada   yd oesn ’
                                                                                                  tpr ov i
                                                                                                         d efora  n yk ind
of timely revocation.
Another problem encountered with CRLs is that there are no real mechanisms available for charging relying parties for
revocation checking. When a CA issues a certificate the user is charged a fee by the CA, with the amount being
charged depending on how much checking the CA does before it issues the certificate. On the other hand CAs are
expected to create and issue CRLs for free. Neither the user nor the CA are in a good position to know how often the
certificate will have to be validated, or by whom, or what degree of latency will be acceptable. This is not merely a
non-incentive for CAs to pay much attention to CRLs but an active disincentive, since creating and distributing them
requires processing time, one or more servers, and significant amounts of network bandwidth (CRLs can become quite
large, and many clients can fetch these large CRLs). For PKIs sized at tens of thousands of users, multi-megabyte
CRLs are not uncommon, and the potential size of CRLs for hypothesised national CAs/PKIs is unpleasant to
contemplate. For example the Johnson and Johnson PKI, with 60,000 users, had a CRL over a megabyte in size after
its first year of operation [29], requiring that users fetch several million times more data than necessary for any
certificate check (the entire CRL had to be fetched to obtain the effect of a boolean valid/not valid flag). The problem
wa  s“ sol ved”i nt hi
                     si nstancebyon   lyi ssuingaCRLon      ceawe  eka n dc ac hi
                                                                                ngo l
                                                                                    dc o pi
                                                                                          e soft heCRLt   ot urniti n
                                                                                                                    tot
                                                                                                                      he
ritual check described earlier, both being relatively common approaches whenever this problem raises its head. The
problem can also be addressed by protocols such as OCSP (see section 3.3), which allow for status queries to be signed
by relying parties, thus allowing the CA to bill them for the query.
A more general form of the problem of who pays for revocation is the problem of who pays for general PKI operations.
For example in the SET PKI the issuing bank carries the cost (and associated risk) of handling certificate enrolment and
issue while the acquiring bank obtains all the benefits. While this could be mitigated to some extent by sharing the cost
ac r
   os sbo thb an ks,itwa  son eoft  hema  nyn ail
                                                si nSET’  sc  offi
                                                                 n.An   othe rap pro acht ot hep r
                                                                                                 o bl
                                                                                                    emi  st
                                                                                                          oc ha
                                                                                                              rgeaper-
certificate-use transaction fee to cover the cost of running the PKI. In one project run by the US General Services
Administration, the cost ranged from 40¢ to $1.20 each time the certificate was used [1], a considerable disincentive for
the use of certificates. In Sweden, certificates issued to citizens are free, but a validity check costs €0
                                                                                                          .25,thep
                                                                                                                 rice
apparently inspired by the cost of a postage stamp [30]. This problem was foreseen as long ago as 1994 in a MITRE
study which estimated that most of the costs of running a PKI arose from the cost of managing revocation [31]. The
approach that is currently more generally used is to bury the per-transaction costs elsewhere, although how well this
will work when the PKI project leaves the pilot stage remains to be seen.
One approach that has been proposed to address this is to view the issue in terms of a quality-of-service (QoS) problem
in which users can pick and choose the PKI services and capabilities that they require based on the value and
constraints of their transactions [32]. With this approach, certificate users are allowed to tune their PKI requirements
based on parameters such as certificate freshness, time for validation, cost to validate, time to issue, and time to
revoke/invalidate, rather than having to use the normal take-it-or-leave-it approach in which a single solution (with the
QoSt   argetb ei
               n g“ wh  at
                         eve rtheX. 5 09st
                                         a nda rds ays”)ise xpe ctedt ome  eta lln eeds.Th  isison  eoft hef ewpr  opos
                                                                                                                      als
utilising the X.509 framework that approaches the problem as an exercise in meeting user requirements rather than of
forcing a fixed standard onto whatever the user wants to do.

3.2 Proposed Workarounds for CRL Shortcoming
A problem with CRLs with built-in lifetimes is that they all expire at the same time, so that every relying party will
fetch a new CRL at the same time, leading to huge peak loads whenever the current CRL expires. In effect CRLs
contain their own built-in distributed denial-of-service (DDOS) attack. One proposed solution to this problem is to
stagge rCRLe    xpiryt i
                       me sfo rdi f
                                  ferentc lassesofc ertific
                                                          ate
                                                            ss oth atth eyd on’ta l
                                                                                  lex pirea tthes amet  ime ,althoug h
scheduling the CRL times while still providing some form of timeliness guarantee is sure to prove a tricky exercise.
Another approach is to over-issue CRLs so that multiple overlapping CRLs exist at one time, with a relying party who
fetches a CRL at time n being fed a CRL that expires at time n + 5 and a relying party who fetches it at time n + 2 being
fed one that expires at time n + 7. Assuming that CRL fetching patterns follow a certain distribution, this has the
potential to lighten the peak loads on the server somewhat [33] at the expense of playing havoc with CRL semantics.




                                                             6
```

## Page 7

```text
Yet another approach is to segment CRLs based on the perceived urgency of the revocation information, so that a CRL
wi t
   har   easonc odeof“  k eyc o mpr omi se”wou   ldbei  ssuedmor  ef re
                                                                      qu entlythanon   ewi t
                                                                                           har  ea s
                                                                                                   onc od eof“ affil
                                                                                                                   iati on
ch ange d”.Th  i
               ss  egme ntingd  oesn ’
                                     tr educ et her equ estr
                                                           a t
                                                             ebu  tcan reduce the amount of data transferred so that it
takes less time to service an individual request. Segmenting CRLs has the side-effect that it introduces security
problems since an attacker who has performed a key compromise can use the compromised key to request that a
revocation for it be placed in a low-priority CRL, ensuring that the key is both regarded as safely revoked by the CA
but at the same time will still be valid until the next low-priority CRL is issued at the end of the day or week [34].
Solving this problem requires very careful protocol design and extensive amounts of checking and safeguards at every
step of the revocation process.
Yet another approach involves delta CRLs, which have one large long-term CRL augmented by a number of smaller,
short-term CRLs that modify the main CRL. There appears to be little real-world experience in the use of any of these
mechanisms, although discussions on PKI mailing lists indicate that attempts to implement them will prove to be an
interesting experience. Beyond this there exist even more approaches to the problem, tinkering with CRL mechanisms
is a popular pastime among PKI researchers.
One possible solution to this problem is used in SET, which takes advantage of the fact that certificates are tied to
credit cards to avoid the use of CRLs altogether. SET cardholder certificates (which are expected to be invalidated
relatively frequently) are revoked by revoking the card that they are tied to, merchant certificates (which would be
invalidated far lessfreq uen t
                             ly)a r
                                  erev okedbyr  emov  ingth emf romt   hea cqu ir
                                                                                ingb ank ’
                                                                                         sd  atab ase,anda cqu ire
                                                                                                                 r
payment gateway certificates (which would almost never be invalidated) are short-term certificates that can be quickly
replaced. This process takes advantages of existing mechanisms for invalidating certificates, or designs around the
problem so that revocation in the manner expected of other PKIs is never needed. A similar type of scheme that
designs around the problem is used in Account Authority Digital Signatures (AADS, ANSI X9.59), a simple extension
to existing account-based business infrastructures in which public keys are stored on a server that handles revocation by
removing the key. To determine whether a public key is valid, the relying party fetches it from the server [35][36][37].
The original (and most widely-used) ssh key management system works along similar lines, tying keys to Unix user
accounts [38][39].
SPKI takes a slightly different approach by implicitly making validation part of the certificate-processing operation.
SPKIp   refer sreva li
                     da tion ,representingapos   i
                                                 tives  t
                                                        ateme n tabou tac e r
                                                                            tif
                                                                              ic at
                                                                                  e’sv a l
                                                                                         id it
                                                                                             y,toCRLs   ,wh ichr ep resenta
negative statement, since positive assertions are much more tractable than negative ones (consider, for example, the
relatived ifficult
                 ie sofp  r oving“ Aliense  xist”vs .“ Aliensd o n’
                                                                  te xist”).Th  i
                                                                                stra nsformst  heX. 50 9a ss
                                                                                                           er t
                                                                                                              ion“  This
certificatei sgoo du  ntilt hee xpirat
                                     iond  ate, unlessy ouh  earoth erwis e”into“ Th isc ertifi
                                                                                              cateisg oo du ntilthistime ” .
The time interval in this case is far less than the traditional year granted to X.509 certificates (or 20 years for major CA
certificates [40]), but is instead based on a risk analysis of potential losses due to excessively long certificate validity
periods. In order to avoid clock skew problems (which is virtually guaranteed in Windows machines, which can be out
by minutes, hours, days, or even years in extreme cases [41]), SPKI also allows for one-time revalidations which
guarantee that the certificate is valid for a single transaction (other applications of this concept are covered in section
5.1).
A concept that has been proposed for avoiding revocation is to use extremely short-lived certificates [23][42]. This is
explicitly addressed in SPKI, and can be implemented in X.509 by fiddling with certificate validity periods. Apart
fr
 omr  e qu i
           ringp reciselysync hronisedcloc k
                                           sf ora l
                                                  lprincipa ls,itdo esn’tqu itea voidt her ev ocat
                                                                                                 ionp  r
                                                                                                       ob l
                                                                                                          e ms inc
                                                                                                                 e
ther
   e ’ss ti
          lla need for some form of revocation/prevention of revalidation if a private key is compromised [43].
Another approach that can be taken to avoid revocation is to try to address the problem in an application-specific
manner. Consider the case in which authority-to-individual communications such as for tax filing purposes need to be
secured. The obvious solution is to use S/MIME or PGP-secured email. A much simpler solution is to use an SSL web
serve rwi thapp r
                opr iateacc essc ontr
                                    o lme a sures.“  Rev ocation”is handled by disabling access for the user and is
therefo reinstanta
                 n e ous(the r
                             e ’snoCRLp    ropag a t
                                                   ionde  l
                                                          ay ),con si
                                                                    st
                                                                     en t
                                                                        lya pp l
                                                                               ie d(youd o n’tha vetowor  rywh  eth e
                                                                                                                    rt he
client software will check for revocation or not), and effectively administered (from the server containing the data, not
ane x ternalCA) .Ot  herissu ess ucha sthe“ Wh  ic hd i
                                                      rec t
                                                          ory ”a nd“ Wh i
                                                                        c hJ ohnSmi  th”p roblema  lsod isappea r
                                                                                                                ,s ince
ev eryon ek n
            owswh    othet axde  par
                                   tme nti sa ndt het axd epa rt
                                                               me  ntknowswh   oi ts“users”a rev iathed oma  i
                                                                                                             n-specific
ID described in section 2.3.
SSL itself already provides an example of revocation being handled in an application-specific manner. Using the
X.509CRLr     easonc odesa su sagecases,“ keyc ompr omi se”i sunli
                                                                 k elytob eu  seful unless the attacker helpfully
in
 formst  h es erveradmi nist
                           ratorthatthey’ vestolent heirkey ,“af
                                                               fili
                                                                  a t
                                                                    ionc  hanged”i  sh andl edbyob  tainingan  e w


                                                             7
```

## Page 8

```text
certificate for the changed server URL (this is in effect the capability-revocation approach described in section 2.1,
althou ghi tb ec ome ssome wha timpr actic alwh  enth esu bjectisape  rson )
                                                                           ,“su perseded”ish  a
                                                                                              n dledi nt hesamewa   y,an d
“ce ssationofop   erati
                      on”ish  andledbys  h utti
                                              ngdo  wnt  hes erver.I nn on eoft hesec asesisrevoc ation of much use. It is
fort hisr easont  hatthewh oleSSLc   ert
                                       ific at
                                             ema   nageme  ntproc e
                                                                  ssh  asbe enr eferredtoas“ cer t
                                                                                                 ificat
                                                                                                      ema  nu fact
                                                                                                                 u ri
                                                                                                                    n g”
rather than PKI [44], since the only real infrastructure component present is the one that, once a year, exchanges the
client’sc red i
              tc ardn umbe rf orac ollectionofb   i
                                                  ts.

3.3 Online Revocation Authorities
A recent solution that has been proposed for the revocation checking problem is the Online Certificate Status Protocol
(OCSP) [45]. The OCSP model provides a responder that can be queried online and that relies on CRLs or other,
unspecified certificate management mechanisms to provide revocation information about a certificate. The model for
OCSP usage is shown in Figure 3. Compare this with the CRL-based model of Figure 2, in which obtaining up-to-date
certificate status information could entail downloading a CRL with thousands of entries every few minutes, delta CRLs
and other kludges notwithstanding. This represents an extraordinarily inefficient means of disseminating revocation
informa  ti
          on ,s incei t
                      ’snec essaryforar  elyingpa rtyt or epea tedlyf et
                                                                       chah  ug en  umb  eroftotal
                                                                                                 lyi rrel
                                                                                                        ev antentriesin
order to obtain status information for the one certificate that they care about, at the same time placing a heavy load on
the CA that sources the CRLs [46]. In DNS terms, this operation is like doing a full zone transfer for each address
lookup operation.

                                                                    OCSP
                                                                  Responder


                                                   Fetch                  Validate

                                               Cert

                                                   Check


                                           Signature

                               Figure 3: Certificate usage model with OCSP responder
In effect the OCSP responder functions as a special-purpose CRL creation mechanism, which solves many of the
problems inherent in monolithic CRLs by creating a one-off, fresh, single-entry CRL in response to a query. This
property also comes with a cost, however. Instead of being able to prepare a CRL as a background, offline operation,
the CA must now perform a certificate lookup/check and OCSP pseudo-CRL creation operation for each query
(although alternative, somewhat more lightweight approaches have also been proposed [47]). In order to make OCSP
ec onomi c all
             yfe asibl
                     e ,it
                         ’snecess a
                                  ryforth eCAt   oc h argef oreachr  evoc a t
                                                                            ionc heckino  rdertoc overthe irc osts.Th is
is provided for in OCSP by signing requests to identify the sender for billing purposes, an approach used in the Identrus
PKI.
This leads to an immediate split in revocation checking mechanisms based not on abstract technical concepts but on
real-world, economic terms. It also illustrates a special case in which CRLs are, despite all of their shortcomings,
valuable. This occurs when a revocation check is, quite literally, worthless. For example consider signed executables
such as ActiveX controls. A vendor buys a (relatively) cheap code-signing certificate from a commercial CA and signs
all the software they like, which is distributed over as many machines as they can get it to. With an installed base of
some hundreds of millions of Windows machines, all containing hundreds of ActiveX controls, the costs involved in
providing any sort of useful online revocation checking service for code-signing certificates would be astronomical.
Low-a  s suran
             c ee ma i
                     lc  er
                          t i
                            fi
                             catesa rea  nothere xampl ewh eres e r
                                                                  iousrevoc at
                                                                             ionh and lin gi sn
                                                                                              ’tf inan cial
                                                                                                          lyf e
                                                                                                              asible.
As a result, there is a strong financial incentive for CAs to do as little as possible in terms of handling revocations for
these certificates beyond paying lip service in the form of an infrequently-issued CRL located at some semi-



                                                              8
```

## Page 9

```text
documented location. In scenarios such as this, CRLs are perfect. Another special-case potential use for CRLs is as a
form of zone transfer from one repository to another when a large number of certificates need to be revoked at once, for
example due to a company division closing down. A final special-case situation in which CRLs are useful is when
there exists some statutory or contractual obligation to use them, so that a relying party needs to be able to claim CRL
use for due diligence purposes or to avoid liability in case of a dispute.

3.4 Problems with OCSP
Although OCSP has many advantages over CRLs, its major shortcoming is that instead of providing a simple yes/no
response to a validity query, it instead uses multiple, non-ort
                                                              h ogonalcert
                                                                         if
                                                                          icates tat
                                                                                   usv alue
                                                                                          sb ecaus
                                                                                                 eitc an
                                                                                                       ’tp r
                                                                                                           ovide a
trulyd ef
        initivea nswe  r.Th epos   si
                                    bl erespon s
                                               est oaqu   eryare“not-re
                                                                      vo ke
                                                                          d”( co nfusi
                                                                                     n glyl
                                                                                          abe l
                                                                                              led“good”int h
                                                                                                           eOCSP
spe cif
      icat
         ion ),“ r
                 ev ok ed”,an d“  un known ”,wh ere“ n otr evo
                                                             k ed”do es
                                                                      n’tnecessa ri
                                                                                  lyme an“ OK”a nd“u nknown ”could
mean anything from“    thi
                         sc er tifi
                                  ca tewa sn everissu ed ”to“itwa sissu
                                                                      edbu tIc ou l
                                                                                  dn’tf i
                                                                                        ndaCRLf  orit”.Thisleadst o
thep eculiars it
               u at
                  ionofame    c h anisml abelledanon  lin ecer
                                                             tific
                                                                 atestat
                                                                       usp r
                                                                           otoc olthat,ifas
                                                                                          k ed“Isthi
                                                                                                   sav ali
                                                                                                         d
certifi
      cate”a n dfedaf  reshly-iss ue dc ert
                                          ifi
                                            c a
                                              tedc an ’tsa yyes,andiffeda nEx ce lspreadshe
                                                                                          e toranMPEGofac    at
                                                                                                              ,
can ’tsayn o.Con   t
                   ra stthi
                          swi  tha  notheron li
                                              nes tatusp  rot
                                                            ocolinu seforthel
                                                                            a std ecadeors o,cre
                                                                                               ditcardauthoris
                                                                                                             ati
                                                                                                               o n,
for which the returned status information is as traigh tforward“ Authori
                                                                       sed”or“ De c l
                                                                                    ined”(wi t
                                                                                             hano pt
                                                                                                   ionalsideo r
                                                                                                              der
of reasons as to why it was declined).
This vagueness is at least partially the fault of the original CRL-based certificate status mechanism since a CRL can
only provide a negative r esult,sot h atth efa ctt hatac e r
                                                           tifica
                                                                teisnotp resen tinaCRLdo     esn’
                                                                                                tme a nthati twasever
iss
  u edori sstillvalid .Fo  rso meOCSPi     mpl  eme  nt
                                                      a t
                                                        ion sthe“ Icoul
                                                                      dn ’tfindaCRL”r     e s
                                                                                            ponsema  yber epo rt
                                                                                                               edas“ not
revok ed/
        goo d” ,orwi  llbei nterp reteda s“ g ood ”byr  elyingpa rti
                                                                   essinceit’sn  otth es amea s“revoke d”wh  ic
                                                                                                              his
assume dtobe“   notg oo d”( op inion sont  hee  xa ctsema n t
                                                            icsoft hevari
                                                                        ou sr espo ns esv arysome wha tamon  g
implementers).
The fundamental problem with blacklist-based approaches such as CRLs and OCSP is that they ask entirely the wrong
question — “ Hast hi
                   sbe enrev ok ed?”— wh    eni  nf actwh  at’sr equ i
                                                                     re disa  na nswe  rtot heq uestion“ Ist hiscu rren tly
vali
   d ?”.Th  i
            sp r
               obl e
                   mi  snots ome t
                                 h ingt h atca nb  ee asi
                                                        lyf  ixed, bec auset h at’sth eon lyqu estion that a blacklist is
capable of answering. SPKI, in contrast, gets it right with its use of a certificate revalidation process.
A related problem (which affects CRLs more than OCSP itself) is that, as with their 1970s credit-card-blacklist cousins,
they represent an inherently offline operation in an almost completely online world. Credit card vendors realised this
when they went to full online verification of each transaction in the 1980s. As with online credit-card checks, a
response to a query abou tac e rt
                                ificateon lyn eedst or et
                                                        urnas  impl ebo oleanv al
                                                                                ue ,“Th ec erti
                                                                                              ficatei sva l
                                                                                                          idrigh tnow”
or“ Th ece rti
             fi
              c ateisn otv al
                            idr ig htnow”(  alon gwi threas onsf orwhyi  t
                                                                         ’sn otvalid,therema  ybeo   t
                                                                                                     h er,morec  omple x
additional requirements that are covered elsewhere [48]). Unfortunately, OCSP is incapable of doing this.
In an attempt to break free of this restriction, proposed protocols such as the Simple Certificate Validation Protocol
(SCVP) [49] have appeared that make use of a server that either acts as a dumb repository or as a full certificate chain
validation system in which the relying party submits a collection of certificates and optional ancillary information such
as policy information, and the server indicates whether the chain can be verified up to a trusted root. This service
see mst  obea  i
               me  dmos tl
                         ya tt hinc  l
                                     ien tswh  oc an’tperforma nypa  thv alidationthems elves ,althought he r
                                                                                                            ei ssome
debate among proponents as to its merits relative to approaches like OCSP. A more stealthy approach is taken in the
Data Validation and Certification Server Protocols (DVCS) [50], which provide as part of the protocol a facility more
or less identical to SCVP but that has escaped controversy by presenting itself as a third-party data validation
mechanism rather than a certificate status protocol.
Alongside the warring OCSP and SCVP camps and DVCS stealth approach, a number of other certificate status
protocols have appeared and disappeared over time, including the Integrated CA Services Protocol (ICAP) [51], the
Real-Time Certificate Status Protocol (RCSP) [52], the Web-based Certificate Access Protocol (WebCAP) [53]       ,Pe  t
                                                                                                                      er’
                                                                                                                        s
Active Revocation Protocol (PARP) [54], the Open CRL Distribution Process (OpenCDP) [55], the Directory
Supported Certificate Status Options (DCS) [56], and many, many others (the protocol debate has been likened to
religious sects arguing over differences in dogma [57]). Since the author believes in freedom of religion, this paper
doe sn’tc ontaina nyc omme  ntsonpa  rticularp r
                                               otocols,exceptt onote that there are enough to choose from to suit
an yon e’
        st astes.




                                                             9
```

## Page 10

```text
4. Certificate Chains
Once we go beyond single certificates, things become even trickier than what was presented above. The initial problem
we encounter with multiple certificates is that of constructing a path from a leaf certificate to a trusted top-level CA
and validation of certificate chains once the path has been built. This can become almost intractable in the presence of
cross-certification in which CAs in disjoint hierarchies cross-certify each other, since there can be multiple certificate
paths leading from a given leaf certificate, all with different semantics. Certificate paths can now contain loops, and in
extreme cases the semantics of a certificate can change across different iterations of the loop [58] (whether certificate
paths are Turing-complete is an open problem). Cross-certification turns the hierarchy of trust into the spaghetti of
doubt, with multiple certificate paths possible from leaf to roots, as shown in Figure 4. Unfortunately the use of cross-
certificates is currently being advocated as a means of tying together disparate PKI projects. An alternative, bridge
CAs (also known as overseer CAs when they were initially developed for the Automotive Network Exchange (ANX)
program), avoids this problem to some degree by adding a single super-root that bridges two or more root CAs.
In addition to this explicit cross-certification, most current PKI software employs a form of implicit cross-certification
in which all root CAs are equally trusted, which is equivalent to unbounded cross-certification among all CAs. This
me a nst hat,fore  xampl e,a nyc erti
                                    fic atec anbet  r
                                                    iv i
                                                       all
                                                         yr ep l
                                                               acedbyama     squerade r’sc ertificatefroma  n ot
                                                                                                               h erCA,s   ince
both CAs are equally trusted [59]. Correcting this problem is extremely difficult: Netscape 6 contains just under a
hundred built-in root CAs requiring around 600 mouse clicks to disable, and MSIE 6 contains over a hundred built-in
certificates that require around 700 mouse clicks to disable. Many of these CAs are completely unknown, follow
dubious practices such as using 512-bit root keys or keys with 40-year lifetimes, appear moribund, or have had their
CA keys on-sold to various third parties when the original owners went out of business [60]. With the implicit
universal cross-certification that exists in this environment, the security of any certificate is reduced to that of the least
trustworthy CA, who can issue a bogus certificate to usurp the legitimate one, at the same level of trust.




                         Figure 4: Certificate hierarchy (left) with cross-certification (right)
Going beyond the basic issue of path construction, the revocation checking problem also experiences a huge increase in
complexity, jumping from a single lookup and check to being proportional to the square of the depth of the issuance
hierarchy [61]. This is illustrated in Figure 5, which depicts a hierarchy of depth 3. In order to verify a certificate, the
relying party needs to fetch the certificate for its issuing CA and its CRL. In order to verify the CRL it needs the
certificate of the revocation authority (RA), which in turn has its own certificates and CRLs. Checking a simple
certificate via the mechanisms envisaged in X.509 thus results in an exponential growth in complexity, with many
ce r
   tificate/CRLf   etchesa nds i
                               g naturec h eck sbe  i
                                                    n gn ecessar
                                                               yt ov e ri
                                                                        fyasin gl
                                                                                ec e rt
                                                                                      ifi
                                                                                        c at
                                                                                           e( inp racti
                                                                                                      c eth eg rowt hi sn ’t
fully exponential, since the number of authorities drops as we get closer to the root). In the original X.509 design with
as ing leh i
           e rarchya nde v er
                            y thingt i
                                     e dtoadi   r
                                                e cto ryth i
                                                           swa sn’tap  robl
                                                                          em,b utwi  t
                                                                                     hc u r
                                                                                          ren ta pproachesi tre qu ir
                                                                                                                    e s
alternative solutions such as revocation and validation authorities of the kind discussed further on.

                               CRL             RA Cert               CRL             CA Cert

                                        CRL                                 CA Cert


                                                           Cert
                          Figure 5: CRL-based revocation checking for a chain of length 3



                                                             10
```

## Page 11

```text
The solution to this problem, again provided by OCSP, is to use an access concentrator or gateway that takes an entire
chain and farms the revocation checking out to one or more OCSP responders and/or CRL-based implementations. The
relying party communicates with a single gateway that does all the work of revocation checking, as shown in Figure 6.
This is the approach used by Identrus, who use gateways called transaction coordinators (TCs) to provide real-time
certificate status information (along with many other things) to its members. Although the diagram depicts an OCSP
gateway talking to a number of OCSP responders, the actual implementation could take any of a number of forms, for
example in the Identrus case the TC could in turn talk to further TCs that front for responders. Since the relying party
seeson  lyt heOCSPg     at
                         e wa y,th ey ’
                                      ren otc once r
                                                   neda b outhowt  hea  ct
                                                                         u alc heckingi sd one.An  othera dv antag
                                                                                                                 eoft   he
gateway approach, at least in the Identrus case, is that it makes billing easier. Since Identrus charge for each
transaction, which comes with certain guarantees that are absent with general commercial CAs, users want to submit an
entire collection of certificates at once, and be charged once, rather than being charged individually for each certificate.




                                                                 OCSP

                                    Fetch

                                                              OCSP
                            Cert chain                                                OCSP
                                                             Gateway
                                              Validate
                                    Check

                                                                 OCSP
                            Signature

                                Figure 6: Offloading the revocation checking process
Wo  rkingwi thc ertificatec ha i
                               n salsol eadstoa ne x t
                                                     remec  aseoft  h
                                                                    e“  Wh ichdi r ect
                                                                                     or y”p ro bl
                                                                                                em,i nwh   i
                                                                                                           c hit’sn o tjus
                                                                                                                         t
necessary to locate a single directory but requires locating multiple directories (and locations in directories) for the
different CA/RA certificates and CRLs. Some attempts have been made to work around this by encoding location
URLs in certificates, but this information is usually not present and when it is present is frequently wrong [62]. The
problem is made even worse in the presence of cross-c    ert
                                                           ifi
                                                             c ates,sincei t
                                                                           ’sn own   e
                                                                                     c essaryt oloc atea llcertificateson
allp ossiblepa t
               hs.Th   isp rob l
                               e mi s,ing eneral,intractablesinc eit’
                                                                    sn o tpo ssibletode  t
                                                                                         e rmi newhether further paths
exist based on certificates in as-yet undiscovered repositories.
A proposed solution to this problem has been the use of path construction servers (PCS), a type of smart repository that
offloads the chain building process from the end user [63][64]. While effective in theory, it simply offloads all of the
problems to the PCS server, while adding the problem of communicating certificate selection criteria (acceptable
                                                                       n
policies, CAs, certificate types, path lengths, and so on) from the cliettot hese r
                                                                                  v e
                                                                                    r.Th iss ituat
                                                                                                 iondoe  sn’toc c urwh  en
the chain building is performed at the client, and requires a means of specifying complex constraints for use when
building the chain (this is currently an unsolved problem). The main benefit of a PCS server is fast response time,
since it can function like a web crawler and cache as much information as possible for use with future queries.
Extending this even further is the concept of a path validation server (PVS), which offloads the validation process as
well as the path construction process [63]. This extends the problems of PCS a step further, since even more constraint
information must be communicated to the server. Both of these approaches, which effectively implement PKI-crawler
analogues to standard web-c  rawl ers,als
                                        os uf ferfromt h eu sual“ Wh ic hdi
                                                                          rec t
                                                                              o ry ”p
                                                                                    robl em.Fi  nally,ev enmor  esot h a
                                                                                                                       n
OCSP, the charges incurred by this type of operation are likely to be substantial.

5. Closing the Circle
Gordon Bell once obser   ve dt
                             h atthemo  s
                                        tr el
                                            iablec ompon entso fas yst
                                                                     e ma  ret h oset hatare
                                                                                           n ’tthere.Ba  s
                                                                                                         edont  h i
                                                                                                                  s
principle, if we could remove the need to perform revocation checking (at least in the X.509 sense), we could solve a
significant portion of the PKI problem.




                                                            11
```

## Page 12

```text
One way to address this is through the use of a PKI community (also known as a community of interest or COI), a
restrictedg r oupofp arti
                        cipa nt
                              stha tagreest opl aybyc  er
                                                        tainr u l
                                                                es.I  nth i
                                                                          swa  yi t
                                                                                  ’spos s i
                                                                                          blet oqu  anti
                                                                                                       fyr i
                                                                                                           skr  eliably
enough to make meaningful warranties to relying parties, either by requiring that all participants follow certain rules or
by executive fiat/government decree. In contrast in an open environment in which a certificate represents general-
purpose ID, the issuing CA is exposed to virtually unlimited liability unless they specifically disavow liability for their
certificates, as many public CAs indeed do. Disavowing responsibility for identity in identity certificates seems
somewhat ironic.
Since whoever accepts the risk can dictate the technology which is used, the PKI models used in these closed
communities can differ radically from the traditional X.509 design. Communities are likely to be small (relative to the
size of the entire Internet) and tied together by a common interest or policy requirements. The automated clearing
house (ACH) network is an example of such a community which is tied together by both a very stringent set of
operating requirements and the operating rules of the ACH system. Other communities are systems such as Swift and
Bolero, in which the members sign up to the rules of the community and are then obliged contractually to stand behind
signatures made with their private keys. Further communities are built implicitly when a group of users work towards a
common goal, for example the European 3-Domain SET initiative came about when several European banks and credit
card vendors realised that the complexity and high cost of a distributed PKI was best addressed by creating a centrally-
controlled and administered system [65]. Various other COI mechanisms are also being studied [66]. These
communities manage risk by only admitting members who can afford to carry it, and by extension who have the means
to manage it.
One final (unwritten) benefit of operating within a closed community is that, by signing up to a fixed, hardcoded set of
rulesthate veryon ea greestopl  ayby ,it’spos si
                                               blet oa voidt h
                                                             eon  g oingfe a
                                                                           tu rec r
                                                                                  eepi nheren tinPKIt   echnologyi n
which an endless flow of standards drafts and proposals results in a constant scramble by implementers and users to
catch up. At some point the feature set can be frozen, everyone agrees to work within the given framework, and the
PKI can be realised.

5.1 Bypassing Revocation Checking
Within a community, the problem of revocation can be addressed by collapsing the certificate-fetch-and-validation
p roc esse venf urthe rth anp  r
                               ov idedf orthr
                                            ou ghOCSP.Ob     serveth a
                                                                     twh  atwe  ’red  oingwithbo  t
                                                                                                  hCRLsa    ndOCSPi    s
first fetching a certificate, and then immediately fetching revocation (or validity) information for the same certificate.
Instead of first performing a query for a certificate and then immediately performing a second query to determine
whether the certificate we just fetched was any good or not, we can combine the two into a single fetch of a known-
good certificate from a server (or servers) known by the community. This process is shown in Figure 7. Although this
now requires a trusted server, this is no different to OCSP, which also requires a trusted server to eventually perform
the same function, but in a more roundabout manner. Note that this differs from the PCS concept in that it relies on a
se rve rope rat
              in gwi th inth er ul
                                 e sofac  ommu n i
                                                 tyt op rov i
                                                            de“ good”c  er
                                                                         tificatest or elyi
                                                                                          ngp arties,while a PCS server
attempts to construct a known-good path through an arbitrarily-complex PKI-crawling process.


                                                    Cert Server

                                                             Fetch

                                                         Cert

                                                             Check


                                                      Signature

                                        Figure 7: Avoiding revocation checking




                                                            12
```

## Page 13

```text
This goes back to the original 1970s concept of public-key distribution in which keys were to be held in public
directories or key distribution centres (KDCs) that handed out only known-good keys in response to queries [67]. A
similar concept has been hypothesised for use in a general-purpose (rather than closed-community) PKI in the form of a
trusted X.500 directory that stores known-good certificates for reference by relying parties (assuming they can figure
o utwh e thert hey’res u pposedt obel ook ingf orac e r
                                                      tific
                                                          ateoru serCe rti
                                                                         fic at
                                                                              eorc  ACe  rt
                                                                                          ifica teor crossCertificatePair or
whatever other tag the directory might store certificates under). This approach, which relies on the existence of a
reliable, scalable distributed X.500-style directory system appears to exist only in theory (at least one attempt at
creating this type of trusted directory has been made in Germany, but the result is reportedly neither scalable nor
reliable).
The process of turning two queries into one can be optimised even further. If bandwidth is a concern then instead of
always f etchin gac  e
                     rti
                       ficatewec   ans  ubmi tah asho  fthece rt
                                                               ificate.Ifi t
                                                                           ’sstillva lidthes erverretu rnsas  i
                                                                                                              mpl e
acknowledgement, if not it returns the replacement certificate or an indication that nothing is available. This concept is
similar to that of undeniable attestations [68], with the main difference being that the undeniable attestation scheme
uses cryptographic mechanisms such as authenticated search trees whereas the approach given here relies on the use of
established mechanisms such as security policies and auditing agreed upon by the members of the community and/or
that have been determined sufficient to carry evidentiary weight in court. For example the US has a rule of evidence
calledt heBu  sine ssReco r
                          dse  xc eptiont hatallowsr  eco r
                                                          ds“ keptin the course of a regularly conducted business
activity”t obet  reate
                     da se vide ncer a t
                                       he rthanme  reh  ear
                                                          sayl ikeot herc omp uter-generated data [69],that comes with a
largea mou  nto fl egalprecede nta ttache dtoi t
                                               .I t’spr obablypr e f
                                                                   e r
                                                                     ablet orelyo nt  hi
                                                                                       stype of mechanism than to
become the test case for PKI.

5.2 Bypassing Certificates
Inp rac ticewec   ang  oe venfurt
                                h erth ans  i
                                            mp  lyc ol
                                                     laps ingt woq uer
                                                                     iesintoon  e.Si ncea llwe  ’rereal
                                                                                                      lyi nteres t
                                                                                                                 edi ni s
the public key, we can request only a copy of the appropriate key needed to perform an operation such as verifying a
signature. This returns us to the original Public File approach of Diffie and Hellman. In fact this exact technique is
already in use today by almost all certificate-using applications, which submit a request for a public key to some form
of certificate store (for example a disk file, database, or the Windows registry) and obtain in response a key that, as far
as the system knows (or cares) is associated with the given entity. Making the key lookup a remote (rather than local)
query simply removes the administrative burden to a centralised location, allowing key management to be performed
from a central location rather than being done in an ad hoc manner (or not at all) by end users. However, the
advantages of centralised control and administration need to be balanced against drawbacks such as the fact that the
authority that manages the operation can build fairly complete profiles of user activities based on certificate verification
operations. Privacy issues, which are occasionally a concern but never appear to be a consideration in PKI design
except for token measures by a few European CAs that allow the use of registered pseudonyms, are covered elsewhere
[70].
There is one final step that can be taken which collapses the query-then-va lidat
                                                                                epr   ocessintoas ingles tep .Ifwe ’r e
going to trust a server to provide us with a known-good key, we may as well ask it to perform the validation for us as
well, as shown in Figure 8. In this case we submit a signature to the server, and it indicates whether the signature is
valid or not. This is analogous to the online credit-card-processi
                                                                 n gmode  lme  ntion e dp r
                                                                                          ev i
                                                                                             ou s
                                                                                                ly,wh  erei fit
                                                                                                              ’sn ece ssa
                                                                                                                        ry
to perform an online revocation/validity check anyway then the relying party may as well perform the entire transaction
online.

                                                     Validation
                                                      Server

                                                             Check


                                                      Signature

                                       Figure 8: Avoiding certificates altogether




                                                            13
```

## Page 14

```text
This is similar to another very early certificate model proposed by Davies and Price in the late 1970s in which a CA (or
more specifically its predecessors at the time, arbitrators and key registries) provided a dispute resolution mechanism to
relying parties by issuing an interactive certificate attesting to the validity of a key in the context of a particular
transaction [71] .SPKI  ’son e-time revalidations are another example of this idea. There are already trends back
towards this type of model for use with banking and similar settlement-oriented transactions, and the people who
created the OASIS (Organisation for the Advancement of Structured Information Standards) digital signature standard,
wh oh  adh adpl  entyofe x periencewi  thth ema  nifoldh  ea dach esofPKI   ,u sede x a
                                                                                      ctlyt hisa pproac hi nde sign i
                                                                                                                    n gOASIS’
           a
digital sign tures ervices:Au  serc on tactsas  erver,wh  ichr espon dswi  tha n“  OK”o   r“ notOK”f  ort h ed oc ume n ti
                                                                                                                         n
question [72].
A related concept is embodied in the Security Assertion Markup Language (SAML), which provides an XML-based
mechanism for describing authorisation mechanisms and authentication events [73][74]      ,o rInt
                                                                                                e rn
                                                                                                   et2’sSh ibbo leth
[75][76], however these still rely on an (unspecified) external PKI in order to function (although Shibboleth also
provides for the use of Kerberos and similar mechanisms). SPKI finally completes the circle by combining the
authorisation specification system with a built-in, special-purpose PKI which is designed to both avoid the problems of
the traditional X.509 PKI and provide a direct authorisation management system rather than stopping short at
identification and leaving the mapping from identity to authorisation as an exercise for the user.
Another approach to bypass certificates makes the observation that in many cases key management is one-to-one rather
than the one-to-many envisaged by public-key technology. For example users logging on to password-protected web
sites,wirelessde  vicesu si
                          ngWEPo      rWPA,a   n dma  nys imi l
                                                              arapplicati
                                                                        on s, al
                                                                               lu seshare dsymme trick eysa nddon  ’t
need public-key technology at all. To handle these situations, an updated form of the venerable Needham-Schroeder
protocol [77] is used, providing all the features of a PKI without any of the overhead or complexity, and without the
reliance on a trusted authentication server that the original Needham-Schroeder protocol had. This provides an
extremely efficient and capable key management system for cases where only symmetric key management is needed
[78].
Research into authenticated dictionaries, a data structure arising from research into distributed hash tables [79] and
capable of answering the question “   Is element e in set S?”, has lead to a logical extension in the form of the persistent
authenticated dictionary, a data structure capable of satisfying the extended query “   Was element e in set S at time t?”
[80]. This is the ideal data structure for resolving the sorts of queries that usually require a complex infrastructure of
certificates, CRLs, and timestamps, and a corresponding heavy load on both servers and clients as all of the above are
fetched, parsed, processed, and checked.

6. PKI Design Recommendations
The various PKI issues covered in the preceding sections can now be condensed into a set of recommendations for
working with certificates.

6.1 Identity
Choose a combination of locally meaningful (within a particular domain) and globally unique identity information such
as a user name, email address, account or employee number, or similar value and a value derived from the public key
(section 2.3). Attempts to do anything meaningf  u lwi thDNsa   r emor  eo rle
                                                                             ssdoomedtof a
                                                                                         ilure.“ Loc allyme anin gf
                                                                                                                  u l
                                                                                                                    ”
doe sn’tn ecessar
                ilyme  anme  anin g
                                  fu ltoh uma n s,fore xa mp leify  ouh a v
                                                                          ea nauth
                                                                                 ori
                                                                                   sat
                                                                                     ionme  chan ismk ey edoffa n
                                                                          r
account number then this is the logical choice for use as a local identifie .Ontheot
                                                                                   herha ndi fyou ’r
                                                                                                   ea b l
                                                                                                        et owor k
wi t
   hob  jectsthata r
                   epu ret i
                           ck ets,there’sn on eedt obo  t
                                                        h erwi thi den tit
                                                                         ya tal
                                                                              l.

6.2 Revocation
If at all possible, design your PKI so that certificate revocation is never directly required. Revocation is an extremely
difficult problem, and avoiding the issue entirely is the easiest way to handle it. SET, AADS, ssh, and SSL are
examples of this approach (section 3.2).
Ifiti sn’tpo  ss
               ibletoa voidr evoc ati
                                    one ntirelybyde  signinga  round it, consider the use of a PKI mechanism that allows
certificate freshness guarantees, avoiding the need for explicit certificate revocation. A repository that returns only
known-good certificates is an example of this approach (section 5.1).




                                                             14
```

## Page 15

```text
Ifitisn ’tpo ssibl
                 et oavo i
                         de  xplicitr evoc ation, usea  non lines t
                                                                  a t
                                                                    u squ  eryme  ch an i
                                                                                        sm.Th   eb estf ormofme    chanismi sa
direct indication of whether a certificate is valid or not (section 3.4), a slightly less useful one is one that provides a
CRL-style response. OCSP is an example of this approach (section 3.3).
For cases where revocation information is of little or no value, use CRLs. Revocation of code-signing and low-
assurance email certificates are examples of this approach (section 3.3).

6.3 Application-Specific PKIs
Certificates and PKI types that have been specifically designed to address a particular problem are much easier to work
with than a one-size-(mis)fits-all PKI design. For example SPKI certificates bind a public key to an authorisation to
perform a particular action (as opposed to X.509, which binds a key to an often meaningless identity that must then be
mapped, via some unspecified means, to an authorisation). SPKI is therefore ideal for situations where the goal is to
authorise or give permission for a particular action, or grant a capability. X.509 has an equivalent in the form of
attribute certificates, but deployment of these is essentially nonexistent and there is no real-world experience in using
them, although an earlier attempt at something similar using modified X.509 certificates indicates that they will be
extremely problematic [81]. SET is another example of an authorisat     ionc er t
                                                                                ificate,a l
                                                                                          th oughit’sdi s
                                                                                                        gu isedasa nX.  509
identity certificate.
Similarly, PGP has been designed to handle the problem of secure email communication, and employs a laissez-faire
key management model that imposes few restrictions on users. PGP h       a si
                                                                            tsownPKI ,thewe boft r
                                                                                                 us t
                                                                                                    ,a ltho ughi t’
                                                                                                                  s
uncertain how effective this is in the real world [82]. The main PKI-related problem solved by PGP is that of key
distribution, for which PGP employs a collection of cooperating, web-based key servers (although other interfaces are
available), and direct distribution of keys via email or personal contact.
In many situations no PKI of any kind is necessary, PKI vendor claims to the contrary. This is particularly true when
two (or more) parties have some form of established relationship. For example a simple technique for authenticating
public keys used for voice encryption is to have one side read out a hash of the public key to the other side over the
en cryptedl i
            n k( withop tionale mb  elli
                                       shme  ntssuc ha s“Re adi tback wa r
                                                                         dsi naJ oh nCl e eseacc ent”)[ 83]. A MITM
attack on this technique would require breaking into the call in real-time and imitating the voice of the caller.
Similarly, ssh generally avoids any dependence on a PKI by having the user manually copy the required public key(s)
towh  ereth ey’ reneede d,ana pp ro achwh  ichi sfea si
                                                      b l
                                                        efors s h’
                                                                 sa ppl i
                                                                        cati
                                                                           ond  oma in.AADSt    ak esa dv antag eof
existing business relationships to tie public keys to accounts.
In some cases even PKI-less public-key encryption may not be necessary. Section 5.2 mentions bypassing certificates
tope  rformadi   r ec ton l
                          in esig n aturec heck ,h owe veri fit’sn otfasterore  asiertoa skCi tiba nktoc on f
                                                                                                            irmt  hatapa rti
                                                                                                                           cu l
                                                                                                                              ar
certificate is still valid than it is to ask Citibank to directly authorize a transaction, then it makes sense to perform the
transaction directly. This has the added benefit that it can be processed using existing transaction-handling
mechanisms, a model that has shown itself to be fairly successful to date.
Fin al
     ly ,ify ou ’
                rer equi
                       re dtou seX.  5
                                     09be  causeofe x t
                                                      ern alc onstrai
                                                                    nts, re
                                                                          me mbe rtha tthere’
                                                                                            sn ot
                                                                                                h ingtha tre qu
                                                                                                              iresyou
to use it as anything more than a (somewhat complex) bit-bagging scheme. If you have a means of distributing and
ma na gin gc erti
                ficatest
                       h atisn’tcov eredi naf ormalsta nda r
                                                           dbu  tthatfulfil
                                                                          sitsi nt
                                                                                 end edf unct
                                                                                            ion,goa he ada  nduseit
(and publish a paper telling everyone else how you did it, we need more successful PKI implementation experience
reports). This gives you the benefits of broad X.509 toolkit and crypto token support from vendors while allowing you
to choose a PKI model that works.

7. References

[1]   “Advan cesandRe   ma i
                           n ingCh all
                                     e ngestoAdo pt i
                                                    onofPu bl icKe yInfrast
                                                                          ructureTe ch n
                                                                                       ology ”,United States
      General Accounting Office report GAO-01-277, February 2001.
[2]   “Solut
           io nandPr  oblems :(Wh  y)It
                                      ’sal ongWa  ytoI nt
                                                        erope rabil
                                                                  it
                                                                   y”,J ürgenSc h wemme r,Datenschutz und
      Datensicherheit, No.9, 2001 (September 2001).
[3]   “Pri
         me -TimePl  a ye
                        r?”,Le oPl uswich and Darren Hartman, Information Security Magazine, March 2001.
[4]   “PKI:AnI  nsi
                  d erVi ew”  ,BenRot h k
                                        e,Information Security Magazine, October 2001.




                                                             15
```

## Page 16

```text
[5]  “St rongv s.We  akApp   roac he stoSy  ste msDe  ve lopme  n t
                                                                  ”,I r
                                                                      isVe  sseya n dRob  ertGla ss
                                                                                                  , Communications of the
     ACM, Vol.41, No.4 (April 1998), p.99
[6] “ Co  gnit
             iveFi t:AnEmpi    rica lStudyofI    nforma tio nAc  quisiti
                                                                       on ”, I
                                                                             risVe  sseya ndDe  nnisGa   l
                                                                                                         lett
                                                                                                            a,Information
     Systems Research, Vol.2, No.1 (March 1991), p.63.
[7] “ Co  gnit
             iveFi t:AnEmpi    rica lStudyofRe     c
                                                   u rsi
                                                       ona   ndI teration”,At ishSi n haa ndI r
                                                                                              isVe  s
                                                                                                    s ey ,IEEE Transactions
     on Software Engineering, Vol.18, No.5 (May 1992), p.368.
[8] “ Ne  wDi rection si nCr yptog ra phy” ,Wh   i
                                                 tfi
                                                   e l
                                                     dDi   ff
                                                            i ea ndMa  rti
                                                                         nHe   ll
                                                                                ma n ,IEEE Transactions on Information
     Theory, Vol.22, No.6 (November 1976), p.644.
[9] “ Towa   r
             dsaPr  act icalPu bli
                                 c -ke yCr y pto system”  ,Lor  e
                                                                nKo   hnfelder,MI  TBa  ch e
                                                                                           lor’sthesis ,Ma  y197 8,av ail
                                                                                                                        a bl
                                                                                                                           e
     from http://theses.mit.edu/Dienst/UI/2.0/Composite/0018.mit.theses/1978-29/1.
[10] “Re  :Privatek eyv  a l
                           idit
                              ype r iod”,De  n isPinkas, posting to the osidirectory@az05.bull.com mailing list, message-
     ID 9610160824.AA24707@emsc.frcl.bull.fr, 16 October 1996.
[11] “Ca  pabil
              it
               ie san dSe   c
                            u r
                              ity”, Rog erNe   edh a
                                                   m,Proceedings of the International Workshop on Computer
     Architectures to Support Security and Persistence of Information, Springer-Verlag, May 1990, p.3.
[12] “In forma t
               ionTe  c h nology― Ope    nSy  s t
                                                emsI  nte rcon ne c
                                                                  tion― Th    eDi rectory:Au  t
                                                                                              he nt
                                                                                                  ica tionFr ame wor k”,
     ISO/IEC 9594-8, 1993 (also ITU-T Recommendation X.509, version 2).
[13] “An  onymou  sAu  th enti
                             ca t
                                ion(  Trans criptofDi  s cu ssion)”, BruceCh   ri
                                                                                stians s
                                                                                       on ,Proce edi
                                                                                                   ngs of the 12th
     Inte rnat
             iona lWor   kshoponSe   c ur
                                        ityPr  o t
                                                 o c
                                                   o ls( Prot oco l
                                                                  s’0 4)
                                                                       , Sp ri
                                                                             n ger-Verlag Lecture Notes in Computer
     Science No.3957, April 2004, p.306.
[14] “Bi n der
             ,aLo  gic -Ba  s
                            edSe c urityLa  ng uag e”,Joh  nDe  Tre vil
                                                                      le,Proceedings of the 2002 IEEE Symposium on
     Security and Privacy, May 2002, p.105.
[15] “Re  ducingth eDe   penden ceofSPKI    /SDSIonPKI      ”, Ha oWa  ng ,Some  shJ h a,Th oma sRe ps ,St efa
                                                                                                             nSc  hwoon  ,and
     Stuart Stubblebine, Proceedings of the 11th European Symposium on Research in Computer Security
     (ESORI  CS ’06), Springer-Verlag Lecture Notes in Computer Science No.4189, September 2006, p.156.
[16] “In forma t
               ionTe  c h nology― Ope    nSy  s t
                                                emsI  nte rcon ne c
                                                                  tion― Th    eDi rectory:Mod  els”,ISO/  IEC9 59 4-2, 1993
     (also ITU-T Recommendation X.501).
[17] “SDSI— A Simple Distribut       edSe c urityI nfrastru ctu r
                                                                e”,Ro  nRi v estan dBu  t
                                                                                        lerLa mps on ,1 7Se ptemb  e
                                                                                                                   r19  96,
     http://theory.lcs.mit.edu/~rivest/sdsi10.html.
[18] “SPKIRe   qu ireme  nts”,RFC2   692 ,Ca  rlEl l
                                                   ison ,Se  ptemb e r199 9 .
[19] “SPKICe   rtifi
                   ca t
                      eTh   eory”,RFC2    6 93 ,Ca rlEll ison ,Bi l
                                                                  lFr antz, Butler Lampson, Ron Rivest, Brian Thomas, and
     Tatu Ylönen, September 1999.
[20] “Ce  rti
            fi
             cateRe  voc  ati
                            on:Wh   yYouSh    ou ldDoI   ta ndWh   yYouDon     ’t
                                                                                ”, Pa coHo  pe,;login, Vol.26, No.8
     (December 2001), p.36.
[21] “Re  :Light-we igh tc ert
                             ific
                                a t
                                  er  evoc ationl is
                                                   ts? ”, Carl Ellison, posting to the spki@c2.net mailing list, message-ID
     3.0.1.32.19970402003040.00c756e8@cybercash.com, 2 April 1997.
[22] “Ce  rti
            fi
             cateMa  n a geme nta sTr  ansac ti
                                              onPr  oce ss i
                                                           n g” ,PeterGu  tma nn,t oa ppea r
                                                                                           .
[23] “Ca  nWeEl   imina teCe  r
                              tifi
                                 ca teRe v oc a t
                                                ionLi st s”,Ron  aldRi v est,Proceedings of the 2nd International Conference
     onFi  nancialCr  y ptograp hy( FC’ 98) , Springer-Verlag Lecture Notes in Computer Science No.1465, February
     1998, p.178.
[24] “UNCI   TRALMo     de lLa wonEl   ectr oni cSig natu res” ,Un itedNa  tio
                                                                             n sCommission on International Trade Law,
     March 2001.
[25] “PKI  :FirstCo n t
                      a c t[EarlyPKIEx    pe riencesa tBoe   ing]”, SteveWh   itl
                                                                                oc k, The Open Group: Trust and Confidence
     in the Global Infrastructure, 25 October 1999.
[26] “PKIEx   perienc esa  tJPMo  rg an”,Ch  a rlesBl auner, The Open Group: Trust and Confidence in the Global
     Infrastructure, 25 October 1999.
[27] “Ma  k i
            ngNe  tscapeCompa    tiblewi thFo   rt
                                                 e z
                                                   z a— Le    ssonsLe  arne d”,Ge org eRy  an,Proceedings of the 22nd
     National Information Systems Security Conference (formerly the National Computer Security Conference),
     October 1999, CDROM distribution.




                                                            16
```

## Page 17

```text
[28] “Ont  heCompl   exi
                       tyo  fPu bli
                                  c-Ke yCe rti
                                             fic at
                                                  eVa  l
                                                       ida ti
                                                            on ”,DianaBe  rbecaru ,An t
                                                                                      on  i
                                                                                          oLi oy ,andMa  ri
                                                                                                          u sMa  r
                                                                                                                 ian,
     Proceedings of the 4th International Conference on Information Security(  I
                                                                               SC’  01), Springer-Verlag Lecture Notes
     in Computer Science No.2200, October 2001, p.183.
[29] “De  ployi
              n ga ndUs in gPu blicKe yTe  chnol ogy:Le sson sLe arne
                                                                    di nRe  alLif e”,Ri chardGu  ida
                                                                                                   ,Robe  rtStahl,
     Thomas Bunt, Gary Secrest, and Joseph Moorcones, IEEE Security and Privacy, Vol.2, No.4 (July/August 2004),
     p.67.
[30] Anders Rundgren, private communications.
[31] “Pu blicKe  yIn f
                     rastructureStu dy:Fi nalRe port”,Sh  i
                                                          ms honBe  r
                                                                    kov it
                                                                         s, Santos hCh  okha ni,Judi
                                                                                                   thFu  r
                                                                                                         long ,Jis
                                                                                                                 o o
     Geiter, and Jonathan Guild, Produced by the MITRE Corporation for NIST, April 1994.
[32] “QPKI   :AQoS-Based Architecture for Public-Ke    yI nfr
                                                            a st
                                                               ructur
                                                                    e( PKI )”,Proceedings of the 3rd International
     Con  ferenceo nCr ypt ologyinI ndia( In
                                           do Cr ypt’02), Springer-Verlag Lecture Notes in Computer Science
     No.2551, December 2002, p.108.
[33] “AMod    elofCe  r
                      tif
                        ic ateRe voc at
                                      ion”,Da v idCoo pe r,Proceedings of the 15th Annual Computer Security
     App  li
           cationsCon  f
                       er ence( COMPSAC’    99), December 1999, p.256.
[34] “ACl  os erLo oka tRe  vocati
                                 ona  ndKe yCompr   omi s einPu blicKe yI nfrast
                                                                               ru cture
                                                                                      s ”,Da vi dCoo per,Proceedings
     of the 22nd National Information Systems Security Conference (formerly the National Computer Security
     Conference), October 1999, CDROM distribution.
[35] “PKIAc  countAu tho rit
                           yDi  g i
                                  talSign
                                        atur
                                           eI n
                                              fras
                                                 truc
                                                    tur
                                                      e”,AnneWh eel
                                                                  erandLynnWheel
                                                                               er,draft-
     wheeler-ipki-aads-01.txt, 16 November 1998.
[36] “Ac count
             -Ba sedSe c urePa y me ntObjec
                                          ts”
                                            ,ANSIX9  .
                                                     59draf
                                                          t,28Septe
                                                                  mber1999.
[37] “CONSEPP:Con    ven ienta ndSe  cu
                                      reElect
                                            ronicPaymentPr
                                                         oto
                                                           c o
                                                             lBa s
                                                                 edonX9 .
                                                                        59”,Al
                                                                             ber
                                                                               tLev i and Çetin Kaya
     Koç, Proceedings of the 17th AnnualComp ut
                                              erS e
                                                  curi
                                                     tyAppl
                                                          icat
                                                             ionsConf
                                                                    erenc
                                                                        e(ACSAC’01)
                                                                                  , December 2001,
     p.286.
[38] “Th eSSH(  Sec ureSh el
                           l)Re mo teLo  gi
                                          nProto c
                                                 o l
                                                   ”,Ta tuYl  önen ,draft-ylonen-ssh-protocol-00.txt,
     15 November 1995.
[39] “SSH― Se   cu r
                   eLog  inCo nn e
                                 ction sov e
                                           rtheI nt
                                                  ernet ”
                                                        , TatuYl  önen, Proceedings of the 1996 Usenix Security
     Symposium, July 1996, p.37.
[40] “li
       fetimeofc  ert
                    sn owi nc i
                              rc u
                                 lation” ,DanGe er,post i
                                                        ngt ot hec ryptograph y@c2. netma  il
                                                                                            inglis
                                                                                                 t,me  ss
                                                                                                        age -ID
     199901251953.AA09739@world.std.com, 25 January 1999.
[41] “Lesson sLe arnedi nImp le
                              me n ti
                                    n ga ndDeploy i
                                                  ngCr  yptoSof t ware”, PeterGu t
                                                                                 ma n n,Proceedings of the 11th
     Usenix Security Symposium, August 2002, to appear.
[42] “On li
          neCe rtifi
                   c at
                      eSt at
                           u sCh eckingi nFinancialTra nsactions: The Case for Re-Issua nce”,Ba r
                                                                                                baraFo  xa ndBr i a
                                                                                                                  n
     LaMacchia, Pr oc eedi
                         ngsofFi  nanc ialCrypt
                                              o graphy19  99( FC’ 99), Springer-Verlag Lecture Notes in Computer
     Science No.1648, February 1999, p.104.
[43] “Re vocati
              on :Op tionsandCh  allenge s
                                         ”,Micha elMy e r
                                                        s, Pro c
                                                               e edingso fFi nanci
                                                                                 alCr  yptogra phy19 98( FC’ 98),
     Springer-Verlag Lecture Notes in Computer Science No.1465, February 1998, p.165.
[44] “PKIAccou
             ntAut
                 hori
                    tyDi
                       git
                         alSi
                            gn atur
                                  eInfr
                                      ast
                                        ru ct
                                            ure” ,
                                                 Ann
                                                   eWh
                                                     eel
                                                       era
                                                         ndLy
                                                            nnWh
                                                               eel
                                                                 er,draft-
     wheeler-ipki-aads-01.txt, 16 November 1998.
[45] “On li
          n eCe  rt
                  ific
                     a t
                       eSt  at
                             usPr  ot
                                    ocol— OCSP”     ,RFC2  560,Mi chae lMyers,RichAn  kney,Amba   ris
                                                                                                    hMa   lpa
                                                                                                            ni,
     Slava Galperin, and Carlisle Adams, June 1999.
[46] “Ce rt
          ifica teRe voca t
                          iona ndCe  rt
                                      ifi
                                        cateUp  da te”,Mo  n
                                                           iNa orandKo  bbiNissim, Proceedings of the 7th USENIX
     Security Symposium, January 1998.
[47] “FastCh  e ckingofI n div
                             idu alCe rt
                                       ifi
                                         cateRe  v ocationonSma  l
                                                                 lSy stems”,Selwy nRu ssell
                                                                                          , Proceedings of the 15th
     Ann ualCo   mp ut
                     erS  ecuri
                              tyAp  pl
                                     icationsCo  nferenc e(ACSAC’ 99), December 1999, p.249.
[48] “Ev al
          u atin gCe r
                     tificateSta tusMe chanisms ” ,Joh nI l
                                                          iadi
                                                             s,Diomid isSpinel
                                                                             li
                                                                              s,Sok ratisKa  t
                                                                                             si
                                                                                              kas,Di  mi tr
                                                                                                          is
     Gritzalis, and Bart Preneel, Proceedings of the 7th ACM Conference on Computer and Communications Security
     (CCS 2000), November 2000, p.1.




                                                         17
```

## Page 18

```text
[49] “Simpl eCe  r
                 ti
                  ficat
                      eVa  li
                            d at
                               ionPr  otocol(SCVP)  ”,Amba  ri
                                                             shMa  lpan ia ndPa  ulHo ffma n,draft-ietf-pkix-
     scvp-03.txt, 12 June 2000.
[50] “In
       te rne tX.509Pu blicKe yI nfra s
                                      truct
                                          u r
                                            e :Data Validation and Certification Server Protocols”
                                                                                                 ,RFC3  0
                                                                                                        29,
     Carlisle Adams, Peter Sylvester, Michael Zolotarev, Robert Zuccherato, February 2001.
[51] “We b-ba  s
               edIntegratedCAs   ervice sProt
                                            oc ol
                                                ,I CAP”  ,Mi neSa kurai,Hi roa kiKik uchi,Hi r
                                                                                             oy ukiHatt
                                                                                                      ori
                                                                                                        ,Yos
                                                                                                           hik
                                                                                                             i
     Sameshima, and Hitoshi Kumagai, draft-sakurai-pkix-icap-01.txt, 31 January 1999.
[52] “Rea lTi meCe rti
                     ficateSt at
                               usPr  otocol— RCSP”   ,Amba  rishMa  l
                                                                    pan i,Ca  r
                                                                              lisl
                                                                                 eAd  ams ,RichAn  kn
                                                                                                    ey,andSl
                                                                                                           ava
     Galperin, draft-malpani-rcsp-00.txt, March 1998.
[53] “ We  bba s
               edCe  r
                     tif
                       ica
                         teAcces
                               sProtoc
                                     ol— WebCAP/1
                                                .0”,
                                                   Suren
                                                       draReddy,draft-ietf-pkix-webcap-
     00.txt, April 1998.
[54] “ Pe ter
            ’sAc ti
                  v eRevocat
                           ionPr
                               otocol(
                                     PARP)
                                         ”,Pet
                                             erGutmann
                                                     ,post
                                                         ingt
                                                            otheietf -pkix@lists.tandem.com mailing
     list, message-ID 89045037024866@cs26.cs.auckland.ac.nz, 1 April 1998.
[55] “OpenCRLDist
                r i
                  bu t
                     ionPr  oce
                              ss(Ope
                                   nCDP)
                                       ”,Phillip Hallam-Baker and Warwick Ford, draft-ietf-pkix-
     ocdp-00.txt, 21 April 1998.
[56] “DirectorySu  pportedCe r t
                               ifi
                                 cateStatusOp ti
                                               on s”,Al  anLl oyd,draft-ietf-pkix-dir-cert-stat-
     01.txt, 24 August 1998.
[57] “Ro adma pi ssues”,BobJ  uenema n,postingtot hei etf-pkix@imc.org mailing list, message-ID
     s79348e7.059@prv-mail20.provo.novell.com, 19 July 1999.
[58] “Bu il
          dingCe  rti
                    fi
                     c at
                        ionsPa  th
                                 s:Fo rwardv s.Re ver se”,Ya ssi
                                                               rEl le
                                                                    y ,An neAn de rson,St eveHa n na,Sea nMu ll
                                                                                                              a  n
                                                                                                                 ,
     Radia Perlman, and Seth Proctor, Proceedings of the Network and Distributed System Security Symposium
     (NDS S’01), 2001.
[59] “Re st
          rict
             ingAc  ce s
                       swi thCe  r
                                 tif
                                   icateAttri
                                            bu t
                                               e sinMu   lti
                                                           pleRoo tEn  v
                                                                       ironme nts― ARe     c
                                                                                           ipeforCe  r
                                                                                                     tificat
                                                                                                           e
     Ma squeradin g”,Ca pt.
                          Jame  sM. Hay e
                                        s,Proceedings of the 17th Annual Computer Security Applications
     Con fer
           e nce( ACSAC’  01), December 2001, p.386.
[60] “RE:I P:SSLCe   rti
                       ficate" Mo nopo l
                                       y"Be arsFi nan cialFru i
                                                              t”,Lu ckyGr een,pos tingtot  h
                                                                                           e
     cryptography@wasabisystems.com mailing list, message-ID 002901c228b4$14522fb0$-
     6501a8c0@LUCKYVAIO, 11 July 2002.
[61] “Co mp l
            ianc eDe fectsinPu  bli
                                  c-Ke yCryptog raphy ”,Do nDa  vis,Proceedings of the 6th Usenix Security
     Symposium, 1996, p.171.
[62] “Re :Compu  tati
                    onofi ssu erKey HashinOCSP”   ,Pe  t
                                                       erGu  tmann,p osti
                                                                        n gtothei e tf
                                                                                     -pkix@imc.org mailing list,
     message-ID 98445050727773@kahu.cs.auckland.ac.nz, 13 March 2001.
[63] “On lineCe  r
                 tif
                   icat
                      eSt atusPro tocol,versi
                                            o n2” ,draft-ietf-pkix-ocspv2-02.txt, Michael Myers, Rich
     Ankney, Carlisle Adams, Stephen Farrell, and Carlin Covey, March 2001.
[64] “De l
         e gatedPa thVa lidat
                            iona n dDe le
                                        g at
                                           e dPa thDi scovery:ProtocolRe qu i
                                                                            rements”
                                                                                   , DenisPi nkasa ndRus s
     Housley, draft-ietf-pkix-dpv-dpd-req-05.txt, May 2002.
[65] “Zen tralePKI -Lösun genan dde renAn we n dunginTr  ustServices
                                                                   ” ,
                                                                     TiloSc h ü
                                                                              rer,Datenschutz und
     Datensicherheit, No.10, 2000 (October 2000).
[66] “Forma  lTr e
                 a t
                   me nto fCe r
                              tif
                                ica t
                                    eRe voca t
                                             ionUn  derCommu   nalAc cessCo ntr
                                                                              ol”,Xu hi
                                                                                      uAo  ,Na ft
                                                                                                a l
                                                                                                  yMi nsky ,a
                                                                                                            nd
     Victoria Ungureanu, Proceedings of the 2001 IEEE Symposium on Security and Privacy, May 2001, p.116.
[67] “Cry ptog r
               aph y:ANe  wDi  men sioninCo  mp uterDa taSe cu
                                                             rity”,CarlMe y erandStephenMa  tyas,JohnWi l ey&
     Sons, 1982.
[68] “Ac cou ntableCe r
                      tifica
                           teMa  na gementu si
                                             n gUn  deniableAttestat
                                                                   ions”,Ah toBuldas,PeeterLa nd,a n
                                                                                                   dHe lg er
     Lipmaa, Proceedings of the 7th ACM Conference on Computer and Communications Security (CCS 2000),
     November 2000, p.9.
[69] “He arsayEx  cept
                     ion s― Av  ai
                                 la bil
                                      it
                                       yofDe  clarantImma  ter
                                                             ial”,FederalRu leofEvidence8 03(6 )
                                                                                               ,“ Busi
                                                                                                     ness
     Re cords” .
[70] “Re t
         h inkingPu blicKe yI nf
                               ras tr
                                    u c
                                      tur
                                        e san dDi git
                                                    alCe  r
                                                          tif
                                                            icate
                                                                s― Bu  ild
                                                                         in ginPrivacy”,StefanBr ands,MI  T
     Press, August 2000.



                                                       18
```

## Page 19

```text
[71] “ Se curit
              yf orCompu   t
                           e rNe twor ks:AnI   nt
                                                rodu ctiont oDa taSe  curityinTe l
                                                                                 e pr ocessinga  ndEle ctr oni
                                                                                                             cFu  nds
     Tr a nsfer”,Don al
                      dDa  v iesan dW.  Price,JohnWi   l
                                                       eya n dSo ns,1  984 .
[72] “ Oa  s
           isDi gita
                   lSi gnatureSe  rvices:Di gi
                                             talSig ningwi  t
                                                            h outtheHe   adaches”,Ni  ckPo pea n dJ uanCa   rl
                                                                                                             osCr u el
                                                                                                                     las
                                                                                                                       ,
     IEEE Internet Computing, Vol.10, No.6 (September/October 2006), p.81.
[73] “ Se curit
              yAs  ser
                     tionsMa   rkupLa  ngu a
                                           ge :Co reAs se r
                                                          tionAr c hitecture”,draf
                                                                                 t0.  9,Phillip Hallam-Baker, Tim
     Moses, Bob Morgan, Carlisle Adams, Charles Knouse, David Orchard, Eve Maler, Irving Reid, Jeff Hodges,
     Marlena Erdos, Nigel Edwards, and Prateek Mishra, 20 June 2001.
[74] “ Oa  s
           isSe curit
                    ySe rv i
                           ce sUs eCa  sesAn dRe  quireme n t
                                                            s ”,draft1, Da  r
                                                                            renPlat ta ndEv a nPr odromou   ,30Ma  y
     2001.
[75] “ Sh ibbolethWo  rkingGr  oupOv  erv ie
                                           wa  ndRe qu ireme n t
                                                               sDoc  u me nt”,dra
                                                                                ft1  ,Stev enCa  mody ,2 0Fe  bruary
     2001.
[76] “ Sh ibbolethWo  rkingGr  oupSp  ecific
                                           ationDo  cu me nt”,d r
                                                                aft1 ,2 5Ma  y200 1.
[77] “ Us ingEn c ry
                   ptionf orAu  the nt
                                     icationinl argeNe  t
                                                        wor k sofCompu    ters”
                                                                              ,Rog  e rNe edh ama  ndMi  c haelSc hroeder
                                                                                                                        .
     Communications of the ACM, Vol.21, No.12 (December 1978), p.993
[78] “ Sy mme  t
               ricKe yAu  the nti
                                ca ti
                                    onSe  rvi
                                            ce sRe visit
                                                       ed ”,Br unoCr   i
                                                                       spo, BogdanPope   scu ,an dAn dr ewTa   nenba u
                                                                                                                     m,
     Proceedings of the 9th Au stralianCon  ferenceonI  nforma  t
                                                                ionSe  curityandPr  iv a
                                                                                       c y(ACI S P’04), Springer-Verlag
     Lecture Notes in Computer Science No.3108, July 2004, p.248.
[79] “ Chord: A Scalable Peer-to Peer Lookup Protocol for Internet Applications”   , Ion Stoica, Robert Morris, David
     Liben-Nowell, David Karger, M.Frans Kaashoek, Frank Dabek, and Hari Balakrishnan, Proceedings of ACM
     SIGCOMM 2001, August 2001, p.149.
[80] “ Persistent Authenticated Dictionaries and their Applications” , Aris Anagnostopoulos,Michael Goodrich, and
     Roberto Tamassia, Proceedings of the 4th I  nternationalI nformat  i
                                                                        onSe  c
                                                                              urit
                                                                                 yWor    kshop( ISW’ 01 ), Springer-
     Verlag Lecture Notes in Computer Science No.2200, October 2001, p.378.
[81] “ Re :Comme   ntso nd raft
                              -ietf-pkix-ac509prof-0 5.txt”,AlAr  sen ault,posti
                                                                               ngt ot  heietf-pkix@imc.org mailing list,
     message-ID 39EF4022.A1401779@home.com, 19 October 2000.
[82] “ Re flect
              ingonPGP,k    ey servers,a ndtheWe  bo  fTr ust”,Gre gRos  e, post
                                                                               ingt othe cryptography@c2.net mailing
     list, message-ID 4.3.1.0.20000901145546.00c55100@127.0.0.1, 1 September 2000.
[83] “
     Nau
       til
         usSe
            cur
              ePh
                oneHomePa
                        ge”
                          ,http://www.lila.com/nautilus/.




                                                          19
```
