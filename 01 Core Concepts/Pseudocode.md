---
title: "Pseudocode"
aliases: []
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Pseudocode

> [!abstract] In a nutshell
> An informal, plain-language sketch of a program's logic that isn't meant to actually run.

## What it is
Pseudocode is a way of writing out the steps of an [[Algorithm]] using everyday language mixed with a little code-like structure. It captures the logic — the order of steps, the decisions, the loops — without worrying about the exact rules and punctuation of any real programming language. Because it's not tied to a language, you can't feed pseudocode to a computer and run it; it's purely for humans.

The point is to think and communicate before you commit to real [[Source code]]. Sketching logic in plain words lets you focus on whether your approach makes sense, without getting tangled up in syntax. It's also a great way to explain an idea to teammates who may use different languages.

Think of it like a rough outline before writing an essay. The outline isn't the finished essay, and you'd never hand it in, but it lets you organize your thoughts and spot problems before you sweat the details.

> [!tip] Why it matters
> - A thinking tool: it helps you work out the logic before fighting with syntax.
> - A communication tool: anyone can read it regardless of which language they know.
> - Makes it easier to spot flaws in an [[Algorithm]] early, before writing real code.

## Example
```
FOR each user in the mailing list:
    IF the user has confirmed their email:
        send them the newsletter
    ELSE:
        skip this user
```
This reads almost like English, captures the logic clearly, and could later be turned into Python, JavaScript, or any other language.

> [!warning] Common pitfalls
> - Trying to make pseudocode perfectly precise — its strength is being informal and readable.
> - Treating it as runnable; it's a sketch, not real [[Source code]].
> - Writing it so vaguely that it hides the very logic it's supposed to clarify.

## Review
Why can't you run pseudocode on a computer?::It isn't tied to any real language's syntax — it's an informal sketch written purely for humans, not for machine execution. #flashcard
What two roles does pseudocode play in software work?::A thinking tool (work out logic before fighting syntax) and a communication tool (readable regardless of language). #flashcard
What pitfall undermines pseudocode's whole purpose?::Writing it so vaguely that it hides the very logic it's supposed to clarify (or making it too rigidly precise). #flashcard

> [!info]- Learn more
> - [Pseudocode - Wikipedia](https://en.wikipedia.org/wiki/Pseudocode)
> - [What is PseudoCode (GeeksforGeeks)](https://www.geeksforgeeks.org/dsa/what-is-pseudocode-a-complete-tutorial/)

## Connections
prerequisite:: [[Algorithm]], [[Source code]]

## Related concepts
- [[Algorithm]] — A step-by-step procedure for solving a problem or completing a task.
- [[Source code]] — The human-readable text a programmer writes using a programming language.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
