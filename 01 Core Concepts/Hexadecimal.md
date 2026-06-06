---
title: "Hexadecimal"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: beginner
---

# Hexadecimal

> [!abstract] In a nutshell
> A base-16 number system (0-9 then A-F) used as a compact, human-friendly way to write binary.

## What it is
Hexadecimal — "hex" for short — is a number system with sixteen symbols per digit instead of the usual ten. It uses `0` through `9` as normal, then keeps going with the letters `A`, `B`, `C`, `D`, `E`, `F` to stand for the values ten through fifteen. So `A` means 10, and `F` means 15.

The real point of hex is that it's a neat shorthand for [[Binary number|binary]]. One hex digit lines up *exactly* with four binary digits (a group of four bits is called a "nibble"). That means a full Byte — eight bits — fits into just two hex characters. Instead of squinting at `11111111`, you can write `FF`. Same value, far easier for humans to read and type without losing track.

Think of hex like packing a suitcase: binary is your clothes laid out flat and sprawling, while hex folds every four items into one tidy bundle. Nothing changes about what's inside — it's just compact enough to actually carry around. To avoid confusion with decimal, hex numbers usually wear a `0x` prefix, as in `0xFF`.

> [!tip] Why it matters
> - **Color codes** on the web use hex, e.g. `#FF0000` is pure red.
> - **Memory addresses** and low-level debugging output are shown in hex.
> - It's the most readable way to inspect raw bytes and binary data.
> - Many languages (C, Python, Java, JavaScript) accept `0x...` literals directly.

## Example
The hex value `0x2F` converts to binary and decimal like this:

```
0x2F  ->  2 = 0010 , F = 1111  ->  binary 0010 1111  ->  decimal 47
```

Each hex digit becomes a tidy 4-bit group, and the whole thing equals 47 in everyday numbers.

## Diagram
```mermaid
flowchart LR
    A["Byte: 8 bits"] --> B["Split into two nibbles of 4 bits"]
    B --> C["Left nibble = 1 hex digit"]
    B --> D["Right nibble = 1 hex digit"]
    C --> E["Two-character hex like FF"]
    D --> E
```

> [!warning] Common pitfalls
> - Reading `0xFF` as a decimal "255-ish guess" — always convert deliberately.
> - Forgetting `A`-`F` are digits (values 10-15), not text.
> - Mixing up the `0x` prefix with the digit zero followed by a letter.
> - Assuming hex is a different kind of number — it's the *same* value, just written differently.

## Review
- What are the sixteen hex digits?::`0`-`9` then `A`, `B`, `C`, `D`, `E`, `F`. #flashcard
- How many binary digits does one hex digit represent?::Exactly four (a nibble). #flashcard
- What does `0xFF` equal in decimal?::255. #flashcard

## Related concepts
- [[Binary number]] — what hex compactly represents.
- Byte — exactly two hex digits.
- Bit — four bits make one hex digit.
- [[Bitwise operation]] — often shown and reasoned about in hex.
- [[ASCII]] — character codes are commonly listed in hex.

> [!info]- Learn more
> - [Hexadecimal — Wikipedia](https://en.wikipedia.org/wiki/Hexadecimal)
> - [Hexadecimal Number System — GeeksforGeeks](https://www.geeksforgeeks.org/maths/hexadecimal-number-system/)
> - [Hexadecimal — SparkFun Learn](https://learn.sparkfun.com/tutorials/hexadecimal/all)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
