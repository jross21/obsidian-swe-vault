---
title: "Strongly vs weakly typed"
aliases: []
tags: ["core-concepts/typing", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Typing"
status: new
level: intermediate
---

# Strongly vs weakly typed

> [!abstract] In a nutshell
> Strongly typed languages resist mixing types without explicit conversion; weakly typed ones convert freely on their own.

## What it is
When you combine values of different [[Data type]]s — say a number and a piece of text — a language has to decide what to do. A strongly typed language refuses to guess: if you mix types in a way that doesn't make sense, it stops and complains, forcing you to spell out exactly how to convert one into the other. A weakly typed language is more easygoing and quietly converts things behind the scenes so your code keeps running.

That convenience comes at a cost. Weak typing means the language sometimes makes a "helpful" conversion you didn't intend, producing surprising results instead of an error. Strong typing trades a bit of flexibility for fewer of those silent surprises.

Picture a strict recipe versus a casual cook. The strict recipe (strong typing) says "if you hand me sugar when I asked for salt, I'll stop and tell you." The casual cook (weak typing) shrugs, throws the sugar in anyway, and you only discover the problem when you taste the result.

> [!tip] Why it matters
> - Affects how many surprising [[Bug]]s sneak in from accidental type mixing.
> - Strong typing makes code more predictable; weak typing can be quicker but more error-prone.
> - Helps explain baffling results like text and numbers combining in unexpected ways.

## Example
```javascript
// JavaScript is weakly typed — it converts silently
'5' + 1   // "51"  (number becomes text and they're glued together)
'5' - 1   // 4     (text becomes a number this time!)
```
The same two values give wildly different results depending on the operator, which is exactly the kind of surprise strong typing avoids.

> [!warning] Common pitfalls
> - Confusing this with [[Static vs dynamic typing]] — they're separate ideas (a language can be dynamic AND strong, like Python).
> - Trusting automatic conversions to "do the right thing" in weakly typed languages.
> - Comparing values of different types and getting unexpected true/false results.

## Review
How does a strongly typed language handle mixing incompatible types?::It refuses to guess and stops with an error, forcing you to convert types explicitly. #flashcard
What is the downside of weak typing's automatic conversions?::The language may make a "helpful" conversion you didn't intend, producing surprising results instead of an error. #flashcard
Why are strong/weak typing separate from static/dynamic typing?::They are independent axes — a language can be dynamic AND strong, like Python. #flashcard

> [!info]- Learn more
> - [Strong and weak typing — Wikipedia](https://en.wikipedia.org/wiki/Strong_and_weak_typing)
> - [Strongly typed and Weakly typed Languages — Medium](https://harikrishnan6336.medium.com/strongly-typed-and-weakly-typed-languages-9e6271e67cd2)

## Connections
prerequisite:: [[Data type]]

## Related concepts
- [[Data type]] — The kind of value something is: number, text (string), true/false (boolean), list, etc.
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
