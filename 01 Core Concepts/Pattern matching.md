---
title: "Pattern matching"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept", "topic/architecture"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: intermediate
---

# Pattern matching

> [!abstract] In a nutshell
> A language feature for branching on the shape or contents of data, more powerful than a basic switch.

## What it is
Pattern matching lets you inspect a value and run different code depending on what that value *looks like* — not just what it equals, but its structure. It does two things at once: it checks whether the value fits a "shape" you describe, and if it does, it pulls out the interesting pieces and hands them to you as named variables.

Compared to a plain Switch statement, which usually only compares against fixed constants, pattern matching can peek inside lists, objects, and nested data, then destructure them in one move. This turns piles of nested `if` checks into one tidy, readable block.

Think of a mail-sorting machine that reads each envelope. It doesn't just ask "is this exactly address X?" — it asks "is this a postcard, a parcel, or a letter?" and, depending on the answer, immediately grabs the relevant details (weight, zone, stamp) and routes it. That combination of "what kind is it?" plus "give me its parts" is exactly what pattern matching does.

> [!tip] Why it matters
> - Replaces deeply nested conditionals with clear, declarative branches.
> - Safely deconstructs complex data (tuples, records, enums) without manual indexing.
> - Many compilers warn you if you forget a case — so you handle every possibility.
> - Pairs naturally with Algebraic data type and [[Enum]] for modeling data precisely.

## Example
```python
# Python's match statement (3.10+)
def describe(point):
    match point:
        case (0, 0):
            return "origin"
        case (0, y):
            return f"on the y-axis at {y}"
        case (x, 0):
            return f"on the x-axis at {x}"
        case (x, y):
            return f"somewhere at {x}, {y}"

print(describe((0, 5)))   # "on the y-axis at 5"
```
Each `case` both tests the shape of `point` and binds matched parts (`x`, `y`) for use on that branch.

## Diagram
```mermaid
flowchart TD
    A[Value to match] --> B{Matches pattern 1?}
    B -- yes --> C[Bind variables, run branch 1]
    B -- no --> D{Matches pattern 2?}
    D -- yes --> E[Bind variables, run branch 2]
    D -- no --> F[Fallback / wildcard branch]
```

> [!warning] Common pitfalls
> - Forgetting a catch-all case, so some inputs silently fall through (some languages error at compile time, others don't).
> - Putting a broad pattern before a specific one — the broad one wins and the specific branch never runs.
> - Confusing a binding name with a constant; in many languages `case x:` *captures* into `x` rather than comparing to an existing `x`.
> - Assuming every language's `switch` is true pattern matching — basic switches only compare constants.

## Review
What two jobs does pattern matching do at once?::It tests whether a value matches a shape and, if so, binds the matched parts to variables. #flashcard
How does pattern matching differ from a basic switch?::A basic switch compares against fixed constants, while pattern matching inspects structure and destructures nested data. #flashcard

## Related concepts
- Switch statement — the simpler constant-comparison ancestor of pattern matching.
- Algebraic data type — data modeling that pattern matching destructures cleanly.
- [[Enum]] — fixed sets of variants often matched case-by-case.
- Destructuring — pulling values out of structures, a core part of matching.
- Conditional statement — the nested `if` chains pattern matching replaces.

> [!info]- Learn more
> - [Pattern matching - Wikipedia](https://en.wikipedia.org/wiki/Pattern_matching)
> - [Pattern matching overview - C# | Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/fundamentals/functional/pattern-matching)
> - [Pattern Matching in Functional Programming - Ada Beat](https://adabeat.com/fp/pattern-matching-in-functional-programming/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
