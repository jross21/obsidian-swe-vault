---
title: "JSON"
aliases: []
tags: ["backend/data-format", "type/concept", "topic/data"]
category: "Backend, APIs & Servers"
sub-category: "Data format"
status: new
level: intermediate
---

# JSON

> [!abstract] In a nutshell
> A lightweight, human-readable text format for structured data.

## What it is
JSON (JavaScript Object Notation) is a simple text format for writing down structured data so programs can share it. It uses curly braces for objects, square brackets for lists, and key-value pairs to describe things — and it's plain enough that a person can read it too. Despite the name, JSON is used by nearly every programming language, not just JavaScript.

Think of it like a clearly labeled shipping form. Each field has a name and a value ("name: Sam", "quantity: 3"), so whoever opens the package knows exactly what's inside. Because the layout is standard, the sender and receiver don't need to negotiate a custom format every time — they just fill in and read the same kind of form.

JSON is the default way data travels between apps and APIs. When a [[Client]] asks a [[REST API]] for some data, the [[Server]] almost always answers in JSON. Turning in-memory data into JSON text (and back) is a form of [[Serialization]].

> [!tip] Why it matters
> - It's the default format for sending data between apps and APIs, so you'll see it everywhere.
> - It's human-readable, which makes debugging and reading API responses much easier.
> - Nearly every language has built-in tools to read and write it, so it works across systems.

## Example
A small JSON object describing a user:

```json
{ "id": 1, "name": "Sam", "active": true }
```

Keys (`"name"`) are always quoted strings; values can be text, numbers, true/false, lists, or nested objects.

> [!warning] Common pitfalls
> - Forgetting that keys and string values must use double quotes — single quotes are invalid JSON.
> - Leaving a trailing comma after the last item, which breaks strict JSON parsers.
> - Confusing JSON (a text format) with a JavaScript object (a thing in memory); converting between them is [[Serialization]].
> - Assuming JSON can store everything — it has no built-in type for dates or comments, so those need workarounds.

## Review
Why is JSON used by nearly every programming language despite its JavaScript origins?::Because it is a simple, language-independent text format that almost every language has built-in tools to read and write. #flashcard
In JSON, what punctuation must surround keys and string values, and why does it matter?::Double quotes — single quotes are invalid JSON and will break strict parsers. #flashcard
What is the relationship between JSON and serialization?::Turning in-memory data into JSON text (and parsing it back) is a form of serialization/deserialization. #flashcard

> [!info]- Learn more
> - [Working with JSON - MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/JSON)
> - [JSON - Wikipedia](https://en.wikipedia.org/wiki/JSON)
> - [RFC 8259: The JSON Data Interchange Format](https://www.rfc-editor.org/rfc/rfc8259)

## Related concepts
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Serialization]] — Converting in-memory data into a format that can be saved or sent (and back again = deserialization).
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
