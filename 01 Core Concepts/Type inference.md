---
title: "Type inference"
aliases: []
tags: ["core-concepts/typing", "type/concept", "topic/ai"]
category: "Core Concepts & Terms"
sub-category: "Typing"
status: new
level: intermediate
---

# Type inference

> [!abstract] In a nutshell
> The compiler figures out a variable's type automatically without you writing it.

## What it is
In a statically typed language, every [[Variable]] has a [[Data type]] that gets checked before the program runs. Normally you'd write that type out by hand. Type inference is when the [[Compiler]] is smart enough to look at the value you're assigning and work out the type for you, so you can leave it off and still get all the safety of static typing.

If you write `let x = 5`, the compiler sees the `5`, concludes "that's a number," and treats `x` as a number from then on. You didn't have to say so, but the type is just as firmly fixed as if you had — try to put text in `x` later and it'll still complain.

It's like a tailor who takes one look at you and knows your size without asking. You skip the measuring step, but the suit still fits exactly. The type is decided; you just didn't have to announce it.

> [!tip] Why it matters
> - Gives you static-typing safety with less typing and less visual clutter.
> - Keeps code readable while the [[Compiler]] still catches type mistakes for you.
> - Popular in modern languages precisely because it's the best of both worlds.

## Example
```rust
let x = 5;        // inferred as an integer
let name = "Sam"; // inferred as text (a string)
```
You never wrote the word "integer" or "string," but both [[Variable]]s now have fixed types the compiler enforces.

> [!warning] Common pitfalls
> - Thinking inference means the variable has no type or can change type — it doesn't, the type is just decided automatically.
> - Relying on it where the type is genuinely ambiguous, leaving the reader (and sometimes the compiler) confused.
> - Over-using it so heavily that code becomes hard to read because no types are visible anywhere.

## Review
What does type inference let the compiler do?::Look at the value being assigned and work out the variable's type automatically, so you can leave it off. #flashcard
Does an inferred variable have a weaker or changeable type?::No — the type is just as firmly fixed and enforced as if you had written it out by hand. #flashcard
What benefit does type inference give over writing types manually?::Static-typing safety with less typing and less visual clutter, keeping code readable. #flashcard

> [!info]- Learn more
> - [Type inference — Wikipedia](https://en.wikipedia.org/wiki/Type_inference)
> - [Type Inference — Cornell CS3110 notes](https://www.cs.cornell.edu/courses/cs3110/2016fa/l/17-inference/notes.html)

## Related concepts
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
