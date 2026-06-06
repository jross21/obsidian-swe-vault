---
title: "Interpreter"
aliases: []
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: intermediate
---

# Interpreter

> [!abstract] In a nutshell
> A tool that reads and executes source code line by line at runtime, without a separate compile step.

## What it is
An interpreter runs your code directly, translating and executing it one piece at a time as the program runs. There's no separate "build it first" step; you just hand it your source code and it starts doing what the code says, line by line.

Think of a live interpreter at a meeting between two people who speak different languages. As one person speaks, the interpreter translates each sentence on the spot so the other can respond right away. There's no waiting for the whole speech to be translated first; it happens in real time, sentence by sentence.

This is the opposite approach to a [[Compiler]], which translates everything up front before running. Interpreted languages are popular for scripting and quick experimentation because you can change code and run it immediately. The program that does this work is part of the language's [[Runtime]].

> [!tip] Why it matters
> - Faster to start and easier to experiment with, since there's no compile step before you see results.
> - Great for scripting and quick iteration; change a line and run again instantly.
> - Common in beginner-friendly languages, where the immediate feedback loop helps learning.

## Example
```bash
python hello.py   # the interpreter reads and runs the file line by line
```
Languages like Python and Ruby are interpreted, so you can run a script the moment you save it, no separate build needed.

## Diagram
```mermaid
flowchart TD
    A[Source code] --> B[Read next line]
    B --> C[Translate line]
    C --> D[Execute line]
    D --> E{More lines}
    E -->|Yes| B
    E -->|No| F[Done]
```

> [!warning] Common pitfalls
> - Assuming interpreted code is always slow; modern interpreters use tricks like [[JIT]] to speed things up.
> - Expecting errors to show up before running; many mistakes only appear when the interpreter actually reaches that line.
> - Confusing the interpreter with the [[Compiler]]; one runs code as it reads it, the other translates it all in advance.

## Review
How does an interpreter execute code?::It reads, translates, and executes the source one line at a time at runtime, with no separate compile step. #flashcard
Why are interpreted languages good for quick experimentation?::There's no build step, so you can change a line and run it again immediately. #flashcard
Is interpreted code always slow?::No; modern interpreters use tricks like JIT compilation to speed things up. #flashcard

> [!info]- Learn more
> - [Introduction to Interpreters - GeeksforGeeks](https://www.geeksforgeeks.org/compiler-design/introduction-to-interpreters/)
> - [Compiler vs. Interpreter in Programming | Built In](https://builtin.com/software-engineering-perspectives/compiler-vs-interpreter)

## Connections
contrast:: [[Compiler]]

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.
- [[REPL]] — An interactive prompt that runs code one line at a time and shows results immediately.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
