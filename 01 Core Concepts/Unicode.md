---
title: "Unicode"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: beginner
---

# Unicode

> [!abstract] In a nutshell
> A universal standard that assigns a unique number to every character in every writing system, plus emoji.

## What it is
Unicode is a giant, shared catalog that gives every character a unique number — no matter the language. Where [[ASCII]] could only handle English, Unicode aims to include them all: Latin, Greek, Cyrillic, Arabic, Chinese, Japanese, Korean, historical scripts, mathematical symbols, and yes, emoji too.

Each character's number is called a **code point**, written like `U+0041` (that's capital A). The space reserved is huge — over a million possible code points — and current versions already assign hundreds of thousands of characters. Importantly, Unicode just decides *which number means which character*; it leaves *how to store that number as bytes* to encodings like [[UTF-8]] and UTF-16.

Think of Unicode as an international phonebook for every symbol humanity writes. ASCII was the local English directory; Unicode is the worldwide edition that kept all of ASCII's existing entries (its first 128 code points match ASCII exactly) and then added everyone else. That backwards compatibility is why old English text still works perfectly in this new universal system.

> [!tip] Why it matters
> - It lets one document mix English, emoji, math, and any language without breaking.
> - It ended the chaos of incompatible regional character sets ("mojibake" garbled text).
> - It's the foundation modern software, the web, and operating systems all build on.
> - Understanding code points vs. encoding prevents a whole class of text bugs.

## Example
```python
ord('A')    # 65       -> U+0041
ord('é')    # 233      -> U+00E9
ord('世')   # 19990    -> U+4E16
ord('😀')   # 128512   -> U+1F600 (an emoji)
```

Every character — letter, accented letter, ideograph, or emoji — has its own unique Unicode number.

## Diagram
```mermaid
flowchart TD
    A["A character like 世"] --> B["Unicode code point U+4E16"]
    B --> C["An encoding such as UTF-8"]
    C --> D["Actual bytes stored or sent"]
    D --> E["Decoded back to 世"]
```

> [!warning] Common pitfalls
> - Confusing a **code point** (the abstract number) with the **bytes** an encoding produces.
> - Assuming one character equals one byte — many Unicode characters need several.
> - Counting "characters" naively when emoji and accents can span multiple code points.
> - Forgetting that the *encoding* (like [[UTF-8]]) must be declared, or text garbles.

## Review
- What does Unicode assign to each character?::A unique number called a code point. #flashcard
- How is the letter A written as a Unicode code point?::U+0041. #flashcard
- Does Unicode define how characters are stored as bytes?::No — that's the job of encodings like UTF-8 and UTF-16. #flashcard

## Related concepts
- [[ASCII]] — the earlier, English-only standard Unicode extends.
- [[UTF-8]] — the most common way to encode Unicode as bytes.
- Byte — the unit encodings turn code points into.
- Bit — the building block beneath every byte.
- [[Hexadecimal]] — code points are written in hex (U+XXXX).

> [!info]- Learn more
> - [Unicode — Wikipedia](https://en.wikipedia.org/wiki/Unicode)
> - [Code point — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Glossary/Code_point)
> - [Unicode HOWTO — Python documentation](https://docs.python.org/3/howto/unicode.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
