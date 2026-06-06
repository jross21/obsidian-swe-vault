---
title: "Source code"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Source code

> [!abstract] In a nutshell
> The human-readable text a programmer writes using a programming language — the recipe a computer follows.

## What it is
Source code is the text you actually type when you write a program. It's written in a [[Programming language]] like Python or JavaScript, using words, symbols, and rules that humans can read and reason about. The computer can't run this text directly; it first has to be translated into the ones and zeros the machine understands, usually by a [[Compiler]] or an [[Interpreter]].

Think of source code like a recipe written in plain language. The recipe says "chop the onions, then fry them for five minutes." A cook reads those instructions and does the work. Source code is the same idea: a clear set of steps that something else (the computer) carries out faithfully, one instruction at a time.

Because it's just text, source code lives in plain files you can open in any editor, share with teammates, and track over time. A whole project's worth of these files together makes up a [[Codebase]].

> [!tip] Why it matters
> - Everything you build starts as source code — it's the raw material of all software.
> - Because it's human-readable, other programmers can read it, fix it, and improve it.
> - It's the single source of truth for what a program does, which is why teams store and version it carefully.

## Example
A simple Python file (`hello.py`) containing source code:

```python
name = "World"
print(f"Hello, {name}!")
```

This is text a human wrote; the computer runs it to print a greeting.

> [!warning] Common pitfalls
> - Confusing source code with the running program — the code is the instructions, not the live app itself.
> - Forgetting that a tiny typo in [[Syntax]] can stop the whole file from running.
> - Assuming the computer reads your code directly; it almost always needs translating first by a [[Compiler]] or [[Interpreter]].

## Review
Why can't a computer run source code directly?::Because source code is human-readable text; it must first be translated into machine code by a [[Compiler]] or executed by an [[Interpreter]]. #flashcard
What is the relationship between source code and a codebase?::A codebase is the collection of all the source-code files that together make up a whole project. #flashcard
Why do teams store and version source code carefully?::Because it's the single source of truth for what a program does — the human-readable raw material everything is built from. #flashcard

> [!info]- Learn more
> - [Source code - Wikipedia](https://en.wikipedia.org/wiki/Source_code)
> - [What is Source Code in Programming and How Does It Work? - TechTarget](https://www.techtarget.com/searchapparchitecture/definition/source-code)

## Related concepts
- [[Programming language]] — A formal set of words and rules used to write instructions a computer can carry out.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Codebase]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
