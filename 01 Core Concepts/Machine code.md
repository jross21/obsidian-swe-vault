---
title: "Machine code (binary)"
aliases: ["binary", "Machine code (binary)"]
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: intermediate
---

# Machine code

> [!abstract] In a nutshell
> The raw 1s and 0s the CPU directly executes.

## What it is
Machine code is the lowest-level form of a program: the actual sequence of 1s and 0s that a computer's processor reads and acts on directly. There's no friendlier layer beneath it. When you hear that "computers only understand binary," this is what that means.

Think of it like the electrical pulses a piano's keys send when pressed: the music you hear is the result, but at the bottom it's just precise physical signals. Machine code is those bare signals for a computer; every command you ever wrote eventually boils down to these raw instructions the [[CPU]] can act on.

Humans almost never write machine code by hand because it's tedious and unreadable. Instead, a [[Compiler]] translates higher-level code all the way down to machine code. The slightly more readable, human-facing version of these instructions is [[Assembly]], which maps closely to machine code.

> [!tip] Why it matters
> - It's the only thing hardware actually understands; everything else compiles down to this.
> - Running machine code is as fast as it gets, since there's no further translation needed.
> - Understanding it helps explain why compiled programs are platform-specific and why translation tools exist.

## Example
```text
10110000 01100001   # a CPU instruction in binary (move a value into a register)
```
That binary pattern is something the processor executes directly; an `.exe` file is full of instructions like this, produced by a [[Compiler]].

> [!warning] Common pitfalls
> - Confusing machine code with [[Bytecode]]; bytecode needs a virtual machine, while machine code runs directly on hardware.
> - Assuming machine code is portable; it's tied to a specific processor type, so the same binary won't run everywhere.
> - Thinking you need to read or write it; in practice tools generate it, and you work in higher-level languages.

## Review
What is machine code?::The lowest-level form of a program: the raw 1s and 0s (binary instructions) that a CPU reads and executes directly. #flashcard
How does machine code differ from bytecode?::Machine code runs directly on hardware, while bytecode needs a virtual machine to run it. #flashcard
Why is machine code not portable?::It's tied to a specific processor type, so the same binary won't run on every machine. #flashcard

> [!info]- Learn more
> - [Machine code - Wikipedia](https://en.wikipedia.org/wiki/Machine_code)
> - [What is machine code (machine language)? | Definition from TechTarget](https://www.techtarget.com/whatis/definition/machine-code-machine-language)

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Assembly]]
- [[CPU]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
