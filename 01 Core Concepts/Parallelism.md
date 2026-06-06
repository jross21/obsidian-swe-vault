---
title: "Parallelism"
aliases: []
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Parallelism

> [!abstract] In a nutshell
> Actually running multiple tasks at the same instant on multiple CPU cores.

## What it is
Parallelism is when a computer genuinely does several things at the very same moment by spreading the work across multiple processing units — typically the cores of a [[CPU]]. Each core handles a chunk of the work simultaneously, so a job that would take a long time on one core can finish faster when split across many.

This is different from [[Concurrency]]: concurrency is about structuring a program to juggle many tasks (possibly on a single core), while parallelism is about literally executing them at the same instant on separate hardware. You can have one without the other, but they often work together.

Think of painting a long fence. One person painting it alone is slow. Hand a brush to eight people and assign each a section, and the whole fence gets painted in roughly an eighth of the time — because all eight are painting at the exact same moment. That simultaneous effort is parallelism.

> [!tip] Why it matters
> - It speeds up heavy, divisible work — like processing large datasets, rendering video, or scientific computing — by using all available cores.
> - Modern computers have many cores, so parallelism is how software actually takes advantage of the hardware you already own.
> - It only helps for work that can be split into independent pieces; tasks that depend on each other can't simply be run side by side.

## Example
Processing image tiles across 8 cores: split the image into 8 regions and process each on its own core at the same time.

```python
from multiprocessing import Pool

with Pool(8) as pool:
    results = pool.map(process_tile, tiles)  # 8 tiles processed at once
```

Each core works on its tile simultaneously, so the whole image finishes far faster.

> [!warning] Common pitfalls
> - Confusing parallelism with [[Concurrency]] — running truly at once versus structuring to juggle tasks.
> - Expecting linear speedup; overhead from splitting and combining work, plus parts that can't be parallelized, limit the gains.
> - Trying to parallelize tasks that share and modify the same data, which reintroduces race conditions and coordination headaches.

## Review
What is parallelism?::Genuinely running several tasks at the very same moment by spreading work across multiple processing units, typically CPU cores. #flashcard
What kind of work benefits from parallelism?::Heavy work that can be split into independent pieces; tasks that depend on each other can't simply run side by side. #flashcard
Why don't you usually get linear speedup from parallelism?::Overhead from splitting and combining work, plus parts that can't be parallelized, limit the gains. #flashcard

> [!info]- Learn more
> - [Difference between Concurrency and Parallelism - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/difference-between-concurrency-and-parallelism/)
> - [Parallelism vs. Concurrency - Computer Systems Fundamentals](https://w3.cs.jmu.edu/kirkpams/OpenCSF/Books/csf/html/ParVConc.html)

## Connections
prerequisite:: [[CPU]]

## Related concepts
- [[Concurrency]] — Structuring a program so multiple tasks make progress in overlapping time periods.
- [[Thread]] — A process is a running program with its own memory; a thread is a lighter unit of work inside a process.
- [[CPU]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
