---
title: "Schema evolution"
aliases: []
tags: ["databases/data-engineering", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Data engineering"
status: new
level: intermediate
---

# Schema evolution

> [!abstract] In a nutshell
> Changing a data schema over time without breaking systems that read older or newer data.

## What it is
A schema is the agreed-upon shape of your data: which fields exist, what types they are, and which are required. As software grows, that shape needs to change. You add new fields, drop unused ones, or adjust types. Schema evolution is the practice of making those changes safely, so programs written against the old shape and programs written against the new shape can both keep working.

The two key ideas are backward and forward compatibility. **Backward compatible** means new code can still read old data. **Forward compatible** means old code can still read new data. The safest changes, like adding a new field that has a default value, satisfy both, so nothing breaks during a gradual rollout.

Think of it like editing a form that thousands of people have already filled out and that new people keep filling out. If you add an optional question with a sensible default, old submissions still make sense and new readers cope fine. But if you suddenly make a brand-new question required, every old submission becomes invalid, that is a breaking change.

> [!tip] Why it matters
> - **Systems rarely upgrade all at once:** Producers and consumers (for example around [[Apache Kafka]]) deploy at different times, so both versions must coexist.
> - **Prevents outages:** A careless type change can crash every consumer reading a topic or table.
> - **Enables long data lifespans:** Stored data outlives the code that wrote it, so readers must tolerate old formats.
> - **Tooling enforces it:** A schema registry can reject incompatible changes before they ship.

## Example
In Avro, adding a field with a default keeps things compatible, while removing a default or changing a type breaks it:

```json
{
  "type": "record",
  "name": "User",
  "fields": [
    { "name": "id", "type": "long" },
    { "name": "email", "type": "string" },
    { "name": "phone", "type": "string", "default": "" }
  ]
}
```

The new `phone` field is safe because it has a default, so older records without a phone still deserialize cleanly. Type widening like `int -> long -> float -> double` is also allowed.

## Diagram
```mermaid
flowchart LR
    A[Old schema v1] --> B[Schema registry check]
    C[Proposed schema v2] --> B
    B -->|Compatible| D[Accept and deploy]
    B -->|Breaking change| E[Reject]
```

> [!warning] Common pitfalls
> - **Adding required fields without defaults:** Instantly breaks backward compatibility because old data lacks the field.
> - **Changing a field's type:** Switching a string to an integer (or similar) usually breaks readers.
> - **Removing fields others still use:** A consumer expecting that field will fail.
> - **Skipping a registry:** Without automated compatibility checks, breaking changes slip into production unnoticed.

## Review
What is backward compatibility in schema evolution::New code or schema can still correctly read data written with an older schema. #flashcard
What is a safe schema change that does not break consumers::Adding a new field with a default value, so old data and old readers both still work. #flashcard
Which common changes break compatibility::Adding required fields without defaults, changing a field's type, or removing fields that consumers rely on. #flashcard

## Related concepts
- Database schema — the structure that schema evolution changes over time.
- [[Apache Kafka]] — a system where producer and consumer schemas must evolve compatibly.
- [[Data lakehouse]] — lakehouse table formats support evolving schemas safely.
- Database migration — the controlled process of applying schema changes.
- Backward compatibility — the broader principle of not breaking existing users.

> [!info]- Learn more
> - [Schema Evolution & Compatibility Types — Confluent Documentation](https://docs.confluent.io/platform/current/schema-registry/fundamentals/schema-evolution.html)
> - [Avro Schema Evolution Demystified: Backward and Forward Compatibility Explained](https://laso-coder.medium.com/avro-schema-evolution-demystified-backward-and-forward-compatibility-explained-561beeaadc6b)
> - [Avro Schema Evolution: Compatibility Guide — Conduktor](https://www.conduktor.io/blog/schema-evolution-avro-compatibility-guide)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
