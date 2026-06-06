---
title: "Programming language"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Programming language

> [!abstract] In a nutshell
> A formal set of words and rules used to write instructions a computer can carry out.

## What it is
A programming language is the vocabulary and grammar you use to tell a computer what to do. Just like English has words and rules for putting them together, a programming language has keywords (like `if`, `while`, `print`) and a strict [[Syntax]] for how they fit together. You use it to write [[Source code]] — the actual instructions.

Think of it like a very precise version of a spoken language, but for giving orders to a machine that takes everything literally. If a human chef misreads "add a pinch of salt," they'll improvise; a computer will simply stop or do the wrong thing if you break the rules even slightly. That's why programming languages are "formal" — there's no room for vagueness.

Different languages are built for different jobs. Some are great for websites, some for data crunching, some for fast, low-level work. Once you've written code, a [[Compiler]] or an [[Interpreter]] turns it into something the machine can actually run.

> [!tip] Why it matters
> - You pick a language to express your ideas to the machine, and different ones suit different jobs.
> - Learning the right language for a task can make the work far easier and faster.
> - Most concepts (variables, functions, loops) carry across languages, so your first one is the hardest — the rest come quicker.

## Example
The same idea — printing a greeting — in three popular languages:

```python
print("Hello!")        # Python
```
```javascript
console.log("Hello!"); // JavaScript
```
```go
fmt.Println("Hello!")  // Go
```

Same goal, different words and rules for each language.

> [!warning] Common pitfalls
> - Believing one language is "best" — the right choice depends on the task and the team.
> - Trying to memorize every detail instead of learning the core ideas that transfer between languages.
> - Mixing up the language itself with its tools (editors, [[Compiler]]s, libraries) — they're related but separate.

## Review
Why are programming languages described as "formal"?::Because a machine takes everything literally — there's no room for vagueness, so the words and rules must be precise and unambiguous. #flashcard
Why is your first programming language the hardest to learn?::Because most core concepts (variables, functions, loops) carry across languages, so once you grasp them the next languages come quicker. #flashcard
What two parts make up the definition of a programming language?::Its [[Syntax]] (how symbols may be combined) and its [[Semantics]] (what those constructs mean). #flashcard

> [!info]- Learn more
> - [Programming language - Wikipedia](https://en.wikipedia.org/wiki/Programming_language)
> - [Introduction to Programming Languages - GeeksforGeeks](https://www.geeksforgeeks.org/computer-science-fundamentals/introduction-to-programming-languages/)

## Related concepts
- [[Source code]] — The human-readable text a programmer writes using a programming language.
- [[Syntax]] — The grammar rules of a language: where commas, brackets, and keywords go.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Interpreter]] — A tool that reads and executes source code line by line at runtime, without a separate compile step.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
