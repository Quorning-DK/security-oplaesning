# Solutions - Stallings Brown.pdf

> Raw text extracted from `Solutions - Stallings Brown.pdf` (2 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
Solutions – Lecture 1
Problem 1.1:
Consider a student informa on system (SIS) in which students provide a university student number
(USN) and a card for account access. Give examples of conﬁden ality, integrity, and availability
requirements associated with the system and, in each case, indicate the degree of the importance
of the requirement.

Answer:

Apart from the card and USN, if the student needs to enter a pass key to access the informa on,
then the system must keep the pass key conﬁden al, both in the host system and during
transmission for a transac on. It must protect the integrity of student records. Availability of the
host system is important for maintaining the reputa on of the Ins tu on. The availability of SIS
machines is of less concern.



Problem 1.5:
Consider the following general code for allowing access to a resource:
DWORD dwRet = IsAccessAllowed(...);
if (dwRet == ERROR_ACCESS_DENIED) {
// Security check failed.
// Inform user that access is denied.
} else {
// Security check OK.
}

    a. Explain the security ﬂaw in this program.
    b. Rewrite the code to avoid the ﬂaw.

Hint: Consider the design principle of fail-safe defaults.

Answer:

    a. At ﬁrst glance, this code looks ﬁne, but what happens if IsAccessAllowed fails? For example,
       what happens if the system runs out of memory, or object handles, when this func on is
```

## Page 2

```text
     called? The user can execute the privileged task because the func on might return an error
     such as ERROR NOT ENOUGH MEMORY.
b.
DWORD dwRet = IsAccessAllowed(...);
if (dwRet == NO_ERROR) {
// Secure check OK.
// Perform task.
} else {
// Security check failed.
// Inform user that access is denied.
}

In this case, if the call to IsAccessAllowed fails for any reason, the user is denied access to the
privileged opera on.
```
