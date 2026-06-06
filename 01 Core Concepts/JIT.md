---
title: "JIT (Just-In-Time) compilation"
aliases: ["JIT (Just-In-Time) compilation", "JIT compilation", "Just-In-Time"]
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: advanced
---

# JIT

> [!abstract] In a nutshell
> Compiling code to machine code on the fly while the program runs, instead of fully ahead of time.

## What it is
JIT stands for "Just-In-Time" compilation. Instead of translating all your code into fast [[Machine code]] before the program starts (like a [[Compiler]]) or running it slowly line by line (like an [[Interpreter]]), a JIT does the translation while the program is already running, right when a piece of code is about to be used.

Imagine a translator at a conference who normally interprets sentence by sentence, but notices you keep repeating the same paragraph. To save effort, they quickly write down a polished translation of that paragraph the first time, then reuse it instantly every time it comes up again. JIT does this with code: the parts that run often get compiled to fast machine code on the fly and reused.

This gives you a nice blend: the flexibility and quick startup of interpreting, plus the speed of compiling for the code that matters most. JIT often works on [[Bytecode]] and lives inside a [[Runtime]] or [[Virtual machine]].

> [!tip] Why it matters
> - Combines the flexibility of interpreting with the speed of compiling, so you get fast startup and fast hot code.
> - Optimizes the parts that run most, using real runtime information the program couldn't know ahead of time.
> - Powers many everyday tools, like web browsers, making JavaScript-heavy sites run quickly.

## Example
The JavaScript V8 engine (used in Chrome and Node.js) starts by interpreting your code, then JIT-compiles the "hot" functions you call repeatedly into fast machine code. Java's HotSpot does the same for [[Bytecode]].

## Diagram
```mermaid
flowchart TD
    A[Bytecode] --> B[Interpreter runs code]
    B --> C{Is code hot}
    C -->|No| B
    C -->|Yes| D[JIT compile to machine code]
    D --> E[Run fast machine code]
    E --> B
```

> [!warning] Common pitfalls
> - Expecting instant peak speed; JIT needs a warm-up period before it identifies and compiles hot code.
> - Thinking JIT replaces the [[Interpreter]] entirely; the two usually work together, with the interpreter handling cold code.
> - Assuming it always helps; for very short scripts the compile overhead can outweigh the speed gains.

## Review
Why does JIT compilation need a "warm-up" period before reaching peak speed?::Because it first interprets code and must observe which functions run often (hot code) before deciding to compile and optimize them. #flashcard
How does JIT combine the strengths of an interpreter and a compiler?::It interprets for quick startup and flexibility, then compiles the frequently-run "hot" code to fast machine code on the fly, gaining compiled-level speed where it matters. #flashcard
Why can a JIT sometimes optimize better than an ahead-of-time compiler?::It has access to real runtime information (actual types, hot paths) that a compiler cannot know before the program runs. #flashcard

> [!info]- Learn more
> - [Just-In-Time Compilation (JIT) - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Glossary/Just_In_Time_Compilation)
> - [Just-in-time compilation - Wikipedia](https://en.wikipedia.org/wiki/Just-in-time_compilation)
> - [Just In Time Compiler - GeeksforGeeks](https://www.geeksforgeeks.org/java/just-in-time-compiler/)

## Connections
prerequisite:: [[Compiler]], [[Runtime]]

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
