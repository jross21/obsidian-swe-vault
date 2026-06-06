---
title: "Memory management"
aliases: ["Memory"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Memory management

> [!abstract] In a nutshell
> How a program reserves and frees the RAM it uses while running.

## What it is
Every running program needs space in the computer's memory (RAM) to hold its data — variables, lists, objects, and so on. Memory management is the work of asking for that space when you need it (allocating) and giving it back when you're done (freeing) so it can be reused by something else.

Some languages make you do this by hand, explicitly requesting and releasing memory. Others handle it automatically for you through [[Garbage collection]], cleaning up space you're no longer using. Either way, the goal is the same: use only as much memory as you need, and don't hold onto it after you're finished.

Think of memory like tables at a busy restaurant. When guests arrive, the host assigns them a table (allocation). When they leave, the table is cleared so new guests can use it (freeing). If staff forget to clear empty tables, the restaurant fills up with phantom reservations and turns away real customers — that's a memory leak.

> [!tip] Why it matters
> - Mistakes cause real problems: leaks slowly eat up RAM until the program slows or crashes, and freeing memory too early causes corruption and bugs.
> - Efficient memory use keeps programs fast and lets them run on devices with limited RAM, like phones.
> - It shapes how languages feel to use: manual control (like C) gives power and risk; automatic control (via [[Garbage collection]]) trades some control for safety.

## Example
In a manual-memory language like C, you reserve and release memory yourself:

```c
int *data = malloc(100 * sizeof(int));  // reserve space
// ... use data ...
free(data);                              // give it back
```

Forget the `free`, and that memory stays reserved forever — a classic leak.

> [!warning] Common pitfalls
> - Memory leaks: allocating memory and never freeing it, so usage climbs until the program dies.
> - Use-after-free: freeing memory and then still using a [[Pointer]] to it, leading to crashes or corrupted data.
> - Assuming [[Garbage collection]] means you never have to think about memory — you can still leak by holding references you no longer need.

## Review
What are the two core jobs of memory management?::Allocating memory (asking for space when you need it) and freeing it (giving it back when done) so it can be reused. #flashcard
What is a memory leak?::Allocating memory and never freeing it, so usage climbs over time until the program slows or crashes. #flashcard
Does garbage collection mean you never have to think about memory?::No — you can still leak by holding references to data you no longer need. #flashcard

> [!info]- Learn more
> - [Memory leak - Wikipedia](https://en.wikipedia.org/wiki/Memory_leak)
> - [Fundamentals of garbage collection - Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/standard/garbage-collection/fundamentals)

## Connections
prerequisite:: [[Stack]]

## Related concepts
- [[Garbage collection]] — Automatic cleanup of memory no longer in use, done by the runtime.
- [[Pointer]] — A value that points to where data lives in memory rather than holding the data itself.
- [[Stack]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
