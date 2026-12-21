# Lecture 7 - Authentication and Access Control (06/10)

## Reading

[Stallings]:

- [Section 3.1](aut.pdf)
- [Sections 4.1,- 4.6](ac.pdf)

[Your Password doesn't matter](https://techcommunity.microsoft.com/t5/Azure-Active-Directory-Identity/Your-Pa-word-doesn-t-matter/ba-p/731984). Alex Weinert, Microsoft, Blog-post, 2019-09-07.

## Exercises

1. Check on [this site](https://haveibeenpwned.com) where your credentials have leaked.
2. [Stallings] et al: Problems 4.5 and 4.8 (p. 165ff)
3. Solve the [over the wire bandit challenges](http://overthewire.org/wargames/bandit/bandit0.html), in particular levels 5, 6, and 7.
4. Given the 12 policy rules below, find the 7 potential conflicts.

Note (For exercise 4) - At a time: this corresponds to a decision to downgrade the classification of a document at a specific time. By order: in this case, the document can be downgraded only if the transmitter of this document gives the order to downgrade it.

Policy rules (for Exercise 3):

```text
R1: Generally, a document classified at the secret level ought to be downgraded after 10 years.
R2: Generally, a document classified at the confidential level ought to be downgraded after 5 years.
R3: The downgrading type of any occasional mission plan must be “at a time” and this document has to be downgraded in a short time.
R4: The downgrading type of any permanent mission plan must be “by order”.
R5: The downgrading type of any mission report must be “at a time”.  For any other document,
R6: if it is classified at the secret level, then it has to be downgraded, at the confidential level, after 10 years.
R7: if it is classified at the confidential level, then it has to be downgraded, at the public level, after 5 years
R8: A mission plan has to be downgraded “at a time”.
R9: A mission report has to be downgraded “by order”.
R10: A mission report which deals with a computer failure has to be downgraded “at a time”.
R11: A mission plan which deals with a mission which has been cancelled has to be downgraded “by order”.
R12: Any mission plan has to be downgraded, at the public level, the day after the end of the mission
```

Domain constraints (for Exercise 3):

```text
C1: At a given time, the classification level and the last classification date of a document must be unique.
C2: At a given time, the downgrading type of a document must be unique: at a time or by order, but not both.
C3: If the decision is to downgrade a document at a time, the pair (time,level) which represents the time at which downgrading is performed and the associated new classification must also be unique.
C4: A document is not both a mission plan and a mission report.
C5: An operational order is occasional or permanent, but not both.
C6: A mission plan can deal with only one mission.
C7: The end date of a mission is unique.
```

## Material

- Slides: [authentication-access-control-slides.pdf](aac24.pdf)
- Solutions: [Stallings Solutions - Authentication and Control Access.pdf](Stallings%20Solutions%20-%20Authentication%20and%20Control%20Access.pdf)
