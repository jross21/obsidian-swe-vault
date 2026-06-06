---
title: "Defensive coding"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Defensive coding

> [!abstract] In a nutshell
> Defensive coding is writing code that assumes things will go wrong — bad input, missing data, failed connections — and handles those cases gracefully instead of crashing.

## What it is
Optimistic code assumes everything arrives perfectly: the input is valid, the file exists, the network responds. Reality is messier. Defensive coding means deliberately anticipating the ways your code can be misused or fail, and adding checks so it copes calmly instead of blowing up.

In practice this looks like validating input before you trust it, checking for missing or null values, handling errors with [[Try|try/catch]], setting sensible defaults, and failing in a clear, controlled way when something is truly wrong. The goal isn't paranoia for its own sake — it's making your program robust and predictable.

Think of a careful driver. They assume the other car *might* run the red light, so they glance both ways before crossing. Nothing bad has happened yet, but they're ready if it does. Defensive code drives the same way: it checks before it trusts.

> [!tip] Why it matters
> - It prevents crashes and confusing failures when users or other systems send unexpected data.
> - It improves [[Security]] by rejecting malicious input like injection attacks.
> - It makes [[Debugging]] easier, because problems are caught early with clear messages.
> - It builds trust: software that degrades gracefully feels far more reliable.

## Example
```python
def get_average(numbers):
    # Defend against empty or missing input instead of crashing
    if not numbers:
        return 0
    if not all(isinstance(n, (int, float)) for n in numbers):
        raise ValueError("All items must be numbers")
    return sum(numbers) / len(numbers)
```
The function checks for an empty list and wrong types up front, so callers get a safe result or a clear error.

## Diagram
```mermaid
flowchart TD
    A[Input arrives] --> B{Valid?}
    B -->|No| C[Reject or use default]
    B -->|Yes| D{Operation safe?}
    D -->|No| E[Handle error cleanly]
    D -->|Yes| F[Do the work]
```

> [!warning] Common pitfalls
> - Going overboard with checks everywhere makes code noisy and hard to read — defend at boundaries, not every line.
> - Silently swallowing errors hides bugs; handle them, but make failures visible.
> - Trusting input just because it came from "your own" system — internal data can be wrong too.

## Review
What is defensive coding?::Writing code that anticipates bad input and failures and handles them gracefully instead of crashing. #flashcard
Where is the most important place to validate input?::At the boundaries, where untrusted data enters your code. #flashcard

## Related concepts
- [[Try]] — the try/catch mechanism used to handle errors defensively.
- Validation — checking that input is acceptable before using it.
- [[Edge case]] — the unusual inputs defensive code is built to survive.
- [[Security]] — defensive coding closes off many attack paths.

> [!info]- Learn more
> - [Defensive Programming: Techniques, Best Practices, and Benefits](https://www.devzery.com/post/defensive-programming-techniques-best-practices-and-benefits)
> - [Top 20 Defensive programming principles (with examples)](https://umbracare.net/blog/top-defensive-programming-principles-with-examples/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
