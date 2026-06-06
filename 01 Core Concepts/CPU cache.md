---
title: "CPU cache"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: intermediate
---

# CPU cache

> [!abstract] In a nutshell
> Tiny, ultra-fast memory built into the processor that stores recently used data so the CPU can avoid slow trips to main memory.

## What it is
A CPU spends a lot of its time waiting for data. Main memory (RAM) is fast by human standards, but to a processor running billions of operations per second, fetching from RAM feels painfully slow. The **CPU cache** is a small chunk of much faster memory sitting right next to the processor cores that keeps copies of the data the CPU has used most recently.

When the CPU needs a piece of data, it checks the cache first. If the data is there, that is a **cache hit** and the work continues almost instantly. If it is not, that is a **cache miss**, and the CPU has to go all the way out to RAM, which takes much longer. Caches come in levels: L1 is the smallest and fastest (one per core), L2 is bigger and a little slower, and L3 is the largest and shared across all cores.

Think of a chef in a kitchen. The ingredients on the cutting board right in front of them are the L1 cache: instantly reachable. The fridge nearby is L2. The pantry across the room is L3. The grocery store is RAM. A good chef keeps what they need close at hand so they rarely have to walk to the store.

> [!tip] Why it matters
> - Cache is one of the biggest reasons modern processors are fast; without it, the CPU would constantly stall waiting for RAM.
> - Writing **cache-friendly** code (accessing data in predictable, contiguous order) can make programs several times faster.
> - It explains why iterating over an array is usually much faster than chasing pointers all over memory.

## Example
```c
// Cache-friendly: walks memory in order, so each cache line fetch is reused.
long sum = 0;
for (int i = 0; i < N; i++)
    sum += data[i];

// Cache-UNfriendly version of a 2D array (column-major access in a
// row-major language) jumps around memory and causes far more cache misses:
for (int col = 0; col < N; col++)
    for (int row = 0; row < N; row++)
        sum += grid[row][col];
```
The first loop touches memory sequentially, so each fetched cache line is fully used; the column-major loop keeps jumping, wasting most of every fetch.

## Diagram
```mermaid
flowchart LR
    CPU[CPU core] --> L1[L1 cache - tiny, fastest]
    L1 -->|miss| L2[L2 cache - bigger]
    L2 -->|miss| L3[L3 cache - shared]
    L3 -->|miss| RAM[Main memory RAM - slow]
```

> [!warning] Common pitfalls
> - Assuming all memory access costs the same; a cache miss can be tens or hundreds of times slower than a hit.
> - Ignoring **locality**: scattering related data across memory hurts cache performance even if the algorithm looks efficient on paper.
> - Confusing CPU cache with application-level caching (like a Cache of database results); they share the idea but live at very different layers.

## Review
What is a cache hit?::When the data the CPU needs is already in the cache, so it is retrieved very quickly. #flashcard
Why is L1 cache smaller than L3?::Smaller memory can be made faster and placed closest to the core; speed is traded for capacity as you move outward. #flashcard
Why does sequential array access tend to be fast?::It uses memory locality, so each fetched cache line is fully reused before the next fetch. #flashcard

## Related concepts
- Cache — the general idea of storing copies of data for fast reuse
- RAM — the slower main memory the cache shields the CPU from
- [[Latency]] — the delay cache exists to reduce
- Locality of reference — the access pattern that makes caches effective
- Memory hierarchy — the layered speed/size tradeoff caches are part of

> [!info]- Learn more
> - [CPU cache - Wikipedia](https://en.wikipedia.org/wiki/CPU_cache)
> - [L1, L2, and L3 Cache: What's the Difference? (How-To Geek)](https://www.howtogeek.com/891526/l1-vs-l2-vs-l3-cache/)
> - [CPU Cache Basics (DEV Community)](https://dev.to/larapulse/cpu-cache-basics-57ej)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
