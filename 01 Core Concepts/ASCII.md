---
title: "ASCII"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: beginner
---

# ASCII

> [!abstract] In a nutshell
> An early standard that maps English letters, digits, and symbols to numbers 0-127.

## What it is
ASCII (the American Standard Code for Information Interchange) is a lookup table that gives every basic English character a number. Computers can only store numbers, so to store text they need an agreed-upon code that says "65 means capital A, 97 means lowercase a, 48 means the digit 0." ASCII is that agreement, first published back in 1963.

It covers 128 codes (0 to 127), which fit neatly in 7 bits. Of these, 95 are *printable* characters — letters, digits, punctuation, and space — and the other 33 are *control codes*, invisible instructions left over from old teletype machines, like newline and tab.

Think of ASCII as a tiny, universal phonebook for characters: everyone agrees that to "call" the letter A you dial 65. Because both the sender and receiver use the same phonebook, text typed on one machine shows up correctly on another. ASCII was so foundational that the modern [[Unicode]] standard kept its first 128 numbers identical, so ASCII still lives on inside today's text.

> [!tip] Why it matters
> - It's the historical bedrock of how text became data.
> - The first 128 [[Unicode]] code points *are* ASCII, so it underpins [[UTF-8]] too.
> - Knowing the ranges (e.g. digits start at 48, `A` at 65, `a` at 97) helps with string and character math.
> - Plain text files, protocols, and config formats still assume ASCII-compatible bytes.

## Example
```python
ord('A')   # 65   -> character to its ASCII number
chr(97)    # 'a'  -> number back to its character
ord('0')   # 48   -> the digit zero, not the value zero
```

`ord` looks a character up in the ASCII table; `chr` does the reverse.

## Diagram
```mermaid
flowchart LR
    A["Character 'A'"] --> B["ASCII lookup table"]
    B --> C["Number 65"]
    C --> D["Stored as bits 1000001"]
    D --> E["Read back -> 'A'"]
```

> [!warning] Common pitfalls
> - Assuming ASCII covers accented or non-English letters — it does not; that's [[Unicode]]'s job.
> - Confusing the digit character `'0'` (code 48) with the number `0`.
> - Forgetting control codes exist and can sneak into "plain" text.
> - Treating "extended ASCII" (codes 128-255) as standard — those vary by system.

## Review
- How many characters does standard ASCII define?::128 (codes 0 through 127). #flashcard
- What is the ASCII code for capital `A`?::65. #flashcard
- How does ASCII relate to Unicode?::Unicode's first 128 code points are identical to ASCII. #flashcard

## Related concepts
- [[Unicode]] — the modern superset that extends ASCII to every language.
- [[UTF-8]] — encodes Unicode while staying ASCII-compatible.
- Bit — ASCII needs only 7 of them per character.
- Byte — each ASCII character fits in one byte.
- [[Hexadecimal]] — ASCII tables often list codes in hex.

> [!info]- Learn more
> - [ASCII — Wikipedia](https://en.wikipedia.org/wiki/ASCII)
> - [ASCII Character Encoding — GeeksforGeeks](https://www.geeksforgeeks.org/computer-organization-architecture/what-is-ascii-a-complete-guide-to-generating-ascii-code/)
> - [ASCII table of codes, characters and symbols](https://www.ascii-code.com/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
