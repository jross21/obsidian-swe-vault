---
title: "Encryption vs encoding vs hashing"
aliases: ["Encryption"]
tags: ["core-concepts/concepts", "type/concept", "topic/security"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Encryption vs encoding vs hashing

> [!abstract] In a nutshell
> Encryption hides data reversibly with a key; encoding reformats data (not secret); hashing is one-way.

## What it is
These three operations all scramble data into something unreadable-looking, which is exactly why people mix them up. But they exist for completely different reasons.

- **Encoding** changes data's *format* so it can travel or be stored safely — it's not about secrecy at all. Anyone can decode it.
- **Encryption** *hides* data so only someone with the right key can read it. It's reversible, but only with the key.
- **Hashing** turns data into a fixed fingerprint and is one-way — you can't get the original back.

A handy analogy: encoding is translating a letter into Morse code (anyone with the chart can read it back); encryption is locking that letter in a safe (you need the key); and hashing is shredding the letter into a unique confetti pattern (you can compare two shreddings, but you can never reassemble the letter).

The key question to ask is *what's the goal* — portability, secrecy, or verification?

> [!tip] Why it matters
> - Mixing these up causes serious [[Security]] mistakes — the most common being treating encoding as if it provided protection.
> - Choosing the right tool is essential: secrets need [[encryption]], passwords need [[Hashing|hashing]], and data formats need encoding.
> - It's a frequent interview and code-review topic precisely because the consequences of confusing them are severe.

## Example
[[Base64]] is **encoding**, not security. This looks scrambled but offers zero protection:
```
"password123"  ->  cGFzc3dvcmQxMjM=   (Base64 — anyone can reverse it instantly)
```
Anyone can paste that into a decoder and read the original. To actually protect a secret you'd encrypt it; to safely store a password you'd hash it.

## Diagram
```mermaid
flowchart TB
    Data[Original data] --> Enc[Encoding<br/>change format]
    Data --> Cry[Encryption<br/>hide with key]
    Data --> Hash[Hashing<br/>one way fingerprint]
    Enc --> EncBack[Anyone can decode]
    Cry --> CryBack[Decrypt only with key]
    Hash --> NoBack[Cannot reverse]
```

> [!warning] Common pitfalls
> - **The big one:** assuming Base64 (or any encoding) keeps data secret. It does not — it's trivially reversible.
> - Encrypting passwords instead of hashing them. If the key leaks, every password is exposed.
> - Believing hashing is "encryption you can't decrypt." It's a different category entirely, with no key involved.

## Review
What is the goal of each: encoding, encryption, and hashing?::Encoding changes format for portability (not secret), encryption hides data reversibly with a key, and hashing produces a one-way fingerprint for verification. #flashcard
Why is treating Base64 as security a mistake?::Base64 is encoding, not encryption — it offers zero protection and anyone can reverse it instantly. #flashcard
Why should passwords be hashed rather than encrypted?::Hashing is one-way with no key, so even a database leak doesn't expose the originals; if an encryption key leaks, every password is exposed. #flashcard

> [!info]- Learn more
> - [Encryption vs Encoding vs Hashing (GeeksforGeeks)](https://www.geeksforgeeks.org/dsa/encryption-encoding-hashing/)
> - [Hashing vs. Encryption vs. Encoding vs. Obfuscation (Codecademy)](https://www.codecademy.com/article/hashing-encryption-encoding-obfuscation)

## Related concepts
- [[Hashing]] — Turning data into a fixed-size fingerprint via a one-way function.
- [[Security]]
- [[Base64]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
