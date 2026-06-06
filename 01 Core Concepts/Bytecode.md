---
title: "Bytecode"
aliases: []
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: advanced
---

# Bytecode

> [!abstract] In a nutshell
> A compact, intermediate form of code that's between source and machine code, run by a virtual machine.

## What it is
Bytecode is a halfway step between the code you write and the raw [[Machine code]] a [[CPU]] runs. Instead of going straight from human-readable source to processor instructions, the code is first turned into a compact, standardized form that a [[Virtual machine]] knows how to run.

Imagine a recipe written in a simplified set of standardized cooking symbols rather than full English sentences. Any kitchen with a chef trained to read those symbols can follow the recipe, no matter what country it's in. The symbols aren't the final meal, but they're a portable, ready-to-follow middle step. Bytecode is that set of symbols, and the virtual machine is the trained chef.

Because bytecode runs on a virtual machine rather than directly on the hardware, the same bytecode can run on many different computers. This is the idea behind "write once, run anywhere." Java compiles to Java bytecode, and Python stores compiled bytecode in `.pyc` files.

> [!tip] Why it matters
> - Enables "write once, run anywhere," since the same bytecode runs on any machine with the right [[Virtual machine]].
> - Faster startup than re-reading raw source every time, because the heavy translation work is already done.
> - Acts as a stable target that languages and tools can share, decoupling code from specific hardware.

## Example
```bash
javac App.java     # produces App.class (bytecode)
java App           # the JVM (a virtual machine) runs the bytecode
```
The `.class` file holds bytecode, not machine code; the Java Virtual Machine reads it and runs it on whatever computer it's on.

> [!warning] Common pitfalls
> - Thinking bytecode is the same as [[Machine code]]; the CPU can't run bytecode directly, it needs a virtual machine.
> - Assuming bytecode is human-readable; it's compact and meant for machines, not for you to edit by hand.
> - Expecting top speed; bytecode often needs [[JIT]] compilation to reach the performance of fully compiled code.

## Review
What is bytecode?::A compact, intermediate form of code between source and machine code that runs on a virtual machine rather than directly on hardware. #flashcard
How does bytecode enable "write once, run anywhere"?::The same bytecode runs on any computer that has the right virtual machine, decoupling code from specific hardware. #flashcard
Can a CPU run bytecode directly?::No; the CPU can't execute bytecode directly, it needs a virtual machine (and often JIT compilation) to run it. #flashcard

> [!info]- Learn more
> - [Byte Code in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/byte-code-in-java/)

## Connections
prerequisite:: [[Compiler]]

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.
- [[JIT]] — Compiling code to machine code on the fly while the program runs, instead of fully ahead of time.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
