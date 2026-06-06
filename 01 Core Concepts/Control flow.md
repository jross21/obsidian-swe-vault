---
title: "Control flow"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Control flow

> [!abstract] In a nutshell
> Control flow is the order in which a program's instructions actually run, including the decisions and repetitions that make it skip, branch, or loop instead of marching straight through top to bottom.

## What it is
When you write a program, you write lines of instructions. By default the computer runs them one after another, from the first line to the last. Control flow is everything that changes that default order: choosing to run some lines only when a condition is true, repeating a block many times, or jumping out of a section early.

The main tools of control flow are conditionals (like `if` / `else`, which pick a path based on whether something is true), loops (like `for` and `while`, which repeat a block), and jumps (like `break`, `continue`, or `return`, which exit early). Together they let a program react to different inputs instead of doing the exact same thing every time.

Think of it like a recipe with choices. A plain recipe says "add salt, then stir." A recipe with control flow says "IF the soup tastes bland, add salt; WHILE it's not boiling, keep heating; once it boils, STOP." The steps stay the same, but the cook follows different paths depending on what's happening.

> [!tip] Why it matters
> - It's the difference between a program that does one fixed thing and one that responds to real situations and inputs.
> - Almost every useful feature, validating a form, retrying a failed request, looping over a list, relies on it.
> - Clear control flow makes code easy to read; tangled control flow (deep nesting, many branches) is a common source of bugs.

## Example
```python
def describe_number(n):
    if n > 0:
        return "positive"
    elif n < 0:
        return "negative"
    else:
        return "zero"

for value in [5, -3, 0]:
    print(describe_number(value))   # positive, negative, zero
```
The `if`/`elif`/`else` chooses a branch per number, and the `for` loop repeats the check for each item in the list.

## Diagram
```mermaid
flowchart TD
    A[Start] --> B{Is condition true?}
    B -- Yes --> C[Run this block]
    B -- No --> D[Run the other block]
    C --> E{Loop again?}
    D --> E
    E -- Yes --> B
    E -- No --> F[End]
```

> [!warning] Common pitfalls
> - Deeply nested `if` statements quickly become hard to follow; flatten them with early returns where you can.
> - Off-by-one errors and forgetting to update the loop variable are classic causes of loops that never end or run one time too few.
> - Forgetting an `else` (or a default case) so some inputs silently fall through with no handling.

## Review
What is control flow?::The order in which a program's statements run, controlled by conditionals, loops, and jumps. #flashcard
Name the three main categories of control flow constructs.::Conditionals, loops, and jump/branch statements. #flashcard
What is the default order of execution without any control flow?::Sequential, top to bottom, one statement after another. #flashcard

## Connections
prerequisite:: [[Conditional]], [[Loop]], [[Function]]

## Related concepts
- [[Conditional]] — chooses which block of code to run based on a true/false test
- [[Loop]] — repeats a block of code while a condition holds
- [[Function]] — a reusable block whose `return` is itself a control-flow jump
- [[Boolean]] — the true/false values that conditionals decide on
- [[Recursion]] — a function calling itself, another way to control repetition

> [!info]- Learn more
> - [Control flow - Wikipedia](https://en.wikipedia.org/wiki/Control_flow)
> - [Control flow statements in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/computer-science-fundamentals/control-flow-statements-in-programming/)
> - [Control Flow - Codecademy](https://www.codecademy.com/resources/docs/general/control-flow)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
