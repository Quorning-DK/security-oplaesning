# Lecture 4 - Asymmetric Cryptography (15/09)

## Reading

- Berkeley: Chapters 10.1, 10.2, 10.3, 10.6, 11.1, 11.4, 12.1
- [Wikiversity: introduction to group theory](https://en.wikiversity.org/wiki/Introduction_to_group_theory)
- ElGamal:
  - [Local PDF](B02.pdf)
  - [Online version](https://caislab.kaist.ac.kr/lecture/2010/spring/cs548/basic/B02.pdf)

### Extra reading

The original Diffie-Hellman paper: W. Diffie and M. Hellman, [“New directions in cryptography,”](https://caislab.kaist.ac.kr/lecture/2010/spring/cs548/basic/B08.pdf) IEEE transactions on Information Theory, vol. 22, no. 6, pp. 644–654, 1976

## Exercises

**Group theory**

Demonstrate that the following are groups. State what are the neutral elements and inverse operators:

1. Integers with addition. Use facts you know about addition, e.g. `(x + y) + z = x + (y + z)` or `x + 0 = x`.
2. 16-bit strings with xor.
3. The numbers from `0` to `19` with wrap-around addition: `18 + 1 = 19`, `18 + 2 = 0`, `18 + 3 = 1`, ...

Hints:

- You do not need to think when your computer can simply check.
- In many modern programming languages, wrap-around addition can be implemented with the modulus operator `%`. For example:

```python
def compose(g, h):
    return (g + h) % 20
```

Demonstrate that the following are not groups:

1. Integers with multiplication.
2. Lists with list concatenation.

In your favourite program, implement a type/interface/protocol/abstract class that represents the abstract concept of "a mathematical group", that is, a possibly infinite set of elements, a neutral element, a binary composition operator, and a unary invert operator.

1. Implement:
   - integers with addition
   - 16-bit bit strings with xor
2. Test, for both implementations, that your implementation satisfies group laws.
3. Implement a general exponentiation operator that works on any group implementation.

**Diffie-Hellman**

Alice and Bob run Diffie-Hellman in the group `(Z/241Z)*` with generator `g = 7`.

1. If Alice picks the secret `a = 237` and Bob picks the secret `b = 9`, what will the shared secret be?
2. In the same group, with the same generator, Alberte and Benjamin run Diffie-Hellman. If the adversary observes the messages `A = 26` from Alberte to Benjamin and `B = 85` from Benjamin to Alberte, what is the shared secret `s`?
3. If the adversary instead observes the messages `A = 44` and `B = 201`, what is the shared secret `s`?

From the Stallings and Brown book:

- Problem 2.5
- Review questions 2.9 and 2.11

## Material

- Slides: [asymmetric-cryptography-slides.pdf](asymmetric-cryptography-slides.pdf)
- Solutions: [solution_asym_exercises.pdf](solution_asym_exercises.pdf)
- [Quiz](asym_crypto.pdf)
