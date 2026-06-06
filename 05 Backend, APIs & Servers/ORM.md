---
title: "ORM (Object-Relational Mapping)"
aliases: ["Object-Relational Mapping", "ORM (Object-Relational Mapping)"]
tags: ["backend/tool", "type/concept", "topic/data"]
category: "Backend, APIs & Servers"
sub-category: "Tool"
status: new
level: intermediate
---

# ORM

> [!abstract] In a nutshell
> A layer that lets you work with a [[Database]] using your language's objects instead of raw [[SQL]].

## What it is
An ORM (Object-Relational Mapping) is a tool that translates between the world of your programming language and the world of a [[Database]]. In your code, you usually think in terms of objects — a `User` object with a name and email, for example. In a relational [[Database]], that same data lives as rows in a table. An ORM bridges those two worlds so you can save, load, and update data by calling normal methods on objects instead of writing [[SQL]] queries by hand.

So instead of writing a string like `SELECT * FROM users WHERE id = 5`, you might write `User.find(5)` and get back a ready-to-use object. The ORM quietly generates the [[SQL]], runs it, and turns the result back into objects for you.

Think of an ORM like a bilingual interpreter at a meeting. You speak one language (your app's objects), the [[Database]] speaks another (tables and [[SQL]]), and the interpreter translates faithfully in both directions so neither side has to learn the other's language.

> [!tip] Why it matters
> - Speeds up development — you write less boilerplate and stay in your language.
> - Reduces hand-written [[SQL]] errors and typos, since the ORM generates queries for you.
> - Makes code more portable: switching databases is easier when the ORM handles the dialect differences.

## Example
With the Django ORM (Python), fetching and creating records reads like plain code:

```python
# Read a user
user = User.objects.get(id=5)

# Create a new one
User.objects.create(name="Ada", email="ada@example.com")
```

No [[SQL]] in sight — Django writes it for you behind the scenes. Prisma and Hibernate do the same in their ecosystems.

## Diagram
```mermaid
flowchart LR
    Code[App code calls method] --> ORM[ORM layer]
    ORM -->|Generates SQL| DB[(Relational database)]
    DB -->|Returns rows| ORM
    ORM -->|Maps to objects| Code
```

> [!warning] Common pitfalls
> - The "N+1 query" trap: loading a list and then lazily fetching related data one item at a time, firing hundreds of tiny queries instead of one efficient [[Join]].
> - Treating the ORM as magic — for complex reports or performance tuning you still need to understand the [[SQL]] it generates.
> - Assuming the ORM always picks the fastest query; sometimes hand-written [[SQL]] is far better.

## Review
What does an ORM do?::It translates between your language's objects and a relational database so you can save, load, and update data by calling normal object methods instead of writing SQL by hand. #flashcard
What is the N+1 query problem?::Loading a list and then lazily fetching related data one item at a time, firing hundreds of tiny queries instead of one efficient join. #flashcard
Why shouldn't you treat an ORM as pure magic?::For complex reports or performance tuning you still need to understand the SQL it generates, since hand-written SQL is sometimes far better. #flashcard

> [!info]- Learn more
> - [Object-Relational Mapping (ORM) explained (AltexSoft)](https://www.altexsoft.com/blog/orm-object-relational-mapping/)
> - [What is the "N+1 Select Problem"? (Baeldung)](https://www.baeldung.com/cs/orm-n-plus-one-select-problem)

## Related concepts
- [[SQL]] — A declarative language for querying and managing data in relational databases.
- [[Database]] — An organized, persistent store of data that apps can query and update.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
