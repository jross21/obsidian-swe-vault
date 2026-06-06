---
title: "Convention"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Convention

> [!abstract] In a nutshell
> A convention is an agreed-upon way of doing things in code that isn't enforced by the language but is followed so everyone's work stays consistent and readable.

## What it is
A convention is a shared rule or habit that a team or community chooses to follow. Unlike the rules of a programming language (which the computer enforces), conventions are voluntary. The code would still run if you ignored them, but following them keeps a project tidy, predictable, and easy for others to read.

Conventions cover things like how you name variables (camelCase vs `snake_case`), how you indent, where files go, and how you write comments. When a whole team follows the same conventions, any member can open any file and instantly feel at home.

Think of conventions like the unwritten rules of driving in a parking lot: nothing physically stops you from parking diagonally across two spaces, but everyone agrees to park between the lines so the lot stays usable for all. Conventions are the "park between the lines" of coding.

> [!tip] Why it matters
> - **Readability** — consistent style means less mental effort to understand someone else's code.
> - **Teamwork** — shared conventions reduce arguments and make [[Code review]] smoother.
> - **Predictability** — when names and structure follow a pattern, you can guess where things are and what they do.
> - "Convention over configuration" — some [[Framework]]s rely on conventions so heavily that following them means you write almost no setup code.

## Example
```python
# Following Python (PEP 8) conventions:
MAX_RETRIES = 3              # constants in UPPER_CASE
def calculate_total(items):  # functions in snake_case
    return sum(items)

# Same code, ignoring conventions — runs fine but jarring to read:
maxretries=3
def CalculateTOTAL(I):return sum(I)
```
Both versions work identically; the first is far easier for a teammate to read and trust.

## Diagram
```mermaid
flowchart TD
    A[Team agrees on conventions] --> B[Everyone names and formats the same way]
    B --> C[Code looks consistent]
    C --> D[Easier to read, review, and maintain]
```

> [!warning] Common pitfalls
> - Confusing conventions (optional, agreed habits) with [[Syntax]] rules (mandatory, enforced by the language).
> - Mixing several conventions in one project, which is more confusing than picking one and sticking to it.
> - Treating conventions as moral law — they're tools for clarity, not absolute rules, and different languages have different norms.
> - Forgetting that [[Linter]]s and formatters can enforce many conventions automatically.

## Review
How does a convention differ from a language rule?::A language rule is enforced by the computer and required to run, while a convention is a voluntary, agreed habit for consistency. #flashcard
Why do teams follow conventions?::To keep code consistent, readable, and easy for everyone to maintain and review. #flashcard
What does "convention over configuration" mean?::A framework assumes sensible defaults based on conventions, so you write less setup code when you follow them. #flashcard

## Connections
prerequisite:: [[Syntax]]

## Related concepts
- [[Syntax]] — the mandatory rules of a language, in contrast to optional conventions
- camelCase — a common naming convention
- [[Linter]] — a tool that automatically checks adherence to conventions
- Style guide — a written document defining a project's conventions
- [[Code review]] — where teams catch convention violations

> [!info]- Learn more
> - [Coding conventions - Wikipedia](https://en.wikipedia.org/wiki/Code_conventions)
> - [Naming convention (programming) - Wikipedia](https://en.wikipedia.org/wiki/Naming_convention_(programming))
> - [Programming Naming Conventions Explained (freeCodeCamp)](https://www.freecodecamp.org/news/programming-naming-conventions-explained/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
