---
title: "Endianness"
aliases: []
tags: ["core-concepts/number-systems-and-encoding", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Number systems & encoding"
status: new
level: advanced
---

# Endianness

> [!abstract] In a nutshell
> The order in which a computer stores the bytes of a multi-byte value (big-endian vs little-endian).

## What it is
A number too big to fit in a single Byte gets split across several bytes. Endianness is simply the rule for *which order those bytes go in* when stored in memory or sent over a network. There are two camps.

**Big-endian** stores the "biggest" (most significant) byte first, at the lowest address — the same left-to-right order we write numbers in English. **Little-endian** stores the "smallest" (least significant) byte first. Both store the *same value*; they just arrange the pieces in opposite order. Most everyday processors (x86, most ARM) are little-endian, while network protocols traditionally use big-endian, called "network byte order."

Think of writing the date. Some people write `2026-06-05` (year first, big chunks first — big-endian); others write `05-06-2026` (day first, smallest unit first — little-endian). The date is identical; only the ordering convention differs. Trouble starts only when a big-endian writer hands their note to a little-endian reader who interprets the pieces in the wrong order.

> [!tip] Why it matters
> - **Cross-machine data** (files, network packets) must agree on byte order or numbers garble.
> - **Network code** must convert to/from "network byte order" (big-endian) explicitly.
> - **Binary file formats** specify an endianness you must honor when reading them.
> - It's a sneaky source of bugs that only appear when data moves between systems.

## Example
The 2-byte value `0x4F52` is stored differently:

```
Value: 0x4F52  (4F is the high byte, 52 is the low byte)

Big-endian memory:    [ 4F ][ 52 ]   (high byte first)
Little-endian memory: [ 52 ][ 4F ]   (low byte first)
```

Same number, opposite byte arrangement — read it with the wrong assumption and you get `0x524F` instead.

## Diagram
```mermaid
flowchart TD
    V["Value 0x4F52"] --> BE["Big-endian"]
    V --> LE["Little-endian"]
    BE --> BE1["Address 0: 4F"]
    BE --> BE2["Address 1: 52"]
    LE --> LE1["Address 0: 52"]
    LE --> LE2["Address 1: 4F"]
```

> [!warning] Common pitfalls
> - Assuming every machine uses the same order — they don't; x86 is little-endian.
> - Reading network data without converting from big-endian network order.
> - Hard-coding byte order in a file format instead of documenting it.
> - Forgetting endianness only affects multi-byte values, not single bytes or text bytes individually.

## Review
- What does big-endian store first?::The most significant (highest-value) byte, at the lowest address. #flashcard
- Which endianness do most desktop CPUs use?::Little-endian (x86 and most ARM). #flashcard
- What is "network byte order"?::Big-endian, the convention used by internet protocols. #flashcard

## Related concepts
- Byte — the unit whose ordering endianness governs.
- Bit — bytes are made of these, but endianness is about byte order.
- [[Hexadecimal]] — byte layouts are almost always shown in hex.
- [[Binary number]] — the underlying form of the stored value.
- [[Two's complement]] — how the signed value inside those bytes is encoded.

> [!info]- Learn more
> - [Endianness — Wikipedia](https://en.wikipedia.org/wiki/Endianness)
> - [Understanding Big and Little Endian Byte Order — BetterExplained](https://betterexplained.com/articles/understanding-big-and-little-endian-byte-order/)
> - [What is Endianness? — freeCodeCamp](https://www.freecodecamp.org/news/what-is-endianness-big-endian-vs-little-endian/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
