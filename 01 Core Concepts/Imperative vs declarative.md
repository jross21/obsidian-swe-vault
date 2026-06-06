---
title: "Imperative vs declarative"
aliases: ["Declarative"]
tags: ["core-concepts/paradigms", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Paradigms"
status: new
level: intermediate
---

# Imperative vs declarative

> [!abstract] In a nutshell
> Imperative code spells out HOW to do something step by step; declarative code states WHAT result you want and lets the system figure out how.

## What it is
There are two broad styles for telling a computer to do something. Imperative code is a list of precise instructions: do this, then this, then check that, then repeat. You micromanage every step. Declarative code instead describes the end goal and trusts the underlying system to work out the steps. You say what you want, not how to get it.

Both can accomplish the same task. The difference is who handles the details. Imperative gives you fine control but more to write and read. Declarative is usually shorter and easier to follow, because it focuses on intent rather than mechanics. This idea sits behind a lot of popular tools — [[SQL]], React, and HTML are all declarative.

Think of getting a cake. The imperative way is a full recipe: preheat the oven, mix the flour and sugar, beat the eggs, bake 30 minutes. The declarative way is walking into a bakery and saying "I'd like a chocolate cake." You stated the result; someone else handled the steps.

> [!tip] Why it matters
> - Declarative code is often shorter and easier to read because it expresses intent, not mechanics.
> - It's the key idea behind [[SQL]], React, and HTML, so recognizing it helps you understand many tools.
> - Imperative gives you more direct control, which you sometimes need for fine-grained logic.

## Example
```sql
-- Declarative: state WHAT you want
SELECT name FROM users WHERE age > 18;
```
```python
# Imperative: spell out HOW to get it
adults = []
for user in users:
    if user.age > 18:
        adults.append(user.name)
```
Both find adult users' names; the SQL just describes the result and lets the database do the work.

> [!warning] Common pitfalls
> - Treating "declarative" as automatically better — imperative is clearer when you need exact step control.
> - Assuming declarative code has no steps; it does, they're just hidden and handled for you.
> - Mixing the two styles messily in one place, making the code harder to follow.

## Review
What is the core difference between imperative and declarative code?::Imperative spells out HOW step by step; declarative states WHAT result you want and lets the system figure out how. #flashcard
Why is declarative code often shorter and easier to read?::It expresses intent rather than mechanics, hiding the steps and letting the underlying system handle them. #flashcard
When is imperative code the better choice?::When you need fine-grained, exact control over each step rather than delegating the details. #flashcard

> [!info]- Learn more
> - [Difference Between Imperative and Declarative Programming — GeeksforGeeks](https://www.geeksforgeeks.org/theory-of-computation/difference-between-imperative-and-declarative-programming/)
> - [Declarative vs imperative programming: 5 key differences — Educative](https://www.educative.io/blog/declarative-vs-imperative-programming)

## Connections
prerequisite:: [[Functional programming]]

## Related concepts
- [[Functional programming]] — Building software from pure functions that avoid changing shared state.
- [[SQL]] — A declarative language for querying and managing data in relational databases.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
