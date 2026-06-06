---
title: "CPU"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# CPU

> [!abstract] In a nutshell
> The CPU (central processing unit) is the chip that acts as a computer's brain, fetching instructions and carrying out the arithmetic, logic, and decisions that make a program run.

## What it is
The CPU, or central processing unit, is the main chip inside a computer that actually executes the instructions of a program. Every calculation, comparison, and decision your software makes ultimately happens here. It does this by repeatedly fetching an instruction, figuring out what it means, doing it, and storing the result, a cycle that happens billions of times per second.

Inside, a CPU has a few key parts: the arithmetic-logic unit (ALU) that does the math and comparisons, registers that are tiny ultra-fast storage slots for the values being worked on right now, and a control unit that coordinates everything. Modern CPUs also have multiple cores, which are like several mini-CPUs in one chip so they can work on several tasks at the same time.

Think of the CPU as a fast short-order cook. Tickets (instructions) come in, the cook reads each one, grabs ingredients from the counter (registers and memory), prepares the dish (does the work), and plates the result. With multiple cooks (cores), more orders get done at once.

> [!tip] Why it matters
> - It's the component that runs your code, so its speed and number of cores directly affect how fast programs feel.
> - Understanding the fetch-decode-execute cycle helps you reason about performance, threading, and why some operations are cheap and others expensive.
> - Concepts like [[Concurrency]], [[Parallelism]], and caching all exist because of how CPUs are built.

## Example
A simplified view of the CPU's core loop in plain pseudo-code:
```text
loop forever:
    instruction = fetch(next_address)   # get instruction from memory
    decoded     = decode(instruction)   # work out what it means
    result      = execute(decoded)      # do the math/logic
    store(result)                       # write result back
```
This four-step cycle repeats billions of times a second, which is how a CPU runs entire programs from a stream of tiny steps.

## Diagram
```mermaid
flowchart LR
    M[Main memory RAM] --> F[Fetch instruction]
    F --> D[Decode instruction]
    D --> E[Execute in ALU]
    E --> S[Store result]
    S --> F
    R[Registers] --- E
```

> [!warning] Common pitfalls
> - Confusing the CPU with memory (RAM) or storage (disk); the CPU processes data, while RAM and disk hold it.
> - Assuming more cores always means faster; software has to be written to use multiple cores, and many tasks run on just one.
> - Thinking clock speed (GHz) is the only measure of speed; cache size, core count, and architecture matter just as much.

## Review
What does CPU stand for and what is its job?::Central Processing Unit; it executes a program's instructions (arithmetic, logic, control). #flashcard
Name the four steps of the basic CPU cycle.::Fetch, decode, execute, store. #flashcard
What is a CPU core?::An independent processing unit within the CPU; multiple cores let it run several tasks at once. #flashcard

## Related concepts
- Memory (RAM) — fast temporary storage the CPU reads instructions and data from
- [[Concurrency]] — handling multiple tasks, often by sharing CPU time
- [[Parallelism]] — doing work truly simultaneously, enabled by multiple cores
- Cache — small fast memory close to the CPU to speed up repeated access
- [[Machine code]] — the low-level instructions a CPU actually executes

> [!info]- Learn more
> - [Central processing unit - Wikipedia](https://en.wikipedia.org/wiki/Central_processing_unit)
> - [What is a Central Processing Unit (CPU)? - IBM](https://www.ibm.com/think/topics/central-processing-unit)
> - [Central Processing Unit (CPU) - GeeksforGeeks](https://www.geeksforgeeks.org/computer-science-fundamentals/central-processing-unit-cpu/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
