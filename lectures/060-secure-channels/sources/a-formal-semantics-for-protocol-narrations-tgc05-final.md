# A_Formal_Semantics_For_Protocol_Narrations_TGC05-final.pdf

> Raw text extracted from `A_Formal_Semantics_For_Protocol_Narrations_TGC05-final.pdf` (19 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
     A Formal Semantics for Protocol Narrations

                        Sébastien Briais? and Uwe Nestmann

         School of Computer and Communication Sciences, EPFL, Switzerland



        Abstract. Protocol narrations are an informal means to describe, in an
        idealistic manner, the functioning of cryptographic protocols as a sin-
        gle intended sequence of cryptographic message exchanges among the
        protocol’s participants. Protocol narrations have also been informally
        “turned into” a number of formal protocol descriptions, e.g., using the
        spi-calculus. In this paper, we propose a direct formal operational seman-
        tics for protocol narrations that fixes a particular and, as we argue, well-
        motivated interpretation on how the involved protocol participants are
        supposed to execute. Based on this semantics, we explain and formally
        justify a natural and precise translation of narrations into spi-calculus.


0     Introduction

The setting. In the cryptographic protocol literature, protocols are usually ex-
pressed as narrations (see for example [CJ97,MvOV96]). A protocol narration
is a simple sequence of message exchanges between the different participating
principals and can be interpreted as the intended trace of the ideal execution of
the protocol. The protocol in Table 1 is a typical example of this style. The two
                                                        principals A and B are
 A ; S : (A . B)                                        both connected to the
 S ; A : {((B . (kAB . t)) . {(A . (kAB . t))}kBS )}kAS server S who shares se-
 A ; B : {(A . (kAB . t))}kBS                           cret keys kAS and kBS with
                                                        each of them. The protocol
         Table 1. Denning-Sacco protocol                tells the story (narration)
                                                        where A wants to establish
a secret connection (a shared key) with B via the common server S: first, A
should contact S, S generates the fresh key intended for A and B and passes it
on to A; then, A contacts B directly, at the same time delivering the fresh key.
The name t is used as a time-stamp required to prevent from replay attacks;
earlier version of the protocol were flawed in this respect.
    While much of the literature is concerned with stating and proving a security
property of protocols like this one, we are more interested in the bare operational
content of the description technique of narrations.
    Our own motivation for the interest in a formal semantics for narrations is
that we had implemented a “straightforward” translator [Gen03] from protocol
narrations into the spi-calculus, which is a pi-calculus extended with encryption
?
    Supported by the Swiss National Science Foundation, grant No. 21-65180.1
```

## Page 2

```text
primitives [AG99]. Then, we were looking for a way to formally prove our trans-
lator correct and had the problem that there was no formal intended semantics
to compare to. This lacking semantics is what we provide within this paper. In-
deed, it turns out that the attempt to properly formalize narrations brings one
already much closer to spi-like executable descriptions, but there are a number
of insightful observations along the way, on which we report here as well.

The challenge. Despite being rather intuitive, the description technique of proto-
col narrations contains lots of implicit concepts. Looking for a formal semantics,
these need to be rendered explicit. For example, Abadi [Aba00] pointed out that
“informal protocol narrations” need to be complemented with explanations of
some either implicitly assumed facts or additional information to remove ambi-
guities. He raised four tasks that need to be pursued:

1. One should make explicit what is known (public, private) before a protocol
   run, and what is to be generated freshly during a protocol run.
2. One should make explicit which checks the individual principals are expected
   to carry out on the reception of messages.
3. Principals act concurrently, in contrast to the apparently sequential idealized
   execution of a run according to a narration.
4. Concurrency occurs also at the level of different protocol sessions, which may
   happen to be executed simultaneously while sharing principals across.

(Interestingly, Abadi used these requirements to motivate the use of the spi-
calculus as a description technique for “formal protocol narrations”.)
    The first item above should be clear: data is missing otherwise. To this aim,
narrations usually come with a bit of explanation in natural language on the
spirit of the protocol and on the assumptions made. Essentially, these assump-
tions consist of expliciting the pieces of data known in advance by the agents1
and those that are to be freshly generated during the course of a protocol run.
    The second item above results from the too high level of abstraction of mes-
sage exchanges, noted as A;B:M . There are a number of problems connected
to the fact that message M is usually transmitted from A to B by passing
through an asynchronous insecure network where a potential intruder can inter-
fere [DY83]. Thus, once B receives some message, it may be just the expected
one according to the protocol, but it may also be an intended message received
at the wrong moment and, worse, it may even be an unintended message forged
by some malicious attacker. So, B needs to perform some informative checks.
But precisely which ones? For example, when B receives M it must first check
in how far, at this very moment, it “understands” M (with respect to possible
encryptions). Then, if B acquires new knowledge by this analysis, it must ensure
that this new knowledge is consistent with its previously acquired knowledge.
Some careful analysis is due, requiring a suitable representation of knowledge.
    The third item above looks innocent at first, but once the non-atomic passage
of messages through the network is properly taken into account, some surprising
1
    We use the terms principal and agent interchangeably.
```

## Page 3

```text
effects arise due to parts of later message exchanges (referring to the order of
exchanges in a narration) possibly occurring before earlier message exchanges
have completed or even started.
    The fourth item above is again intuitively straightforward, but the description
technique of narrations completely ignores the problem.

Our approach. In this paper, we present solutions to the first three items, leav-
ing the fourth for future work (see Section 5). Concerning the first item, we
simply add a declaration part to narrations (§1). Here, we are no different from
competing approaches (see the paragraph on Related work). On item two, we
propose to compile exchanges of the form A;B:M into three separate syntactic
parts (§2):

  (i) A asynchronously sends M towards B,
 (ii) B receives some message (intended to be M ), and
(iii) finally B checks that the message it just received indeed has the expected
      properties (associated with M , from the point of view of B).

With respect to the required checks, our approach is to automatically generate
the maximum of checks derivable from the static information of protocol nar-
rations. We call the resulting refined notion of narrations executable, because it
will allow us to formalize an operational semantics of narrations, which was not
possible with an atomic, or synchronous, interpretation of message exchanges.
    Concerning the third item, we profit from the above decomposition of mes-
sage transmission and introduce a natural structural equivalence relation on
executable narrations that allows us to bring any of the (con-)currently enabled
actions to top-level. On this basis, we provide a labeled transition semantics (§3).
    Finally, we rewrite executable narrations within the spi-calculus, which is
then only a minor, albeit insightful, remaining step (§4). We then establish a
straightforward formal operational correspondence between the two semantics.

Impact. Our paper targets at two different audiences.
     To the cryptographic protocol audience, we offer a high-level bridge to the
low-level (process calculus motivated) semantics of protocol narrations. However,
it is our primary intention to accomplish this undertaking such that a reader does
not need to be proficient in spi-calculus or its relatives. Thus, we propose—for
an only slightly refined narration syntax—a formal semantics in which we cast in
high-level narration terms the behavior of a corresponding low-level spi-calculus
semantics. Analysis techniques can now be built on top of this direct semantics.
     To the process calculus audience, mainly as a by-product, we offer a gentle
systematic way to comprehend and formally justify spi-calculus representations
corresponding to protocol narrations. In particular, the uniform generation of
“checks-on-reception” was lacking in earlier translations. In this sense, our formal
description can also be seen as an abstract formulation of our compiler [Gen03].
     Related work and future work are deferred to the concluding section (§5).
```

## Page 4

```text
    M, N ::= a A {M }N (M . N )                           (messages M )
       T ::= A;B:M                                        (exchanges)
       L ::=  T ; L                                      (narrations)
       D ::= A knows M A generates n private k            (declarations)
       P ::= D; P L                                       (protocol narrations D)

                           Table 2. Protocol narrations



1   Extending protocol narrations

Like in the competing approaches on the representation of protocol narrations,
we extend narrations with a header that declares the initial knowledge of each
agent, the names generated by them and also the names that are assumed to be
initially only known by the system (this last point permits to simulate for exam-
ple a first pass where shared keys have been distributed among some agents).
    Hence, an extended protocol narration is composed of two parts: a sequence
of declarations followed by the narration itself. The agents are picked among a
countably infinite set A of agent names ranged over by A, B, C, . . . , S, . . . and
the messages are built upon a countably infinite set N of names ranged over by
a, b, c, . . . , k, l, m, n, . . .. For sake of simplicity, we assume that A ∩ N = ∅.
    For simplicity, we consider here only the possibility to concatenate messages
(denoted by (M . N ) for M and N ) or to encrypt them under a shared-key
cryptosystem ({M }N is the encryption of message M with shared-key N ). It is
straightforward to extend the following formal development to a richer message
language (using ideas of [Bri04,BBN04]). We implicitly assume that all agents
involved in the protocol know each other; this can be generalized by explicit
declarations. The syntax of messages and protocol narrations is given in Table 2.
    The meaning of private k is that k is a name which is initially only available
for the agents involved in the protocol. Typically, it is useful to simulate that
an agent A and a server S initially share a secret key kAS . The meaning of
A knows M is simply that initially, agent A knows the piece of data M . Finally
the meaning of A generates n is that A will generate a fresh name n (typically
a nonce). For the sake of clarity, we enforce fresh generated names to be declared
explicitly. Table 3 shows the Denning-Sacco protocol using our framework.


            private kAS ; private kBS ;
            A knows kAS ; A knows t; B knows kBS ; B knows t;
            S knows kAS ; S knows kBS ; S knows t; S generates kAB ;
            A;S:(A . B);
            S;A:{((B . (kAB . t)) . {(A . (kAB . t))}kBS )}kAS ;
            A;B:{(A . (kAB . t))}kBS ; 

             Table 3. Denning-Sacco protocol, with formal declarations
```

## Page 5

```text
   It often happens in cryptographic protocols that a secret is shared by several
participants. For this reason, we propose to introduce as a macro the construct
                                A1 , . . . , An share k
which is intended to mean that the agents A1 , . . . , An share the secret name k.
This macro is simply expanded into:
                    private k; A1 knows k; . . . ; An knows k
To ease the writing of formal declarations, one can also imagine to introduce the
shortcut A1 , . . . , An knows M to mean A1 knows M ; . . . ; An knows M .


2    Compiling protocol narrations
Target syntax. As motivated in the Introduction, executable narrations (set X ,
as defined in Table 4) are to be more explicit about the behavior of individual
agents. Instead of atomic exchanges of the form A;B:M as used in the standard
narrations of Table 2, we observe four more fine-grained basic actions (nonter-
minal I in Table 4): emission A:B!E, reception B:?x, and checking B:φ, which
are explicitly attached to some principal, and scoping νk, which is reminiscent of
the spi-calculus and represents the creation and scope of private names. Scoping
is decoupled from principals, allowing us to use a single construct for names that
are private and generated according to the declarations of §1.
    In interacting systems, when an agent receives a message, it binds it to a fresh
variable for reference in subsequent processing. For this purpose, we introduce a
well-founded totally ordered countably infinite set x, y, z, . . . of variables V that
we assume to be disjoint from A ∪ N . An agent can operate in different ways
on a message: (1) as with the previous standard narrations, it can concatenate
two messages or encrypt one message with another (the key); (2) it can project
a message onto its parts using π1 (E) or π2 (E) (if E “represents” a pair of two
messages) or decrypt it using DF (E) (if it knows the key “represented by” F
that was used to encrypt the message “represented by” E). Since an agent does
not only handle messages but also variables, we introduce the notion of message
expressions (E ), including the above further operations. The process of finding
out whether some expression indeed “represents” some particular message, will
be formalized later on using the evaluation function in Table 10.


          E, F ::= a A {E}F (E . F )              (expressions E )
                   x DF (E) π1 (E) π2 (E)
          φ, ψ ::= tt [ E = F ] [ E : M ] φ ∧ φ   (formulae F )
             I ::= νk A:B!E A:?x A:φ              (simple action)
            X ::=  I; X                          (executable narrations X )

                      Table 4. Syntax of executable narrations
```

## Page 6

```text
    Formulae φ on received messages are described by (conjunctions of) two
kinds of checks: equality tests [ E = F ] on expressions denote the comparison of
two bit-streams of E and F ; well-formedness tests [ E : M ] denote the verification
of whether the projections and decryptions contained in E are likely to succeed.
    Table 4 lists the syntax of expressions, formulae and executable narrations.
In the following, we will omit the trailing ;  of a non-empty executable narration.
Moreover, we overload the operator ; to also concatenate narrations.

Definition 1 Let M ∈ M, E ∈ E, φ ∈ F, x ∈ V. We let n(M ), n(E), and n(φ)
denote the set of names occurring in M , E, and φ, respectively. Similarly, we
let v(E) and v(φ) denote the set of variables occurring in E and φ. E{M/x } and
φ{M/x } denote the substitution of M for x in E and φ, respectively.

Knowledge representation. As motivated in the Introduction, the central point of
the actual behavior of protocols is to find out which checks are to be performed.
We further motivated that such checks need to be based on (1) the narration
code, which statically spells out the intended message to be received, and (2) the
current knowledge at the moment of reception, which imposes constraints on how
much the recipient can dynamically learn from the received message and on what
other information the newly acquired knowledge must be consistent with.
    Instead of accumulating only the dynamically acquired messages (stored in
variables x) we propose to tightly connect the (according to the narration) stat-
ically intended messages M with the dynamically received actual messages x.
For this, we simply use pairs (M, x). Since consistency checks will then (have
to) operate on such pairs, we need to generalize this representation of principal’s
knowledge to finite subsets of M × E . The underlying idea is that a pair (M, E)
means that the expression E is supposed to be equal (or: has to evaluate) to M .
    The following definition introduces knowledge sets, and also some tradition-
ally employed operations on them: synthesis reflects the closure of knowledge
sets using message constructors; analysis reflects the exhaustive recursive de-
composition of knowledge pairs as enabled by the currently available knowledge.

Definition 2 (Knowledge) Knowledge sets K ∈ K are finite subsets of M×E.
    The set of names occurring in K is denoted by n(K).
    The synthesis S(K) of K is the smallest subset of M × E containing K and
satisfying the syn-rules in Table 5.



                               (M, E) ∈ S(K)       (N, F ) ∈ S(K)
                    syn-pair
                                   ((M . N ), (E . F )) ∈ S(K)

                               (M, E) ∈ S(K)      (N, F ) ∈ S(K)
                    syn-enc
                                   ({M }N , {E}F ) ∈ S(K)

                                 Table 5. Synthesis
```

## Page 7

```text
                                            (M, E) ∈ K
                               ana-ini
                                          (M, E) ∈ A0 (K)

                 ((M . N ), E) ∈ An (K)                      ((M . N ), E) ∈ An (K)
       ana-fst                                    ana-snd
                 (M, π1 (E)) ∈ An+1 (K)                     (N, π2 (E)) ∈ An+1 (K)

                           ({M }N , E) ∈ An (K)      (N, F ) ∈ S(An (K))
                 ana-dec
                                     (M, DF (E)) ∈ An+1 (K)

                             ({M }N , E) ∈ An (K)        (N, F ) 6∈ S(An (K))
              ana-dec-rec
                                          ({M }N , E) ∈ An+1 (K)

                                   (M, E) ∈ An (K)        M ∈N ∪A
                    ana-nam-rec
                                            (M, E) ∈ An+1 (K)

                                   Table 6. Analysis



                                S
    The analysis A(K) of K is n∈N An (K) where the sets Ai (K) are the small-
est sets satisfying the ana-rules in Table 6.

Our definition of analysis refines the usual approach reminiscent of Paulson
[Pau98]. Instead of directly defining a “flat” analysis set, we had to define a
finitely stratified hierarchy (An (K))n∈N . Essentially, the index n of an analysis
set An (K) approximates the number of proper deconstruction steps that were
needed in order to derive its knowledge items (see the rules ana-ini, ana-fst,
ana-snd, and ana-dec). In contrast to the standard approach, corresponding
to An (K) ⊆ An+1 (K), here only certain items—not all of them—may be be
propagated from analysis level n to n+1 without proper deconstruction step.
    As the following example shows, with the notion of knowledge of this paper
the simple rule An (K) ⊆ An+1 (K) would allow us to possibly analyse the same
message several times, in different ways, which would indeed be harmful. Assume
that we remove the rules ana-dec-rec and ana-nam-rec as well as the indices
of analysis sets in Table 6 (which amounts to admitting An (K) ⊆ An+1 (K)).
If we now analyze the knowledge set K = {(k, k), ({k}k , x)} according to this
“standard” approach then we would first get the pair (k, Dk (x)), then the pair
(k, DDk (x) (x)), then (k, DDDk (x) (x) (x)), etc. The resulting analysis set A(K)
would be of infinite size, and thus not even be a knowledge set2 , which counters
the goal of providing a finite representation of the knowledge of participants.
    Instead, we control the propagation from analysis level n to n+1 by the
rules ana-nam-rec and ana-dec-rec. Knowledge items (M, E) can only be
propagated to the next level of the analysis if M is not analysable (i.e., de-
2
    In contrast, the “standard” analysis of the corresponding (i.e., projected onto the
    static component) knowledge set K1 = {k, {k}k } simply yields A(K1 ) = {k, {k}k }.
```

## Page 8

```text
constructible) with the knowledge of the same level: either M is a pure name
(possibly an agent name) or M can not be decrypted with knowledge from the
same analysis level. Note that when computing the sequence (An (K))n∈N , the
rules ana-fst, ana-snd and ana-dec strictly decrease the size of the messages,
so they can only be applied a finite number of times. Thus, it is obvious that
the sequence (An (K))n∈N converges and thus A(K) is finite.

Generating checks. The above knowledge representation allows us to generate
the checks required on message reception in a justified manner. Recall that these
checks must verify (1) in how far the expectations of the recipient on the received
message (as expressed statically in the narration) are matched according to the
recipient’s current knowledge, and (2) in how far the gained knowledge is con-
sistent with previously acquired knowledge.
    Thus, obviously necessary checks are due to the type of messages: if an ex-
pression shall correspond to a pair then it better allows for projections; if an
expression shall correspond to an encrypted piece of data, then it better allows
for decryption with the appropriate (corresponding) key—but only if it is known.
    Less obviously required checks result from the following observation. Since a
message (identifier) M may occur more than once in a protocol narration it may
happen that, in some knowledge set, M is related to two different expressions E1
and E2 . As M was precisely used in protocol narrations to indicate the very same
piece of data, such a knowledge set can only be considered consistent if E1 and
E2 indeed evaluate to the same message. Let us assume, as it is customary, that
agents dispose of some meaningful initial knowledge (usually of the form (M, M )
with M representing some initially known key or participant name). Then, the
consistency check for repeated occurrences of data implicitly may take care of
testing, e.g., whether some received datum was sent by the expected agent.
    To formalize these requirements, we generate consistency formulae.


Definition 3 (Consistency formula) Let K be a knowledge set. Its consis-
tency formula Φ(K) is defined as follows:

                   def       V
            Φ(K) =               ((M . N ),E)∈K   ([ π1 (E) : M ] ∧ [ π2 (E) : M ])
                             V
                         ∧       ({M }N ,E)∈K ∧ (N,F )∈S(K)     [ DF (E) : M ]
                             V
                         ∧       (M,Ei )∈K ∧ (M,Ej )∈K ∧ Ei 6=Ej    [ Ei = Ej ]

The third conjunction clause actually may include some of the checks produced
in the other conjunction clauses. Since our main goal was to capture all possible
checks in a uniform manner, we accept this redundancy.
    Usually, knowledge sets can often be simplified without loss of information
by reducing complex elements to their parts. In our case, we can further simplify
due to the occurrence of duplicated elements; there is no loss of information once
the consistency formula of Definition 3 remembers the duplication.
```

## Page 9

```text
Definition 4 (Irreducibles) Let K be a knowledge set. We define the set of
irreducibles I(K) as follows:
                                                                        
        def            {((M . N ), E) ∈ A(K)}
   I(K) = A(K) \
                     ∪ {({M }N , E) ∈ A(K) | ∃F ∈ E : (N, F ) ∈ S(A(K))}

Let ∼ denote the equivalence relation on M×E induced by (M, E) ∼ (N, F ) ⇐⇒
M = N . We let rep(K) denote the result of deterministically selecting3 one
representative element for each equivalence class induced by ∼ on K.

Example 1 To see all the previous definitions in action, we consider the ini-
tial knowledge K0 = {(A, A), (B, B), (S, S), (kAS , kAS ), (t, t)} of agent A of the
Denning-Sacco protocol given Table 3.
    (For the sake of readability, we sometimes write M • E for (M, E).)
                           def
     We now consider K = K0 ∪{({((B . (kAB . t)) . {(A . (kAB . t))}kBS )}kAS , x1 )}.
                                                                                 
                         
                          ((B . (kAB . t)) . {(A . (kAB . t))}kBS ) • DkAS (x1 ) 
                                                                                  
                                                (B . (kAB . t)) • π1 (DkAS (x1 )) 
                         
                                                                                 
                         
                                                                                 
                                                                                  
                                  {(A . (kAB . t))}kBS • π2 (DkAS (x1 ))
                         
                                                                                 
                                                                                  
                                                                                 
     We have A(K) = K ∪                            B • π1 (π1 (DkAS (x1 )))         .
                                      (k     . t) • π   (π   (D     (x  )))
                                                                                 
                                        AB            2    1   k      1
                         
                                                                AS
                                                                                  
                                                                                  
                                                                                 
                                      kAB • π1 (π2 (π1 (DkAS (x1 ))))
                         
                                                                                 
                                                                                  
                         
                                                                                 
                                                                                  
                                    t • π2 (π2 (π1 (DkAS (x1 ))))
                                                                                 


     Φ(A(K)) =       [ DkAS (x1 ) : M ]
                   ∧ [ π1 (DkAS (x1 )) : M ] ∧ [ π2 (DkAS (x1 )) : M ]
                   ∧ [ π1 (π1 (DkAS (x1 ))) : M ] ∧ [ π2 (π1 (DkAS (x1 ))) : M ]
                   ∧ [ π1 (π2 (π1 (DkAS (x1 )))) : M ] ∧ [ π2 (π2 (π1 (DkAS (x1 )))) : M ]
                   ∧ [ π1 (π1 (DkAS (x1 ))) = B ] ∧ [ π2 (π2 (π1 (DkAS (x1 )))) = t ]
                                                                                  
                                            {(A . (kAB . t))}kBS • π2 (DkAS (x1 ))
     And finally, rep(I(K)) = K0 ∪                                                  .
                                               kAB • π1 (π2 (π1 (DkAS (x1 ))))
    Here, rep(I(K)) includes (t, t) instead of (t, π2 (π2 (π1 (DkAS (x1 ))))) and (B, B)
instead of (B, π1 (π1 (DkAS (x1 )))).

The compilation. We now have set up all the required ingredients to compile an
extended protocol narration into an executable protocol narration.

Definition 5 (Compilation) The translation X J·K(υ,$,κ,ν) : D → X is defined
inductively in Table 7, where υ ⊂ V (current set of used variables), $ ⊂ N
(current set of private names), κ : A → K (partial mapping from agents to
their current knowledge), and ν : A → N (partial mapping from agents to their
current set of generated names).
3
    Choose a well-founded total order for expressions and select the smallest expression.
```

## Page 10

```text
    Let P ∈ D be a protocol narration. Let AP denote the set of agent names
appearing in P . Then, X JP K(∅,∅,κP ,∅) denotes the compilation of P , where the
initial knowledge κP is defined by κP (A) := {(B, B) | B ∈ AP } for all A ∈ AP .
    P is called well-formed iff its compilation is defined.

For simplicity, the compilation assumes that all agents initially know each other,
as expressed in the initial knowledge set κP . Checks-on-reception are deduced
from the individual knowledge set of a receiver. To avoid to perform the same
checks again and again, the compilation keeps the knowledge sets of κ in reduced
form, i.e., κ(A) = rep(I(κ(A))). To update f ∈ {κ, υ}, we note f [x←y] with
f [x←y] (x) = y and f [x←y] (z) = f(z) for z 6= x.
    The compilation of private k and A generates n checks in both cases that
the local (or generated) name is fresh, but differs with respect to the addition of
the fresh name to the knowledge sets of agents: whereas A generates n increases
the knowledge of A, the name k of private k is not added to any knowledge;
this task is deferred to explicit A knows k clauses for the intended A.
    The compilation of A;B:M checks that M can be synthesized by A, picks a
new variable x and adds the pair (M, x) to the knowledge of B.4 The consistency
                 0                                                   0
formula Φ(A(KB     )) of the analysis of this updated knowledge KB      defines the
checks φ to be performed by B at runtime. Note that this must be done on the
non-reduced version. In fact, it is just the consistency check that allows us then
to continue with the knowledge in reduced form.

Example 2 Let DS be the Denning-Sacco protocol presented Table 3.
  We have κDS : A → K
                   A 7→ {(A, A), (B, B), (S, S)}
                   B 7→ {(A, A), (B, B), (S, S)}
                   S 7→ {(A, A), (B, B), (S, S)}
  DS is well-formed and its compilation is
  X JDSK(∅,∅,κDS ,∅) =
                νkAS ; νkBS ; νkAB ;
                A:S!(A . B);                                         S:?x0 ; S:φ0 ;
                S:A!{((B . (kAB . t)) . {(A . (kAB . t))}kBS )}kAS ; A:?x1 ; A:φ1 ;
                A:B!π2 (DkAS (x1 ));                                 B:?x2 ; B:φ2
                def
     where φ0 =         [ π1 (x0 ) : M ] ∧ [ π2 (x0 ) : M ]
                      ∧ [ π1 (x0 ) = A ] ∧ [ π2 (x0 ) = B ]
                def
            φ1 = Φ(A(K)) where K has been defined in Example 1
                def
            φ2 =        [ DkBS (x2 ) : M ]
                      ∧ [ π1 (DkBS (x2 )) : M ] ∧ [ π2 (DkBS (x2 )) : M ]
                      ∧ [ π1 (π2 (DkBS (x2 ))) : M ] ∧ [ π2 (π2 (DkBS (x2 ))) : M ]
                      ∧ [ π1 (DkBS (x2 )) = A ] ∧ [ π2 (π2 (DkBS (x2 ))) = t ]
4
    Usually, narrations are defined such that the sender A is supposed to statically know
    the precise name B of the intended receiver. In a dynamic scenario, the compilation
    would need to check that B is synthesizable by A.
```

## Page 11

```text
                             (υ,$,κ,ν) def
                     X JK             = 
                                                             0
                             (υ,$,κ,ν) def
                                       = X JP K(υ,$,κ ,ν)
                                                                                           S
      X JA knows M ; P K                                                     if n(M ) ∩            ν(A) = ∅
                                                                                          A∈A
                                                    0        def
                                             where KA = κ(A) ∪ {(M, M )}
                                                       0     def             0
                                             and   κ         = κ [A ← rep(I(KA ))]
                             (υ,$,κ,ν) def
         X Jprivate k; P K             = νk; X JP K(υ,$∪{k},κ,ν)      S
                                                          if k 6∈ $ ∪   (n(κ(A)) ∪ ν(A))
                                                                                   A∈A

                             (υ,$,κ,ν) def                 (υ,$,κ0 ,ν 0 )
    X JA generates n; P K              = νn; X JP K                                S
                                                                     if n 6∈ $ ∪       (n(κ(A)) ∪ ν(A))
                                                                                   A∈A
                                                    0        def
                                             where KA = κ(A) ∪ {(n, n)}
                                                             def
                                             and   κ0 = κ [A ← rep(I(KA
                                                                      0
                                                                        ))]
                                                             def
                                             and   ν 0 = ν [A ← ν(A) ∪ {n}]
                                                                                               0
                             (υ,$,κ,ν) def
          X JA;B:M ; P K               = A:B!E ; B:?x ; B:φ ; X JP K(υ∪{x},$,κ ,ν)
                                                        if A 6= B and (M, E) ∈ S(κ(A))
                                                             def
                                             where x = min(V \ υ)
                                                    0        def
                                             and   KB = κ(B) ∪ {(M, x)}
                                                             def
                                             and   κ0 = κ [B ← rep(I(KB
                                                                      0
                                                                        ))]
                                                            0def
                                             and   φ = Φ(A(KB ))

                                  Table 7. Definition of X J·K·



    In the last example, the obtained formulae apparently contain some redun-
dant checks. As usual, two formulae φ and ψ may be considered equivalent if for
all substitutions σ : V → M , we have JφσK = JψσK. Then, for example, φ2 is
equivalent to φ02 where:
                    def
                 φ02 = [ π1 (DkBS (x2 )) = A ] ∧ [ π2 (π2 (DkBS (x2 ))) = t ]

    Formulae like φ2 are to be generated automatically, and it seems mandatory
to also provide automatic simplification to remove redundant checks. However,
in general, it is not obvious to define an intuitive notion of minimality for formu-
lae. For example, φ = [ E1 = F1 ] ∧ [ E2 = F2 ] and ψ = [ (E1 . E2 ) = (F1 . F2 ) ] are
equivalent; which one should be qualified as simpler? An even more interesting
case is φ = [ E = F ] ∧ [ G : M ] and ψ = [ π1 ((E . G)) = F ], which indicates that
there is a trade-off between the bare number of conjoints and their size.


3     Executing protocol narrations
In this section, we propose an operational semantics for narrations. It proceeds in
a traditional syntax-directed manner by analyzing the current top-level construct
```

## Page 12

```text
                              def
                     {M/x }@A = ( 
                               def   A0 :B!E; X{M/x }@A         if A0 6= A
         (A0 :B!E; X){M/x }@A =              M         M
                                     A:B!E{ /x }; X{ /x }@A otherwise
                                   8
                                       0       M            0
                                   <A :?y; X{ /x }@A if A 6= A
                                   >
              0        M       def
           (A :?y; X){ /x }@A = A:?y; X{ /x }@A if A = A0 and y 6= x
                                               M
                                   >
                                   ( A:?x; X             otherwise
                                   :
                                      0
                               def   A  :φ; X{M
                                                /x }@A       if A0 6= A
            (A0 :φ; X){M/x }@A =           M         M
                                     A:φ{ /x }; X{ /x }@A otherwise
                              def
              (νn; X){M/x }@A = νn; X{M/x }@A
                               Table 8. Substitution



in order to see what to execute next. Since narrations contain some implicit
concurrency among principals, we introduce a structural reordering relation to
shuffle concurrently enabled actions to the top level. The actual execution of
steps further needs to take care of the evaluation of messages to be sent, and
also to prevent from name clashes that are possible due to the presence of binders.

Binders and α-conversion. Our language of executable narrations contains two
sort of binders: one for names and one for variables.
    The first binder is introduced by the construction νn. If X = νn; X 0 , then n
is bound in X (i.e. the free occurrences of n in X 0 refers to this binder). As the
                                                                   0
identity of n is not important, we identify X with νn0 ; X 0 {n /n } where n0 is a
                                    0 n0         0
name that is not free in X and X { /n } is X where all the free occurrences of
                                                0
n has been replaced with n0 . X and νn0 ; X 0 {n /n } are called α-equivalent. In the
following, we identify α-equivalent executable narrations. Now, for an executable
narration X, we can define the usual bound names bn(X), free names fn(X) of
                                      0
X and, moreover, if n, n0 ∈ N , X{n /n }, the substitution of n0 for n in X.
    The second binder is the one introduced by the construction A:?x. If X =
A:?x; X 0 , then x is bound in the actions of X 0 concerning A: indeed, if further
in the executable narration, B refers to x, the x is not the same as the one used
by A. Since variables will typically be substituted with messages, we do not need
α-conversion on variables but we need to define a new kind of local substitution:
if X is an executable narration, x ∈ V , M ∈ M with n(M ) ∩ bn(X) = ∅ (which
can be assured by choosing a suitable α-equivalent version of X), and A ∈ A,
we define in Table 8 the substitution X{M/x }@A of M for x in X on A.

Reordering. Protocol narrations are sequences of actions. However, the sequen-
tial character is not always causally motivated. Instead, the order of two consec-
utive actions carried out by different principals can always be swapped, because
—after our split of message exchanges in the compilation process of Section 2—
they are independent. The same holds for the consecutive occurrence of an action
and a scope, unless the scope’s name occurs in the action. Formally, we manifest
the swapping of independent actions in a structural congruence relation.
```

## Page 13

```text
                        A 6= C                                        A 6= C
   ∼
   =-S-S                                            ∼
                                                    =-S-C
           A:B!E; C:D!F ∼
                        = C:D!F ; A:B!E                     A:B!E; C:φ ∼
                                                                       = C:φ; A:B!E

                        A 6= C                                       A 6= C
     ∼
     =-S-R                                           ∼
                                                     =-R-C
              A:B!E; C:?x ∼= C:?x; A:B!E                      A:?x; C:φ ∼
                                                                        = C:φ; A:?x

                        A 6= C                                      A 6= C
        ∼
        =-R-R                                       ∼
                                                    =-C-C
                A:?x; C:?y ∼
                           = C:?y; A:?x                      A:φ; C:ψ ∼= C:ψ; A:φ

                         n 6∈ n(E)                                 n 6∈ n(φ)
           ∼
           =-S-N                                      ∼
                                                      =-C-N
                   A:B!E; νn ∼
                             = νn; A:B!E                      A:φ; νn ∼= νn; A:φ
            ∼
            =-R-N                                    ∼
                                                     =-N-N
                    A:?x; νn ∼
                             = νn; A:?x                       νn; νm ∼
                                                                     = νm; νn

                                   Table 9. Reordering



Definition 6 The reordering ∼   = ⊆ X × X is the least equivalence relation satis-
fying the rules given in Table 9, and closed under contexts of the form X ; [·] ; X 0 .
    We define ∼=α to be the union of ∼ = and α-equivalence.
Given a particular message exchange A;B:M , it may possibly seem surprising
at first that the reordering relation allows the respective reception action B:?x to
occur before its associated emission action A:B!M . Clearly, the received message
cannot be the intended one. Such a behavior must be dealt with carefully, e.g.,
by rejecting unintended messages, but its existence cannot be avoided; it is a
matter of fact in concurrent systems that exchange messages asynchronously.

Evaluation of expressions and formulae. Table 10 shows how to evaluate expres-
sions and formulae. The definitions are straightforward and offer no surprises,
except for allowing the observation that [ E : M ] is just a macro for [ E = E ].

Labeled transitions. We define a straightforward labeled semantics of executable
narrations, in style influenced by semantics for the spi-calculus, in Table 11.
                                                                        A:β
     Our semantics relates two executable narrations with a transition −−→ where
A ∈ A and β is either an input action ?M where M ∈ M or a bound output
action (ν ñ) B!M where ñ is a (possibly empty) list of pairwise distinct names
n1 · · · nk (that are bound in the remainder), B ∈ A and M ∈ M . If k = 0 (i.e.
ñ is empty), we will simply write B!M . Note that there is no internal action in
our formal semantics of narrations. We might also have introduced a rule like
                                 A:(ν ñ) B!M              B:?M
                            X −−−−−−−→ X 0           X 0 −−−−→ X 00
                      Com                       τ
                                            → ν ñ; X 00
                                           X−
but we tend to insist on the fact that every communication necessarily passes
through the network, while such a rule Com would allow to avoid this.
```

## Page 14

```text
         Definition of J·K : E → {⊥} ∪ M
                      def
                JEK = E                  if E ∈ N ∪ A
                      def
           J(E . F )K = (M . N )         if JEK = M ∈ M and JF K = N ∈ M
                      def
           Jπ1 (E)K = M                  if JEK = (M . N ) ∈ M
                      def
           Jπ2 (E)K = N                  if JEK = (M . N ) ∈ M
                      def
            J{E}F K = {M }N              if JEK = M ∈ M and JF K = N ∈ M
                      def
           JDF (E)K = M                  if JEK = {M }N ∈ M and JF K = N ∈ M
                      def
               JEK = ⊥               in all other cases
         Definition of J·K : F → {true, false}
                      def
                JttK = true
                      def
            Jφ ∧ ψK = JφK and JψK
                      def
         J[ E = F ]K = true              if JEK = JF K = M ∈ M
                      def
         J[ E : M ]K = true              if JEK = M ∈ M
                      def
                JφK = false              in all other cases

Table 10. Evaluation of expressions (can fail, in particular if v(E) 6= ∅) and formulae



              JEK = M ∈ M
    Send                A:B!M
                                         Receive                A:?M
                                                                                  M ∈M
           A:B!E; X −−−−→ X                         A:?x; X − → X{M/x }@A
                                                            −−−

               A:β                                          A:(ν ñ) B!M
            X −−→ X 0                                  X −−−−−−−→ X 0
Check                       JφK = true       Open                             z ∈ n(M ) \ {ñ}
                 A:β                                          A:(νz ñ) B!M
        A:φ; X −−→ X 0                              νz; X −−−−−−−−→ X 0

                                                              A:β
                                         X∼
                                          =α X
                                               0
                                                          X 0 −−→ X 00
                            Rearrange               A:β
                                                X −−→ X 00

                 Table 11. Labeled semantics of executable narrations



4    Rewriting protocol narrations . . . into spi-calculus

The spi-calculus is a process calculus that was designed in order to study cryp-
tographic protocols. In this section, we show that executable narrations closely
correspond to terms in a quite restricted fragment of the spi-calculus.

Syntax We use a finite spi-calculus without choice, generated as P by:

                     P ::= 0 E(x).P EhF i.P P | Q (νn) P φP

We use the same syntactic categories (names, agent names) as for narrations.
```

## Page 15

```text
          JEK = A ∈ A          M ∈M                       JEK = A ∈ A           JF K = M ∈ M
  Input                                       Output
                      AM       M                                                AM
           E(x).P −−−→ P { /x }                                        EhF i.P −−−→ P

               (ν ñ) A M
            P −−−−−−→ P 0                                                 µ
                                                                         → P0
                                                                       P −
  Open                             z ∈ n(M ) \ ñ         Res                          n 6∈ fn(µ)
                 (νz ñ) A M                                              µ
          (νz) P −−−−−−→ P 0                                              → (νn) P 0
                                                                   (νn) P −
                 µ                                             µ
                → P0
              P −                                           → P0
                                                          P −
    Guard         µ     0
                          JφK = true           Par             µ          bn(µ) ∩ fn(Q) = ∅
             φP −
                →P                                           → P0 |Q
                                                        P |Q −
                                                           µ
                                         P ≡ P0         P0 −
                                                           → P 00
                               Struct               µ
                                                  → P 00
                                                P −

                      Table 12. Labeled semantics of spi-calculus



   In process E(x).P , the variable x is bound in P and in the process (νn) P ,
the name n is bound in P . For a process P , we denote its set of free names fn(P ),
bound names bn(P ), free variables fv(P ) and bound variables bv(P ).

Semantics Table 12 shows a labeled semantics for the spi-calculus. It relies on the
definition of structural congruence ≡ defined as the least congruence satisfying:
 – ∀P, Q, R : (P | Q) | R ≡ P | (Q | R)
 – ∀P, Q : P | Q ≡ Q | P
 – ∀P : P | 0 ≡ P
 – ∀P, Q, n : (νn) P | Q ≡ (νn) (P | Q) if n 6∈ fn(Q)
 – ∀P, Q : P ≡ Q if P and Q are α-equivalent
Communication can only occur on agent names. Moreover, since it is syntac-
tically not possible to hide an agent name from outside, we do not consider
internal communications. Transitions are thus of two kinds: either an input ac-
tion A M or a bound output action (ν ñ) A M where in both cases A ∈ A and
M ∈ M , ñ being a (possibly empty) list of pairwise distinct names that are
binding occurrences in M .

Executable narrations in spi-calculus As the reader might have noticed, the exe-
cutable narrations as of §2 and the spi-calculus above are similar. Thus, we may
now provide a straightforward translation of executable narrations into the spi-
calculus and easily show that the semantics is preserved. The main idea is that
the implicit concurrency structure of narrations as encoded with explicit agent
names is projected out (XA of Definition 7) and explicitly represented using the
parallel composition operator of the spi-calculus. Any intended sequential occur-
rence of actions, namely those actions that are associated to the same agent, is
preserved by using the prefix operator of the spi-calculus. The private names are
then simply put as a top-level restricted around the parallel composition.
```

## Page 16

```text
                     def
            A() = ∅
                     def
    A(A:B!E; X) = {A} ∪ A(X)                                   def
                     def                                    A = ( 0
     A(A:?x; X) = {A} ∪ A(X)
                                                                def   BhEi.XA if A0 = A
                     def
      A(A:φ; X) = {A} ∪ A(X)                    (A0 :B!E; X)A =
                                                                      X          otherwise
                     def
       A(νn; X) = A(X)                                              ( A
                                                                def   A(x).X    if A0 = A
                                                  (A0 :?x; X)A =             A

                     def                                              X         otherwise
            R() = ∅                                                ( A
                                                                                0
                     def                                        def   φXA if A = A
    R(A:B!E; X) = R(X)                             (A0 :φ; X)A =
                     def                                              XA    otherwise
     R(A:?x; X) = R(X)                                         def
                     def                            (νn; X)A = XA
      R(A:φ; X) = R(X)
                     def
       R(νn; X) = {n} ∪ R(X)

                           Table 13. Definition of A(·), R(·), and ··



Definition 7 (Translation) Let X ∈ X be an executable narration.
1. A(X) (Table 13) defines the set of agents acting in X.
2. R(X) (Table 13) defines the set of fresh restricted names of X.
3. XA (Table 13) defines the spi projection of X on A ∈ A.
4. The translation T JXK of X into spi-calculus is defined by:
                            def
                                            Y
                      T JXK = (νn) n∈R(X)               XA
                                                             A∈A(X)
                               Q
    where (νn) n∈I and             n∈I denote n-ary restriction and composition.
               def                                  def
5. T JA:?M K = A M and T JA:(ν ñ) B!M K = (ν ñ) B M map transition labels.
   The following theorem concludes that the operational semantics of executable
narrations and their spi-calculus translations precisely coincide up to ≡.
Theorem 1. Let X ∈ X be an executable narration.
         A:β                          T JA:βK
1. If X −−→ X 0 then T JXK −−−−−→ P 0 with P 0 ≡ T JX 0 K.
            µ
            → P 0 then there exists A ∈ A, X 0 and β
2. If T JXK −
                     A:β
    such that X −−→ X 0 , P 0 ≡ T JX 0 K and µ = T JA:βK.

5   Conclusions
Contributions. In summary, we stepwise enhance protocol narrations in order
to build up enough structure such that a well-motivated formalization of their
semantics becomes possible. The main technical contribution is the proposal
of the automatic generation of “checks-on-reception”, together with a suitable
representation of the principals’ knowledge on which the generation depends.
    In summary, if one wants to reformulate informal protocol narrations within
a calculus like the spi-calculus, then we propose the following method:
```

## Page 17

```text
 1. Extend the narration, as shown in §1, by a declaration part making precise
    the origin of and initial knowledge about the involved data (names). This
    step requires human interaction, because ambiguities need to be resolved.
 2. Compile the resulting narration, as shown in §2, into an executable narration.
    This step can now be done automatically.
 3. Extract the implicit concurrency, as shown just above. Again, automatically.

It is worthwhile pointing out that our approach does not bother the protocol
designer to come up with suitable or sufficient checks-on-reception, because they
are generated automatically. Our approach does not even require the designer
to actually look at these generated checks at all.

Tool support. We have implemented the previous developments in OCaml, in-
cluding the syntactic sugar mentioned at the end of Section 1. Due to the big size
of the formulae generated, we have studied possible simplifications for them. To
this end, we have implemented naive ideas such as removing duplicated atoms,
or removing atoms like [ E : M ] when E is a message or when it appears as a
subexpression of the remaining formula. We also perform some rewriting inside
formulae, which apparently gives good result in practice.
    We have also investigated extension of the work of this paper towards richer
message languages (i.e. with public/private key, hashing). It appears that sim-
plifying formulae becomes even more of a necessity.

Related work. Sumii et. al. [STY05] propose a formal semantics of narrations
by translation into spi-calculus. The paper is written in Japanese, so it remains
unclear to us how they treat the problem of checks-on-reception. In any case, our
intention was to provide a formal semantics that does not require an underlying
(too) general process calculus, so our approach is still substantially different.
    The work of Bodei et. al. [BBD+ 03] is also similar to ours, although still
quite different. Like us, they present a refinement of protocol narrations, but the
respective checks-on-reception appear only informally. Like us, they split message
exchanges into three parts, albeit different to ours. A formal semantics is then
only provided after “rewriting”, again informally, refined narrations into terms
of their process calculus LySa. In the above paper (the only that we are aware
of), the system underlying their “systematic expansion” is not unambiguously
explained, while our expansion is fully automatic and generates a maximum
number of checks. Finally, their approach aims at static analysis techniques,
while we ultimately target at dynamic analysis in the form of bisimulation checks
[BBN04] in the full spi-calculus (LySa is channel-free).
    In other related approaches, narrations are reformulated or translated using
Casper [Low98], HLPSL2IF [BMV03], CAPSL [Mil], CASRUL [JRV00], or (s)pi-
calculus [AG99,Bla03]. They have in common that they do not easily help to
understand how the gap between the rather informal narrations and the target
formalism is bridged. A compiler can itself be interpreted as giving semantics to
narrations, but usually the translation process is not well explained or otherwise
justified, in particular regarding the treatment of checks-on-reception. Moreover,
```

## Page 18

```text
our interest was to try to formalize the semantics at the level of narrations rather
than by translation into some reasonably unrelated target formalism.
    A subtle, but interesting difference between our work and Casper [Low98]
is their modified message syntax using a construction M % v, meaning that the
recipient of M should not try to decrypt M. We think this construct was added
because of Casper’s rather strict policy to require, unless the % is used, to be able
to fully decrypt all messages (and possibly provide a warning in case this fails).
Our (arguably more flexible) policy is instead to require agents to always just try
to decrypt messages as far as their current knowledge permits, so we implicitly
let agents accept messages even if they cannot (yet) fully decrypt them.

Future work. Here, we do not tackle the fourth task listed by Abadi [Aba00]
on how to get to a formalization of concurrent sessions on the basis of proto-
col narrations. The main problem is that principals may play different roles in
concurrent sessions such that the lookup of their respective keys needs to be
dealt with dynamically. The usual convenient confusion of the two concepts of
principal and role is no longer appropriate, so we propose to non-trivially extend
the narration notation rather than providing a suboptimal semantics to an inap-
propriate notation. Note that this confusion also rules out the naı̈ve modeling of
concurrent sessions by the bare unbounded replication within spi-calculus. Some
inspiration from the work of Cremers and Mauw [CM05] may help us here.
    Furthermore, we intend to develop reasoning techniques for protocol narra-
tions via an environment-sensitive extension of our semantics that could be used
to define and study meaningful behavioral equivalences.
```

## Page 19

```text
References
[Aba00]   M. Abadi. Security Protocols and their Properties. In Foundations of Secure
          Computation, pages 39–60. NATO ASI, IOS Press, 2000.
[AG99]    M. Abadi and A. D. Gordon. A Calculus for Cryptographic Protocols: The
          Spi Calculus. Information and Computation, 148(1):1–70, 1999.
[BBD+ 03] C. Bodei, M. Buchholtz, P. Degano, F. Nielson and H. Nielson. Automatic
          validation of protocol narration. In Proceedings of 16th IEEE Computer
          Security Foundations Workshop (CSFW 16), pages 126–140, 2003.
[BBN04] J. Borgström, S. Briais and U. Nestmann. Symbolic Bisimulation in the Spi
          Calculus. In Proceedings of CONCUR 2004, volume 3170 of LNCS, pages
          161–176. Springer, Sept. 2004.
[Bla03]   B. Blanchet. Automatic Verification of Cryptographic Protocols: A Logic
          Programming Approach. In Proceedings of Principles and Practice of
          Declarative Programming (PPDP’03). ACM, 2003.
[BMV03] D. Basin, S. Mödersheim and L. Viganò. An On-The-Fly Model-Checker
          for Security Protocol Analysis. In Proceedings of ESORICS’03, LNCS 2808,
          pages 253–270. Springer-Verlag, Heidelberg, 2003.
[Bri04]   S. Briais. Formal proofs about hedges using the Coq proof assistant, 2004.
          http://lamp.epfl.ch/˜sbriais/spi/hedges/hedge.html.
[CJ97]    J. A. Clark and J. L. Jacob. A survey of authentication protocol literature.
          Technical Report 1.0, University of York, 1997.
[CM05]    C. Cremers and S. Mauw. Operational Semantics of Security Protocols.
          In Scenarios: Models, Algorithms and Tools (Dagstuhl 03371 Post-Seminar
          Proceedings), volume 3466 of LNCS, 2005.
[DY83]    D. Dolev and A. C. Yao. On the security of public key protocols. IEEE
          Transactions on Information Theory, IT-29(12):198–208, Mar. 1983.
[Gen03] C. Gensoul. Spyer — un compilateur de protocoles cryptographiques.
          Semester Project Report, EPFL, July 2003.
[JRV00] F. Jacquemard, M. Rusinowitch and L. Vigneron. Compiling and Verifying
          Security Protocols. In Logic for Programming and Automated Reasoning,
          volume 1955 of LNCS, pages 131–160. Springer-Verlag, November 2000.
[Low98] G. Lowe. Casper: A Compiler for the Analysis of Security Protocols. Journal
          of Computer Security, 6:53–84, 1998.
[Mil]     J. K. Millen. CAPSL: Common Authentication Protocol Specification Lan-
          guage. http://www.csl.sri.com/users/millen/capsl/.
[MvOV96] A. J. Menezes, P. C. van Oorschot and S. A. Vanstone. Handbook of Applied
          Cryptography. CRC Press, 1996.
[Pau98]   L. C. Paulson. The Inductive Approach to Verifying Cryptographic Proto-
          cols. Journal of Computer Security, 6(1-2):85–128, 1998.
[STY05] E. Sumii, H. Tatsuzawa and A. Yonezawa. Translating Security Protocols
          from Informal Notation into Spi Calculus. IPSJ Transactions on Program-
          ming, 45, 2005. Written in Japanese, abstract in English. To appear.
```
