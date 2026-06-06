---
title: "UTF-8"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: intermediate
---

# UTF-8

> [!abstract] In a nutshell
> The dominant way to encode Unicode text as bytes, using 1-4 bytes per character and staying compatible with ASCII.

## What it is
[[Unicode]] hands every character a number (a code point), but it doesn't say how to store that number as actual bytes. UTF-8 is the rule for doing exactly that — and it's the one the modern web overwhelmingly uses. It's a **variable-length** encoding: common characters take fewer bytes, rare ones take more.

Specifically, UTF-8 uses **1 to 4 bytes** per character. The original [[ASCII]] characters (English letters, digits, basic punctuation) fit in a single byte — and crucially, that byte is *identical* to the old ASCII byte. So any plain-English file is automatically valid UTF-8. Accented letters and Greek take 2 bytes, most Chinese/Japanese/Korean take 3, and emoji and rare symbols take 4.

Imagine packing for a trip with the rule "use the smallest bag that fits." A toothbrush gets a tiny pouch; a winter coat gets a big suitcase. UTF-8 does the same with characters — it never wastes space on simple text, but it can still carry the heaviest, most exotic symbol when needed. That blend of compactness and universal reach is why it won.

> [!tip] Why it matters
> - It's the **default encoding of the web** — over 98% of pages use it.
> - Backwards-compatible with [[ASCII]], so legacy English text "just works."
> - Space-efficient: English text stays small, unlike fixed 4-byte encodings.
> - Declaring the wrong encoding is a classic source of garbled "mojibake" text.

## Example
```
Character   Code point   UTF-8 bytes (hex)
A           U+0041       41              (1 byte, same as ASCII)
é           U+00E9       C3 A9           (2 bytes)
世          U+4E16       E4 B8 96        (3 bytes)
😀          U+1F600      F0 9F 98 80     (4 bytes)
```

The simpler and more common the character, the fewer bytes UTF-8 spends on it.

## Diagram
```mermaid
flowchart TD
    A["Unicode code point"] --> B{"How big is the value?"}
    B -->|"U+0000 to U+007F"| C["1 byte (ASCII)"]
    B -->|"U+0080 to U+07FF"| D["2 bytes"]
    B -->|"U+0800 to U+FFFF"| E["3 bytes"]
    B -->|"U+10000 and up"| F["4 bytes"]
```

> [!warning] Common pitfalls
> - Assuming one character equals one byte — only ASCII characters do.
> - Counting string length by bytes when you mean characters (or vice versa).
> - Slicing a string mid-character splits a multi-byte sequence and corrupts it.
> - Saving a file as UTF-8 but telling readers it's a different encoding (causes mojibake).

## Review
- How many bytes can a single UTF-8 character use?::Between 1 and 4. #flashcard
- Why is UTF-8 compatible with ASCII?::ASCII characters encode to a single, identical byte in UTF-8. #flashcard
- What does UTF-8 actually do?::It encodes Unicode code points into sequences of bytes. #flashcard

## Related concepts
- [[Unicode]] — the standard UTF-8 encodes.
- [[ASCII]] — the subset UTF-8 stays byte-compatible with.
- Byte — the unit UTF-8 produces, 1 to 4 per character.
- Bit — the leading bits of each byte signal sequence length.
- [[Hexadecimal]] — UTF-8 byte sequences are usually shown in hex.

> [!info]- Learn more
> - [UTF-8 — Wikipedia](https://en.wikipedia.org/wiki/UTF-8)
> - [What is UTF-8 encoding? — HubSpot](https://blog.hubspot.com/website/what-is-utf-8)
> - [Unicode HOWTO — Python documentation](https://docs.python.org/3/howto/unicode.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
