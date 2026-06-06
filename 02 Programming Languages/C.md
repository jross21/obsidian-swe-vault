---
title: "C"
aliases: ["C (Programming)"]
tags: ["programming-languages/systems", "type/language"]
category: "Programming Languages"
sub-category: "Systems"
status: new
level: intermediate
---

# C

> [!abstract] In a nutshell
> A low-level, fast language giving fine control over memory and hardware.

## What it is
C is one of the oldest and most influential programming languages still in heavy use. It's a *low-level* language, which means it stays close to how the computer actually works — you manage memory yourself, work directly with addresses through [[Pointer|pointers]], and there's very little hidden machinery between your code and the hardware. That makes C extremely fast and gives you precise control.

That control comes with responsibility. In many modern languages, [[Memory management]] is automatic. In C, *you* decide when to reserve memory and when to free it, and getting it wrong causes crashes or security holes. A [[Compiler]] turns your C source into machine code that runs directly on the processor.

Think of C like driving a manual transmission car with no power steering. It's harder and less forgiving than an automatic, but you feel every part of the machine and can do things no automatic will let you.

> [!tip] Why it matters
> - It underpins operating systems, drivers, and embedded devices — the software closest to the hardware.
> - Understanding C teaches you how computers really work: memory, pointers, and the cost of every operation.
> - Its speed and small footprint make it irreplaceable where every byte and cycle counts.

## Example
```c
#include <stdio.h>

int main() {
    printf("Hello, world!\n");
    return 0;
}
```
Even this tiny program shows C's explicit style — you include what you need and return a status code by hand.

> [!warning] Common pitfalls
> - Forgetting to free memory (or freeing it twice) causes leaks and crashes — the classic C trap.
> - Reading or writing past the end of an array silently corrupts memory instead of raising a friendly error.
> - C gives you almost no safety net, so mistakes that other languages catch become real bugs and security holes.

## Review
What does it mean that C is a "low-level" language?::It stays close to how the computer works — you manage memory yourself and work directly with addresses via pointers, with little hidden machinery between code and hardware. #flashcard
Who is responsible for memory management in C, and why does it matter?::You are — you decide when to reserve and free memory, and getting it wrong causes crashes or security holes. #flashcard
What classic C bug happens when you forget to free memory or free it twice?::Memory leaks and crashes. #flashcard

> [!info]- Learn more
> - [C Foundations: Pointers and Memory Allocation - Learning C with Pebble](https://pebble.gitbooks.io/learning-c-with-pebble/content/chapter08.html)
> - [C Programming: Pointers and Memory Management - Coursera](https://www.coursera.org/learn/c-programming-pointers-and-memory-management)

## Related concepts
- [[Pointer]] — A value that points to where data lives in memory rather than holding the data itself.
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
