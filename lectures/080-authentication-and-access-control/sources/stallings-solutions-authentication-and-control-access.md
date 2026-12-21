# Stallings Solutions - Authentication and Control Access.pdf

> Raw text extracted from `Stallings Solutions - Authentication and Control Access.pdf` (1 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
                                                                                                    2025‑10‑07


      Week 7 ‑ Authentication and Access Control (Stallings Solutions)

4.5

Suppose that the directory d and the file f have the same owner and group and that f contains the text some‑
thing. Disregarding the superuser, no one besides the owner of f can change its contents can change its con‑
tents, because only the owner has write permission. However, anyone in the owner’s group has write permis‑
sion for d, so that any such person can remove f from d and install a different version, which for most purposes
is the equivalent of being able to modify f. This example is from Grampp, F., and Morris, R. “UNIX Operating
System Security.” AT&T Bell Laboratories Technical Journal, October 1984.


4.8

4.8 (a)

Assuming that the applicant is indicated as a and grants g , the rule can be as follows ( e is ignored here):

 1    R1:can_access(a, g, e) ←
 2    (Age(a) > 35 Grants(g) Є {RG})




4.8 (b)

Assuming that the applicant is indicated as a and grants g , the rule can be as follows ( e is ignored here):

 1    R2:can_access(a, g, e) ←
 2    (Age(a) ≤ 35 Grants(g) Є {RG, TG})


Both rules can be combined into one as shown below:

 1    R:can_access(a, g, e) ←
 2    (Age(a) > 35 Grants(g) Є {RG}) V
 3    (Age(a) ≤ 35 Grants(g) Є {RG, TG})




                                                                                                                1
```
