---
title: "Syntax"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Syntax

> [!abstract] In a nutshell
> The grammar rules of a language: where commas, brackets, and keywords go.

## What it is
Syntax is the set of rules that says how code must be written so the computer can understand it. It covers things like where to put brackets, when you need a comma or semicolon, how to spell keywords, and how to structure each line. If [[Source code]] is a sentence, syntax is the grammar that makes the sentence valid.

Think of it like punctuation and spelling in English. The sentence "Lets eat Grandma" means something very different from "Let's eat, Grandma" — a missing apostrophe and comma change everything. Computers are even stricter: a single misplaced symbol can stop your whole program from running, producing a "syntax error."

Every [[Programming language]] has its own syntax, which is why moving between languages partly means learning a new set of grammar rules. The good news is the tool that reads your code (the [[Parser]]) will usually tell you exactly where the rule was broken.

> [!tip] Why it matters
> - Break the syntax and the code simply won't run, so getting it right is non-negotiable.
> - Learning a language largely means learning its syntax, especially at the start.
> - Syntax errors are usually quick to fix once you can read the error message pointing to the line.

## Example
A missing colon in Python breaks the syntax:

```python
if age > 18      # SyntaxError: expected ':'
    print("Adult")
```

Adding the `:` after the condition fixes it.

> [!warning] Common pitfalls
> - Confusing syntax (how code is spelled) with [[Semantics]] (what it actually does) — correct syntax can still do the wrong thing.
> - Ignoring the error message; it usually names the exact line and often the exact character.
> - Assuming syntax is the same across languages — small differences in punctuation trip up beginners constantly.

## Review
What happens when you break a language's syntax?::The code won't run — you get a "syntax error," and a single misplaced symbol can stop the whole program. #flashcard
How does syntax differ from semantics?::Syntax is how code is spelled and punctuated (the grammar); [[Semantics]] is what the code actually means and does — correct syntax can still do the wrong thing. #flashcard
What tool typically tells you where a syntax rule was broken?::The [[Parser]] that reads your code, which usually names the exact line and often the exact character. #flashcard

> [!info]- Learn more
> - [Syntax error - Wikipedia](https://en.wikipedia.org/wiki/Syntax_error)
> - [What is a Syntax Error and How to Solve it? - GeeksforGeeks](https://www.geeksforgeeks.org/c/what-is-a-syntax-error-and-how-to-solve-it/)

## Related concepts
- [[Semantics]] — What the code actually means and does, as opposed to how it's spelled (syntax).
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Parser]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
