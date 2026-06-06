---
title: "Enum"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: beginner
---

# Enum

> [!abstract] In a nutshell
> A type with a fixed, named set of possible values, like `Color = Red | Green | Blue`.

## What it is
Sometimes a value can only be one of a small, known list of options: a traffic light is red, yellow, or green; a card suit is hearts, diamonds, clubs, or spades. An **enum** (short for *enumeration*) is a data type that lists exactly those allowed values and gives each one a meaningful name.

Instead of using loose strings like `"red"` or magic numbers like `0`, `1`, `2` (which are easy to typo and hard to read), you define an enum once and refer to its named members everywhere. The compiler then ensures a variable of that enum type only ever holds one of the defined values, catching invalid options before the program runs.

Think of a vending machine with a fixed row of labeled buttons. You can press Cola, Water, or Juice, and that is it: there is no button for "purple" or "42." An enum is that row of buttons, defining the complete set of valid choices.

> [!tip] Why it matters
> - **Readability:** `Status.Active` is far clearer than a bare `1`.
> - **Safety:** the type system rejects values outside the allowed set.
> - **Maintainability:** add or rename an option in one place, and tools can flag everywhere that needs updating (such as a `switch` that forgot a case).

## Example
```typescript
enum Direction {
  North,
  East,
  South,
  West,
}

function move(d: Direction) {
  if (d === Direction.North) console.log("Going up");
  // ...
}

move(Direction.North);   // valid
// move("up");            // error: not a Direction
```
`Direction` can only ever be one of its four named members, so invalid inputs are rejected.

## Diagram
```mermaid
flowchart TD
    Enum["Enum: TrafficLight"] --> R[Red]
    Enum --> Y[Yellow]
    Enum --> G[Green]
```

> [!warning] Common pitfalls
> - Relying on the hidden underlying numbers; reordering members can silently change their integer values and break stored data.
> - Forgetting to handle a newly added enum value in every `switch` or `if` chain that uses it.
> - Using an enum for values that are actually open-ended (like country names that may grow); a lookup table may fit better.

## Review
What is an enum?::A type that defines a fixed set of named possible values. #flashcard
Why use an enum instead of plain numbers or strings?::It is more readable and the type system prevents invalid values. #flashcard
Give an everyday example of something enum-shaped.::Days of the week, compass directions, or traffic light colors. #flashcard

## Related concepts
- [[Data type]] — the broader category an enum belongs to
- Constant — each enum member behaves like a named constant
- Type safety — what enums help enforce
- Switch statement — commonly used to branch on enum values
- [[Struct]] — another way to model a custom type, grouping fields rather than choices

> [!info]- Learn more
> - [Enumerated type - Wikipedia](https://en.wikipedia.org/wiki/Enumerated_type)
> - [Enum Types (Oracle Java Tutorials)](https://docs.oracle.com/javase/tutorial/java/javaOO/enum.html)
> - [Enumeration types - C# (Microsoft Learn)](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/builtin-types/enum)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
