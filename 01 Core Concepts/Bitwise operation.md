---
title: "Bitwise operation"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: intermediate
---

# Bitwise operation

> [!abstract] In a nutshell
> An operation that manipulates the individual bits of a value, like AND, OR, XOR, and shifts.

## What it is
A bitwise operation works on a number one Bit at a time, instead of treating it as a single whole value. You line up two numbers in [[Binary number|binary]] and compare or combine them column by column, producing a new pattern of 0s and 1s. The processor does these directly in hardware, so they're extremely fast.

The four you meet most often are: **AND** (`&`) gives 1 only where *both* inputs are 1; **OR** (`|`) gives 1 where *at least one* is 1; **XOR** (`^`, exclusive-or) gives 1 only where the two bits *differ*; and **shifts** (`<<`, `>>`) slide all the bits left or right, which conveniently multiplies or divides by powers of two. There's also **NOT** (`~`), which flips every bit.

Picture a row of light switches. AND is "turn the light on only if both people flip their switch up." OR is "on if anyone flips up." XOR is "on only if exactly one person flipped up — if both do, they cancel out." Shifting is grabbing the whole row of switches and sliding everyone one seat to the left.

> [!tip] Why it matters
> - **Flags and permissions:** pack many true/false settings into one number and read them with AND.
> - **Speed:** `x << 1` doubles a number faster than multiplying in tight loops.
> - **Low-level work:** device drivers, graphics, network packets, and encryption lean on bit math.
> - **Clever tricks:** XOR can swap two values or find the one unpaired item in a list.

## Example
```python
a = 0b1100   # 12
b = 0b1010   # 10

a & b   # 0b1000 = 8   (1 only where BOTH are 1)
a | b   # 0b1110 = 14  (1 where EITHER is 1)
a ^ b   # 0b0110 = 6   (1 only where they DIFFER)
a << 1  # 0b11000 = 24 (shift left = multiply by 2)
```

Each result is computed bit-by-bit across the two binary patterns.

## Diagram
```mermaid
flowchart TD
    A["a = 1100"] --> AND
    B["b = 1010"] --> AND
    AND["AND: keep where BOTH are 1"] --> R1["1000"]
    A --> OR
    B --> OR
    OR["OR: keep where EITHER is 1"] --> R2["1110"]
    A --> XOR
    B --> XOR
    XOR["XOR: keep where they DIFFER"] --> R3["0110"]
```

> [!warning] Common pitfalls
> - Confusing bitwise `&`/`|` with logical `&&`/`||` — the first works on bits, the second on true/false.
> - Right-shifting signed negative numbers behaves differently across languages (arithmetic vs logical shift).
> - Operator precedence is sneaky; wrap bitwise expressions in parentheses.
> - Shifting by more than the bit-width is undefined or wraps in many languages.

## Review
- What does the AND operation produce for two bits?::1 only when both bits are 1, otherwise 0. #flashcard
- What is special about XOR?::It gives 1 only when the two bits differ. #flashcard
- What does shifting left by one position do to a number?::Multiplies it by 2. #flashcard

## Related concepts
- Bit — the unit each operation acts on.
- [[Binary number]] — the form values must be in for bit math.
- [[Hexadecimal]] — how bit patterns are usually displayed.
- [[Two's complement]] — affects how shifts treat negative numbers.
- Byte — operations often run across a full byte at a time.

> [!info]- Learn more
> - [Bitwise operation — Wikipedia](https://en.wikipedia.org/wiki/Bitwise_operation)
> - [Bitwise Operators in C — Programiz](https://www.programiz.com/c-programming/bitwise-operators)
> - [Bitwise and shift operators — Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/operators/bitwise-and-shift-operators)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
