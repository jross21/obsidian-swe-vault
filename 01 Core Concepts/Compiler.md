---
title: "Compiler"
aliases: []
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: intermediate
---

# Compiler

> [!abstract] In a nutshell
> A tool that translates your entire source code into machine code (or another language) before it runs.

## What it is
A compiler takes the human-readable code you wrote and converts the whole thing into a form the computer can run, all in one go, before the program ever starts. The output is usually [[Machine code]] (the raw instructions a [[CPU]] understands) or another lower-level form. Once compiled, the program can run on its own without the original source.

Think of it like translating an entire book from English into French before handing it to a reader. The translator (compiler) does all the work up front. When the French reader finally gets the book, they can read it smoothly from cover to cover without stopping to translate each sentence. The translation happens once, ahead of time.

This is different from an [[Interpreter]], which translates and runs code line by line as it goes. Because a compiler processes everything beforehand, it can spot many mistakes early and produce fast-running programs.

> [!tip] Why it matters
> - Produces fast programs, because translation already happened and the computer runs ready-made instructions.
> - Catches many errors before the program ever runs, like type mismatches or missing references.
> - Ships a self-contained result, so users can run the program without needing the source code or the compiler.

## Example
```bash
gcc hello.c -o hello   # compiles C source into an executable
./hello                # runs the already-translated program
```
Here `gcc` compiles C source code into a runnable file; `tsc` does the same idea for [[TypeScript]], turning it into JavaScript.

## Diagram
```mermaid
flowchart LR
    A[Source code] --> B[Compiler]
    B --> C{Errors found}
    C -->|Yes| D[Stop and report]
    C -->|No| E[Machine code]
    E --> F[Run program]
```

> [!warning] Common pitfalls
> - Forgetting that a compile error stops everything; the program won't run at all until the code compiles cleanly.
> - Confusing compiling with running; a successful compile doesn't guarantee correct behavior, only that the code is well-formed.
> - Assuming compiled code is fully portable; machine code is usually tied to a specific platform, unlike [[Bytecode]].

## Review
When does a compiler do its translation work relative to running the program?::All at once, ahead of time, before the program ever starts. #flashcard
How does a compiler differ from an interpreter?::A compiler translates the entire source code up front; an interpreter translates and runs code line by line at runtime. #flashcard
Why is compiled machine code usually not portable across platforms?::Machine code is tied to a specific platform/CPU, unlike bytecode which runs on a virtual machine. #flashcard

> [!info]- Learn more
> - [Compiler - Wikipedia](https://en.wikipedia.org/wiki/Compiler)
> - [Introduction of Compiler Design - GeeksforGeeks](https://www.geeksforgeeks.org/compiler-design/introduction-of-compiler-design/)

## Connections
contrast:: [[Interpreter]]

## Related concepts
- [[Interpreter]] — A tool that reads and executes source code line by line at runtime, without a separate compile step.
- [[Machine code]] — The raw 1s and 0s the CPU directly executes.
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Build process]] — The steps that turn source code into a runnable/deployable product (compile, bundle, test, package).

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
