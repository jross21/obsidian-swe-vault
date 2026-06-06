---
title: "Two's complement"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: advanced
---

# Two's complement

> [!abstract] In a nutshell
> The standard scheme for representing negative integers in binary so addition just works.

## What it is
Computers store everything in [[Binary number|binary]], but plain binary has no minus sign. Two's complement is the clever convention almost every computer uses to represent *negative* whole numbers using only 0s and 1s — and it's designed so that ordinary binary addition gives the right answer even when negatives are involved.

The trick: the leftmost bit becomes the **sign bit**. If it's `0`, the number is positive (or zero) and reads normally. If it's `1`, the number is negative. To get the binary for a negative number, you take the positive version, **flip every bit**, then **add 1**. For example, in 4 bits, `+6` is `0110`; flip to `1001`, add 1 to get `1010`, which is `-6`.

The everyday analogy is a car odometer. If it reads `0000` and you roll it *backward* one notch, it wraps around to `9999` — which everyone understands as "negative one." Two's complement does the same wrap-around with binary, so subtracting is just adding a number that wraps past zero. The huge payoff is that the processor needs only *one* addition circuit; it never needs special hardware for subtraction or for negatives.

> [!tip] Why it matters
> - It's why **subtraction and addition share the same circuitry** — simpler, faster chips.
> - It explains **integer overflow** bugs, where adding two positives suddenly goes negative.
> - It has a single representation of zero (unlike older schemes), avoiding edge cases.
> - Understanding it demystifies why an `int8` ranges from -128 to +127, not -127 to +127.

## Example
```
Represent -6 in 4-bit two's complement:
  +6        = 0110
  flip bits = 1001
  add 1     = 1010   <- this is -6

Check by adding +6 and -6:
  0110 + 1010 = 1 0000  (drop the overflow bit) = 0000 = 0  correct!
```

The leading `1` in `1010` flags it as negative, and the math comes out clean.

## Diagram
```mermaid
flowchart LR
    A["Positive value: 0110 = +6"] --> B["Flip every bit: 1001"]
    B --> C["Add 1: 1010"]
    C --> D["Result: -6, sign bit is 1"]
```

> [!warning] Common pitfalls
> - Forgetting the asymmetric range: an N-bit value goes from -2^(N-1) to +2^(N-1)-1.
> - Overflow wrapping a large positive into a negative without any error raised.
> - Mixing signed and unsigned types so the same bits read as two different numbers.
> - Assuming right-shifting a negative behaves like dividing — it depends on the language.

## Review
- Which bit indicates the sign in two's complement?::The most significant (leftmost) bit; 1 means negative. #flashcard
- How do you negate a number in two's complement?::Flip all the bits, then add 1. #flashcard
- Why does the computer use two's complement?::So one addition circuit handles addition, subtraction, and negatives. #flashcard

## Related concepts
- [[Binary number]] — the base representation this builds on.
- Bit — the sign bit is what flags negatives.
- [[Bitwise operation]] — flipping bits (NOT) is part of negating.
- Byte — a signed byte ranges -128 to +127 via this scheme.
- [[Hexadecimal]] — signed values are often inspected in hex.

> [!info]- Learn more
> - [Two's complement — Wikipedia](https://en.wikipedia.org/wiki/Two's_complement)
> - [Two's Complement: A Guide — Built In](https://builtin.com/articles/twos-complement)
> - [Negative Values - Two's Complement — CS160 Reader](https://computerscience.chemeketa.edu/cs160Reader/DataRepresentation/TwosComplement.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
