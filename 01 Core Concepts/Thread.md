---
title: "Thread / process"
aliases: ["process", "Thread / process"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Thread

> [!abstract] In a nutshell
> A process is a running program with its own memory; a thread is a lighter unit of work inside a process.

## What it is
A process is a running instance of a program. The operating system gives each process its own private chunk of memory and its own resources, kept walled off from other processes so they can't accidentally read or corrupt each other's data.

A thread is a smaller unit of execution that lives inside a process. A single process can have many threads, and those threads share the process's memory. This makes threads lightweight and great for doing several things at once within one program — but the shared memory also means they can interfere with each other if you're not careful.

Think of a process as an office building with its own locked entrance and its own supplies. The threads are the employees working inside that building — they all share the same supply closet and meeting rooms. Different buildings (processes) keep to themselves, but coworkers (threads) in one building share everything, which is efficient but requires coordination.

> [!tip] Why it matters
> - Understanding them is key to [[Concurrency]] and performance — threads let one program do multiple things at once, and processes isolate programs from each other.
> - It explains real behavior you see: each browser tab often runs as its own process, so one crashing tab doesn't take down the others.
> - It informs design choices: shared-memory threads are fast but risky; separate processes are safer but heavier to create and communicate between.

## Example
A web browser is a clear illustration:

- Each tab runs as a separate **process**, so a crash in one tab doesn't kill the whole browser.
- Inside a single tab, multiple **threads** handle rendering, running scripts, and responding to clicks at the same time.

## Diagram
```mermaid
flowchart TB
    OS[Operating system] --> P1[Process A own memory]
    OS --> P2[Process B own memory]
    P1 --> T1[Thread 1]
    P1 --> T2[Thread 2]
    P1 --> Mem[Shared memory of Process A]
    T1 --> Mem
    T2 --> Mem
```

> [!warning] Common pitfalls
> - Assuming threads run truly in parallel by default — that depends on the language, runtime, and number of [[CPU]] cores ([[Parallelism]] vs [[Concurrency]]).
> - Letting multiple threads change the same shared data without coordination, causing race conditions and unpredictable bugs.
> - Spawning far more threads or processes than the hardware can handle, which adds overhead instead of speeding things up.

## Review
What is the difference between a process and a thread?::A process is a running program with its own private memory; a thread is a lighter unit of execution inside a process, and threads in one process share that process's memory. #flashcard
Why are threads efficient but risky?::They share the process's memory (lightweight, fast to communicate), but that shared memory means they can interfere with each other and cause race conditions without coordination. #flashcard
Why does one crashing browser tab usually not take down the others?::Each tab often runs as its own separate process, so its memory is isolated from the rest. #flashcard

> [!info]- Learn more
> - [Process vs Thread - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/difference-between-process-and-thread/)
> - [Processes vs. Threads - Computer Systems Fundamentals](https://w3.cs.jmu.edu/kirkpams/OpenCSF/Books/csf/html/ProcVThreads.html)

## Related concepts
- [[Concurrency]] — Structuring a program so multiple tasks make progress in overlapping time periods.
- [[Parallelism]] — Actually running multiple tasks at the same instant on multiple CPU cores.
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
