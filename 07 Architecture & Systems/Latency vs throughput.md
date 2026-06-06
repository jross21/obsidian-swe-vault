---
title: "Latency vs throughput"
aliases: []
tags: ["architecture/concept", "type/concept", "topic/performance"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Latency vs throughput

> [!abstract] In a nutshell
> Latency is how long a single request takes; throughput is how much work the system gets done per unit of time.

## What it is
Latency and throughput are the two main ways to measure how a system performs, and they answer different questions. Latency asks "how long until I get one answer?" — it's the delay between making a request and getting a response, usually measured in milliseconds. Throughput asks "how much can we handle?" — it's the amount of work completed over time, like requests per second or items processed per minute.

These two are related but not the same, and improving one doesn't automatically improve the other. A system can have low latency (each request is snappy) but low throughput (it can only handle a few at once), or high throughput (it processes tons of work) while individual requests still feel slow.

Picture a highway. Latency is how long it takes one car to drive from A to B. Throughput is how many cars can get through per hour. A wider highway (more lanes) raises throughput — more cars at once — but it doesn't make any single car's trip faster. A higher speed limit lowers latency for each car but doesn't add lanes.

> [!tip] Why it matters
> - They're the two core dimensions you tune when optimizing [[Performance]].
> - The right one to focus on depends on the goal: a chat app cares about latency (instant replies), a batch data job cares about throughput (lots of records done quickly).
> - Confusing them leads to optimizing the wrong thing and wasting effort.

## Example
A web API responds in 50 milliseconds (latency) and can serve 10,000 requests per second (throughput). Adding more servers can raise throughput to 50,000/sec while each request still takes 50ms — more total capacity, same per-request speed.

> [!warning] Common pitfalls
> - Assuming faster latency always means higher throughput — they're separate measurements.
> - Reporting only the average latency; a few very slow requests (the "tail") can hurt users badly even if the average looks fine.
> - Maxing out throughput so high that the system gets congested and latency suddenly spikes.

## Review
What question does latency answer versus what question does throughput answer?::Latency answers "how long until I get one answer?" (delay per request); throughput answers "how much work can we handle?" (work completed per unit of time). #flashcard
Does improving one of latency or throughput automatically improve the other?::No — they are separate measurements; a system can have low latency but low throughput, or high throughput while individual requests are still slow. #flashcard
Why is reporting only average latency misleading?::A few very slow "tail" requests can badly hurt users even when the average looks fine. #flashcard

> [!info]- Learn more
> - [Throughput vs Latency - AWS](https://aws.amazon.com/compare/the-difference-between-throughput-and-latency/)
> - [Difference Between Latency and Throughput - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/difference-between-latency-and-throughput/)

## Related concepts
- [[Performance]]
- [[Scalability]] — A system's ability to handle growth in load without breaking.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
