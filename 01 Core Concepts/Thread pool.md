---
title: "Thread pool"
aliases: []
tags: ["core-concepts/concurrency", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Concurrency"
status: new
level: advanced
---

# Thread pool

> [!abstract] In a nutshell
> A reusable set of worker threads that take jobs from a queue, avoiding the cost of creating threads repeatedly.

## What it is
A thread pool is a group of pre-made worker threads kept ready to do work. Instead of creating a brand-new [[Thread]] every time a task arrives — and throwing it away when the task is done — you submit the task to the pool, and an idle worker picks it up. When the worker finishes, it doesn't die; it goes back to waiting for the next job.

Tasks usually wait in a [[Queue]]. If every worker is busy, new tasks line up until a worker frees up. This also caps how many things run at once, which keeps the system from being overwhelmed.

Picture a small team of cashiers at a store. You don't hire and fire a cashier for every customer — that would be absurdly wasteful. You keep a fixed crew, customers form a line, and whichever cashier is free serves the next person. The cashiers are the worker threads; the line is the task queue.

> [!tip] Why it matters
> - Creating and destroying threads is expensive; reusing them is much faster for many short tasks.
> - It limits the number of concurrent threads, protecting against running out of memory or CPU.
> - It is the standard backbone for web servers, background job runners, and parallel processing.

## Example
```python
from concurrent.futures import ThreadPoolExecutor

# A pool of 4 reusable workers.
with ThreadPoolExecutor(max_workers=4) as pool:
    results = pool.map(download, urls)  # 100 URLs, but only 4 run at a time
```
Even with 100 URLs, at most 4 downloads happen concurrently; workers are reused as each finishes.

## Diagram
```mermaid
flowchart LR
    subgraph Queue
        T1[Task 1]
        T2[Task 2]
        T3[Task 3]
    end
    Queue --> W1[Worker 1]
    Queue --> W2[Worker 2]
    W1 -->|done, idle again| Queue
    W2 -->|done, idle again| Queue
```

> [!warning] Common pitfalls
> - Setting the pool size too high (thrashing) or too low (idle CPU); the right number depends on whether work is CPU-bound or I/O-bound.
> - Submitting a task that blocks forever, starving the pool so other tasks never run.
> - Tasks that depend on each other can [[Deadlock]] if they all wait while filling every worker.
> - Forgetting to shut the pool down, leaving threads alive and the program hanging.

## Review
What problem does a thread pool solve::It avoids the repeated cost of creating and destroying threads for each task. #flashcard
What happens when all workers in a pool are busy::New tasks wait in a queue until a worker becomes free. #flashcard
What does the pool size control::The maximum number of tasks that run concurrently. #flashcard

## Related concepts
- [[Thread]] — the unit of execution that a pool reuses.
- [[Queue]] — where pending tasks wait for a free worker.
- [[Concurrency]] — the broader goal a thread pool helps achieve.
- [[Async]] — an alternative concurrency model often used for I/O-bound work.
- [[Race condition]] — a risk when pooled tasks share mutable data.

> [!info]- Learn more
> - [Thread pool - Wikipedia](https://en.wikipedia.org/wiki/Thread_pool)
> - [Thread Pool in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/thread-pools-java/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
