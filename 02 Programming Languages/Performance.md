---
title: "Performance"
aliases: []
tags: ["programming-languages/more-concepts", "type/language", "topic/performance"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Performance

> [!abstract] In a nutshell
> How fast and efficiently software runs, usually measured by how quickly it responds and how much work it can handle.

## What it is
Performance is about how well a program uses time and resources. Two of the most important measures are **latency** (how long a single operation takes, like the delay from clicking a button to seeing a result) and **throughput** (how much work the system handles over time, like requests served per second). A fast, efficient program has low latency and high throughput while using reasonable amounts of memory and CPU.

Performance also depends on choices in code and design: the [[Algorithm]] you pick, how much data you move around, whether you reuse results with [[Caching]], and how you handle slow tasks. Small inefficiencies can stay invisible with little data and then become painful as usage grows.

Think of a coffee shop. Latency is how long one customer waits for their drink; throughput is how many drinks the shop serves per hour. You can speed up one order (latency) or add more baristas and machines to serve more people at once (throughput) — and the two goals sometimes pull against each other.

> [!tip] Why it matters
> - **User experience:** slow responses frustrate users and drive them away.
> - **Cost:** efficient software needs fewer servers, lowering the bill.
> - **Scale:** good performance lets a system grow with more users without falling over.
> - It is often a trade-off: optimizing latency and throughput can require different designs.

## Example
```text
Latency:    user clicks -> result shown in 120 ms
Throughput: server handles 5,000 requests per second
```
Adding a cache might cut latency to 30 ms and let the same server handle far more requests.

## Diagram
```mermaid
flowchart LR
  R[Request] --> P[Processing]
  P --> Resp[Response]
  P -.measured by.-> L[Latency: time per request]
  P -.measured by.-> T[Throughput: requests per second]
```

> [!warning] Common pitfalls
> - **Premature optimization:** tuning code that is not actually slow wastes effort and adds complexity.
> - **Guessing instead of measuring:** without profiling, you often optimize the wrong thing.
> - **Ignoring scale:** code that is fine with 10 records can crawl with 10 million.
> - Confusing latency and throughput — improving one can hurt the other.

## Review
What is the difference between latency and throughput?::Latency is the time for one operation; throughput is how much work the system handles over time. #flashcard
Why is "measure before optimizing" important?::Without profiling you tend to optimize code that is not the real bottleneck, wasting effort. #flashcard
Name one common way to improve performance.::Caching results so frequent requests are served from memory instead of recomputed. #flashcard

## Connections
prerequisite:: [[Algorithm]]

## Related concepts
- [[Algorithm]] — the chosen approach hugely affects speed.
- [[Big O notation]] — describes how cost grows with input size.
- [[Caching]] — reuse results to cut latency and load.
- [[Scalability]] — handling more work as demand grows.
- [[Concurrency]] — doing multiple things at once to boost throughput.

> [!info]- Learn more
> - [Latency and Throughput in System Design (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/latency-in-system-design/)
> - [Difference Between Latency and Throughput in System Design](https://www.systemdesignhandbook.com/blog/difference-between-latency-and-throughput-in-system-design/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
