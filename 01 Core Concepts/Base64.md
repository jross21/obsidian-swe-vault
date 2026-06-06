---
title: "Base64"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Base64

> [!abstract] In a nutshell
> Base64 is a way to represent any binary data as plain text using only 64 safe, printable characters so it can travel through channels that only accept text.

## What it is
Computers store things like images, files, and encryption keys as raw bytes — sequences of 0s and 1s. Many systems, though, only handle plain text safely: email bodies, JSON fields, URLs, HTML attributes. Base64 bridges that gap by rewriting binary data using just 64 characters: A–Z, a–z, 0–9, plus `+` and `/`.

The trick is mechanical. Base64 takes every 3 bytes (24 bits), splits them into four 6-bit groups, and maps each group to one of the 64 characters. Because 3 bytes become 4 characters, Base64 output is always about 33% larger than the original.

Imagine you need to mail a sculpture but the post office only accepts flat envelopes. You photograph it from every angle, send the photos, and the receiver rebuilds a description from them. Base64 is that flattening: it turns "shaped" binary into something a text-only channel can carry, and the other side can reverse it perfectly.

> [!tip] Why it matters
> - Lets you embed images directly inside HTML or CSS (data URIs) without a separate file request.
> - Carries binary attachments through email, which was designed for text only.
> - Encodes credentials and tokens (for example in HTTP Basic Auth headers) so they survive text-based transport.

## Example
```python
import base64

data = b"Hello!"
encoded = base64.b64encode(data)
print(encoded)            # b'SGVsbG8h'

decoded = base64.b64decode(encoded)
print(decoded)            # b'Hello!'
```
The bytes `Hello!` become the text `SGVsbG8h`, which can be safely pasted anywhere text is allowed, then decoded back to the original.

## Diagram
```mermaid
flowchart LR
    A[3 bytes of binary] --> B[Split into four 6-bit groups]
    B --> C[Map each group to a Base64 character]
    C --> D[4 text characters]
```

> [!warning] Common pitfalls
> - Treating Base64 as encryption — it is not. Anyone can decode it instantly; it hides nothing.
> - Forgetting the ~33% size increase, which can bloat payloads when encoding large files.
> - Using standard Base64 inside URLs, where `+` and `/` cause trouble; URL-safe Base64 swaps them for `-` and `_`.

## Review
What does Base64 do?::Represents binary data as plain text using 64 safe printable characters. #flashcard
Is Base64 a form of encryption?::No — it is encoding only, and anyone can decode it. #flashcard
How much bigger is Base64 output than the original data?::About 33% larger, since 3 bytes become 4 characters. #flashcard

## Related concepts
- Encoding — the broader idea of representing data in a different format.
- [[Encryption]] — what Base64 is often mistaken for but is not.
- Bytes — the raw binary units Base64 converts to text.
- [[JSON]] — a text format where Base64 is often used to embed binary values.

> [!info]- Learn more
> - [Base64 - Wikipedia](https://en.wikipedia.org/wiki/Base64)
> - [What is base64 Encoding and Why is it Necessary?](https://www.freecodecamp.org/news/what-is-base64-encoding/)
> - [Base64 Encoding: What Is It? How Does It Work?](https://builtin.com/software-engineering-perspectives/base64-encoding)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
