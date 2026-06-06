---
title: "Recursion"
aliases: []
tags: ["core-concepts/techniques", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Techniques"
status: new
level: advanced
---

# Recursion

> [!abstract] In a nutshell
> When a [[Function]] calls itself to solve smaller versions of the same problem.

## What it is
Recursion is when a [[Function]] solves a problem by calling itself on a smaller piece of that same problem, over and over, until the piece is small enough to answer directly. Each call chips away at the work until it hits a simple stopping point — called the "base case" — and then the answers ripple back up.

There are always two parts to a recursive function: the base case (the simplest version that you can answer without recursing) and the recursive case (where the function calls itself on something smaller). Without a proper base case, it would call itself forever.

Think of a set of Russian nesting dolls. To find the smallest doll, you open the outer one to reveal a smaller doll, then open that one to reveal an even smaller doll, and so on. Each step is the same action ("open the doll") applied to a smaller doll, until you reach the tiny solid one that doesn't open — that's your base case.

> [!tip] Why it matters
> - It's elegant for problems that naturally nest inside themselves, like folder trees, family trees, or searching through branching structures.
> - Many classic [[Algorithm]] designs (like tree traversal and divide-and-conquer searches) are far simpler to express recursively than with loops.
> - It trains you to think about a problem in terms of "solve a smaller version, then combine" — a powerful mental model.

## Example
Calculating a factorial (5! = 5 x 4 x 3 x 2 x 1):

```python
def factorial(n):
    if n <= 1:        # base case
        return 1
    return n * factorial(n - 1)  # recursive case
```

`factorial(5)` calls `factorial(4)`, which calls `factorial(3)`, and so on down to the base case, then multiplies the results back up.

## Diagram
```mermaid
flowchart TD
    A[Call function with n] --> B{Is base case}
    B -->|Yes| C[Return simple answer]
    B -->|No| D[Call self with smaller n]
    D --> A
    C --> E[Combine results back up]
```

> [!warning] Common pitfalls
> - Forgetting the base case (or writing one that's never reached), causing infinite recursion that crashes the program.
> - Going too deep — each call piles onto the [[Stack]], so very deep recursion can overflow it ("stack overflow").
> - Assuming recursion is always best; sometimes a simple loop is clearer and faster.

## Review
What are the two essential parts of every recursive function?::The base case (the simplest version answered without recursing) and the recursive case (where it calls itself on something smaller). #flashcard
What happens if a recursive function has no proper base case?::It calls itself forever, causing infinite recursion that crashes the program. #flashcard
Why can very deep recursion cause a stack overflow?::Each call piles onto the [[Stack]], so going too deep can exhaust the available stack space. #flashcard

> [!info]- Learn more
> - [Recursion (computer science) (Wikipedia)](https://en.wikipedia.org/wiki/Recursion_(computer_science))
> - [Introduction to Recursion (GeeksforGeeks)](https://www.geeksforgeeks.org/dsa/introduction-to-recursion-2/)

## Connections
prerequisite:: [[Function]], [[Algorithm]], [[Stack]]

## Related concepts
- [[Function]] — A reusable, named block of code that takes inputs and (often) returns an output.
- [[Algorithm]] — A step-by-step procedure for solving a problem or completing a task.
- [[Stack]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
