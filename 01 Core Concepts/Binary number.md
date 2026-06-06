---
title: "Binary number"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: beginner
---

# Binary number

> [!abstract] In a nutshell
> A way of writing numbers using only 0s and 1s — the base-2 system computers use internally.

## What it is
A binary number is a number written using only two symbols: `0` and `1`. We're used to the decimal (base-10) system, where each digit can be one of ten values and each place is worth ten times the one to its right. Binary works the same way, except each digit can only be `0` or `1`, and each place is worth *twice* the one to its right: 1, 2, 4, 8, 16, and so on.

Computers use binary because they're built from billions of tiny switches that are either **off** (0) or **on** (1). Two states are easy and reliable to build in hardware, so every number, letter, image, and sound inside a computer is ultimately stored as a pattern of 0s and 1s. A single 0-or-1 digit is called a Bit, and eight of them grouped together make a Byte.

Think of binary like the odometer on a car that only has the digits 0 and 1 painted on its wheels. To count up, the rightmost wheel flips 0 → 1, and when it needs to go past 1 it rolls back to 0 and "carries" by nudging the next wheel left — exactly how 9 rolls over to 10 in everyday counting, just with fewer digits.

> [!tip] Why it matters
> - It's the native language of all digital hardware — understanding it demystifies how computers actually store data.
> - It's the foundation for related ideas like [[Hexadecimal]], [[Bitwise operation|bitwise operations]], and [[Two's complement]].
> - Many bugs (overflow, off-by-one in bit math, encoding errors) make sense only once you can read binary.

## Example
The binary number `1011` means:

```
1×8  +  0×4  +  1×2  +  1×1  =  11 (decimal)
```

Each place is a power of two; you add up the places that have a `1`. So `1011` in binary equals `11` in our everyday decimal numbers.

## Diagram
```mermaid
flowchart LR
    A["Place values: 8 4 2 1"] --> B["Binary digits: 1 0 1 1"]
    B --> C["Add the ON places: 8 + 2 + 1"]
    C --> D["Decimal result: 11"]
```

> [!warning] Common pitfalls
> - Reading binary left-to-right as if it were decimal — `10` in binary is **two**, not ten.
> - Forgetting place values double (powers of 2), not multiply by 10.
> - Confusing a Bit (one digit) with a Byte (eight digits).
> - Assuming more digits always means a bigger number across bases — `1000` binary is only 8.

## Review
- What two symbols make up a binary number?::Only `0` and `1`. #flashcard
- What is the place value of each binary digit?::A power of two — 1, 2, 4, 8, 16, … from right to left. #flashcard
- What does binary `101` equal in decimal?::5 (4 + 0 + 1). #flashcard

## Related concepts
- Bit — a single binary digit, the atom of all this.
- Byte — eight bits grouped together.
- [[Hexadecimal]] — a shorthand for writing long binary numbers compactly.
- [[Bitwise operation]] — operations that work directly on binary digits.
- [[Two's complement]] — how binary represents negative numbers.

> [!info]- Learn more
> - [Binary number — Wikipedia](https://en.wikipedia.org/wiki/Binary_number)
> - [Binary Number System — GeeksforGeeks](https://www.geeksforgeeks.org/maths/binary-number-system/)
> - [What Is Binary? Understanding How Computers Use Base 2 — MakeUseOf](https://www.makeuseof.com/tag/binary-technology-explained/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
