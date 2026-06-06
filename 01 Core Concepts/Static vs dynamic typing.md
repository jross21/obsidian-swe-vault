---
title: "Static vs dynamic typing"
aliases: ["Dynamic typing", "Static typing"]
tags: ["core-concepts/typing", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Typing"
status: new
level: intermediate
---

# Static vs dynamic typing

> [!abstract] In a nutshell
> Static typing checks the kind of each value before the program runs; dynamic typing checks it while the program runs.

## What it is
Every value in a program has a [[Data type]] — a number, some text, a true/false, and so on. The question is when the language checks that you're using those types correctly. With static typing, the check happens ahead of time, while the [[Compiler]] is translating your code, before anything actually runs. With dynamic typing, the check happens live, in the moment, as the program executes each line.

Static typing catches a whole class of mistakes early: if you try to add a number to a piece of text, the compiler refuses and tells you before you ever ship the program. Dynamic typing is more relaxed and lets you write code faster, but a type mistake might not surface until that exact line runs, possibly in front of a user.

Think of it like proofreading. Static typing is a careful editor who reads your whole letter before you mail it and circles every error. Dynamic typing is mailing the letter and finding out about the typo only when the reader phones to ask what you meant.

> [!tip] Why it matters
> - Static catches type errors early, before the program runs, which is safer for large or critical systems.
> - Dynamic is faster to write and more flexible, which is handy for quick scripts and prototypes.
> - The choice shapes how a language feels day to day and how many [[Bug]]s slip through.

## Example
```java
// Java (static): the type is declared and checked before running
int count = 5;
count = "five"; // compiler error — caught before the program runs
```
```python
# Python (dynamic): types are checked as the line executes
count = 5
count = "five"  # totally fine; checked only when used
```

> [!warning] Common pitfalls
> - Assuming dynamic typing means "no types" — values still have types, they're just checked later.
> - Believing static typing catches all bugs; it only catches type mistakes, not logic errors.
> - Forgetting that [[Type inference]] lets statically typed languages skip writing types out by hand.

## Review
When does static typing check types versus dynamic typing?::Static checks types ahead of time while the compiler translates the code; dynamic checks them live as each line executes. #flashcard
Does dynamic typing mean values have no types?::No — values still have types, they are just checked later at runtime rather than before the program runs. #flashcard
Why is static typing favored for large or critical systems?::It catches type errors early, before the program runs, rather than possibly in front of a user. #flashcard

> [!info]- Learn more
> - [Statically Typed vs Dynamically Typed Languages — Baeldung](https://www.baeldung.com/cs/statically-vs-dynamically-typed-languages)
> - [Static vs. Dynamic Typing: Pros, Cons, and Key Differences — Netguru](https://www.netguru.com/blog/static-vs-dynamic-typing)

## Connections
prerequisite:: [[Data type]]

## Related concepts
- [[Data type]] — The kind of value something is: number, text (string), true/false (boolean), list, etc.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Type inference]] — The compiler figures out a variable's type automatically without you writing it.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
