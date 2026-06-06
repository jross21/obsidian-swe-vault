---
title: "Loop"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Loop

> [!abstract] In a nutshell
> Code that repeats while a condition holds or for each item in a collection.

## What it is
A loop is a way to run the same block of code over and over without writing it out many times. You either repeat until some condition stops being true (a "while" loop) or repeat once for every item in a collection like an [[Array]] (a "for" loop).

Think of washing a sink full of dishes. You do not plan each plate separately; you follow one rule — "while there are dirty dishes, wash the next one" — and repeat until the sink is empty. A loop is that same instinct captured in code: do this step again and again until the work is done.

Loops are part of [[Control flow]], the order in which a program's steps run. They are the natural tool whenever you need to process a list, count something, or keep going until a goal is reached.

> [!tip] Why it matters
> - It automates repetition instead of copying the same code many times.
> - It lets a program handle collections of any size with the same few lines.
> - It keeps code shorter and easier to change — fix the loop once instead of fixing fifty copies.

## Example
```python
for item in [10, 20, 30]:
    print(item)   # prints 10, then 20, then 30
```
The loop runs the body once per item, so three items mean three printouts.

## Diagram
```mermaid
flowchart TD
    Start[Start loop] --> Check{More items left}
    Check -->|yes| Body[Run loop body]
    Body --> Advance[Move to next item]
    Advance --> Check
    Check -->|no| Done[Exit loop]
```

> [!warning] Common pitfalls
> - The infinite loop: forgetting to update the condition, so the loop never stops and the program hangs.
> - Off-by-one errors — looping one time too many or too few, often from getting the start/end positions wrong.
> - Changing the collection while looping over it, which can skip items or cause crashes.

## Review
What is the key difference between a "while" loop and a "for" loop?::A while loop repeats until a condition stops being true; a for loop repeats once for every item in a collection. #flashcard
Why does an infinite loop happen?::Because the loop's condition is never updated to become false, so it never stops and the program hangs. #flashcard
What is an off-by-one error in a loop?::Looping one time too many or too few, usually from getting the start or end positions wrong. #flashcard

> [!info]- Learn more
> - [Loops in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/loops-programming/)
> - [Loop (statement) - Wikipedia](https://en.wikipedia.org/wiki/Loop_(statement))
> - [What is a Loop? - W3Schools](https://www.w3schools.com/programming/prog_loops.php)

## Related concepts
- [[Array]] — An ordered collection of items stored under one name and accessed by position (index).
- [[Recursion]] — When a function calls itself to solve smaller versions of the same problem.
- [[Control flow]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
