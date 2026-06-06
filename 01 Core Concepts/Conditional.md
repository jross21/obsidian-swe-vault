---
title: "Conditional (if/else)"
aliases: ["Conditional (if", "Conditional (if/else)", "else)", "if/else"]
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Conditional

> [!abstract] In a nutshell
> Code that runs only when a condition is true, choosing between paths.

## What it is
A conditional lets a program make a decision. You give it a question that is either true or false — a [[Boolean]] — and the program runs one block of code if the answer is true, and optionally a different block if it is false. This is usually written with the keywords `if` and `else`.

Imagine a fork in a road with a sign: "If it's raining, take the covered path; otherwise take the shortcut." You check the condition (is it raining?) and that single yes/no answer decides which way you go. A conditional is exactly that fork, written in code.

Conditionals are the heart of how software reacts to the world. Combined with loops and other branching, they make up what programmers call [[Control flow]] — the order in which steps actually run.

> [!tip] Why it matters
> - It lets programs make decisions and react to data instead of doing the same thing every time.
> - It is how software handles different situations: valid vs. invalid input, logged-in vs. logged-out users, and so on.
> - Almost every useful program is full of conditionals — they are unavoidable once logic gets real.

## Example
```python
if score > 50:
    print("You passed")
else:
    print("Try again")
```
The comparison `score > 50` is a true/false question, and only the matching branch runs.

> [!warning] Common pitfalls
> - Confusing assignment (`=`, "set this value") with comparison (`==`, "are these equal?") inside the condition.
> - Writing conditions that can never be true (or never false), so a branch is dead code that never runs.
> - Forgetting the `else` case and leaving the program with no plan for when the condition is false.

## Review
What does a conditional let a program do?::Make a decision: it runs one block of code if a condition is true and optionally a different block if it is false. #flashcard
What kind of value does a conditional evaluate to decide which path to take?::A Boolean — a true/false question such as a comparison like score > 50. #flashcard
What is the common pitfall of confusing = with == in a condition?::= is assignment (set this value) while == is comparison (are these equal?), so mixing them up breaks the condition's logic. #flashcard

> [!info]- Learn more
> - [Conditional (computer programming) - Wikipedia](https://en.wikipedia.org/wiki/Conditional_(computer_programming))
> - [Control flow statements in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/computer-science-fundamentals/control-flow-statements-in-programming/)

## Related concepts
- [[Boolean]] — A value that is either true or false.
- [[Control flow]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
