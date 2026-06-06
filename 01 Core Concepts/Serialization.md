---
title: "Serialization"
aliases: []
tags: ["core-concepts/concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Serialization

> [!abstract] In a nutshell
> Converting in-memory data into a format that can be saved or sent (and back again = deserialization).

## What it is
Inside a running program, data lives as objects and structures arranged in memory in a way only that program understands. Serialization is the act of flattening that data into a tidy, portable format — usually plain text or bytes — that can be written to a file or sent across a network. Turning it back into live objects on the other side is called deserialization.

Imagine flat-pack furniture. A finished chair is bulky and awkward to ship, so the factory disassembles it into flat numbered pieces that fit in a box. You receive the box, follow the instructions, and rebuild the chair. Serialization is the disassembly-and-pack step; deserialization is reassembling it at the other end.

The serialized form is just data sitting still — it isn't "running" anything. It only becomes useful objects again once a program reads it back in.

> [!tip] Why it matters
> - You can't save an in-memory object directly to disk or send it over a wire — it has to be serialized first.
> - It's how programs written in different languages exchange data: both sides agree on a shared format like [[JSON]].
> - It underpins nearly every [[API]] call and every write to a [[Database]] or file.

## Example
```python
import json

user = {"name": "Ada", "age": 36}          # in-memory data
text = json.dumps(user)                     # serialize -> '{"name": "Ada", "age": 36}'
back = json.loads(text)                      # deserialize -> dict again
```
`json.dumps` turns the object into a JSON string you can save or send; `json.loads` rebuilds it.

> [!warning] Common pitfalls
> - Assuming everything can be serialized — things like open files, network connections, or functions usually can't.
> - Forgetting that both sides must agree on the same format and structure, or deserialization fails.
> - Trusting serialized data from untrusted sources; some formats can run code on deserialization, which is a security risk.

## Review
What is serialization, and what is its reverse called?::Serialization flattens in-memory data into a portable format (text or bytes) for storage or transmission; the reverse, rebuilding live objects, is deserialization. #flashcard
Why must both sides of a data exchange agree on a format?::If the formats or structures don't match, deserialization fails — which is why shared formats like JSON are used between different languages. #flashcard
What is a security risk of deserializing untrusted data?::Some formats can execute code during deserialization, so trusting serialized data from untrusted sources is dangerous. #flashcard

> [!info]- Learn more
> - [What Are Serialization and Deserialization in Programming? (Baeldung)](https://www.baeldung.com/cs/serialization-deserialization)
> - [Serialization (Microsoft Learn)](https://learn.microsoft.com/en-us/dotnet/standard/serialization/)

## Related concepts
- [[JSON]] — A lightweight, human-readable text format for structured data.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Database]] — An organized, persistent store of data that apps can query and update.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
