---
title: "Operator"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Operator

> [!abstract] In a nutshell
> A symbol that performs an action on values: math (+ -), comparison (> ==), or logic (and/or).

## What it is
An operator is a symbol that tells the program to do something with one or two values. Some do arithmetic (`+`, `-`, `*`, `/`), some compare values to produce a true/false [[Boolean]] (`>`, `<`, `==`), and some combine logic (`and`, `or`, `not`).

Operators are the verbs of code. If values are the nouns, operators are the little actions that connect them: "add these," "is this bigger than that," "are both of these true." They are the same symbols you learned in math class, plus a few extras for comparisons and logic.

You will find operators inside almost every expression and every [[Conditional]]. A line like `if age >= 18 and has_id` uses a comparison operator and a logic operator together to reach a single decision.

> [!tip] Why it matters
> - They are the building blocks of expressions and conditions — you cannot compute or decide anything without them.
> - They keep code concise: one symbol replaces a sentence of explanation.
> - Knowing the categories (math, comparison, logic) helps you read and write conditions correctly.

## Example
```python
total = 2 + 3        # math operator -> 5
ready = total == 5   # comparison operator -> True
go = ready and True  # logic operator -> True
```
Each operator takes values and produces a new value — a number, or a [[Boolean]].

> [!warning] Common pitfalls
> - Mixing up `=` (assign a value) with `==` (compare two values) — a classic and frustrating bug.
> - Forgetting operator precedence, so `2 + 3 * 4` is 14, not 20 (multiplication happens first).
> - Comparing values of different types (like a number and text) and getting surprising results.

## Review
What are the three main categories of operators?::Math (+ - * /), comparison (> < ==), and logic (and, or, not). #flashcard
What is the difference between `=` and `==`?::`=` assigns a value to a variable, while `==` compares two values for equality. #flashcard
Why does `2 + 3 * 4` equal 14 and not 20?::Because of operator precedence — multiplication happens before addition. #flashcard

> [!info]- Learn more
> - [Arithmetic and Logical Operators - OpenTofu](https://opentofu.org/docs/language/expressions/operators/)
> - [Comparison Operator - ScienceDirect](https://www.sciencedirect.com/topics/computer-science/comparison-operator)

## Related concepts
- [[Boolean]] — A value that is either true or false.
- [[Regular expression]] — A compact pattern language for finding and matching text.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
