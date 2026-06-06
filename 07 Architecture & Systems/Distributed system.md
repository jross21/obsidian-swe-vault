---
title: "Distributed system"
aliases: []
tags: ["architecture/concept", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: advanced
---

# Distributed system

> [!abstract] In a nutshell
> A system whose parts run on several networked computers that coordinate to act as one.

## What it is
A distributed system is software that runs across many separate computers instead of just one, with those machines talking to each other over a network to behave like a single coherent system. From the outside it looks like one app; under the hood, the work is spread across dozens, hundreds, or thousands of machines.

This design lets systems handle far more load and keep working even when individual machines fail — but it introduces genuinely hard problems. The computers can't share memory directly, messages between them can be slow or lost, and they can disagree about the current state of things. Keeping everyone in sync (see [[Consistency]]) is one of the central challenges.

Imagine a restaurant kitchen during a rush. No single chef can cook every dish, so the work is split among many cooks who must constantly communicate — "table 5's appetizers are up," "we're out of salmon" — to deliver a coherent meal. If one cook is slow or mishears an order, the whole table's food can fall out of sync. A distributed system is that kitchen, scaled to computers.

> [!tip] Why it matters
> - Most large modern systems (web services, social networks, banks) are distributed by necessity.
> - Distributing across machines is how you achieve [[Scalability]] and stay running through failures.
> - It introduces hard problems — network delays, partial failures, and disagreement between nodes — that you must design around.

## Example
A global web service runs identical copies of its code on servers in North America, Europe, and Asia, all reading from and writing to a shared, replicated database — so users everywhere get fast service and the system survives a whole region going offline.

> [!warning] Common pitfalls
> - Assuming the network is reliable and fast — it isn't; messages get delayed, dropped, or arrive out of order.
> - Expecting all machines to instantly agree on data; achieving consistency across nodes is genuinely hard.
> - Reaching for a distributed design too early, when a single, simpler machine would do the job fine.

## Review
What is a distributed system?::Software that runs across many separate networked computers which coordinate over a network to behave like a single coherent system. #flashcard
Why are distributed systems used despite their complexity?::They let a system handle far more load (scalability) and keep working even when individual machines fail. #flashcard
What is a key wrong assumption when designing distributed systems?::Assuming the network is reliable and fast — in reality messages get delayed, dropped, or arrive out of order, and nodes can disagree on state. #flashcard

> [!info]- Learn more
> - [Distributed computing - Wikipedia](https://en.wikipedia.org/wiki/Distributed_computing)
> - [Introduction to Distributed System - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/what-is-a-distributed-system/)
> - [What is a distributed system? - Atlassian](https://www.atlassian.com/microservices/microservices-architecture/distributed-architecture)

## Connections
prerequisite:: [[Scalability]], [[Consistency]]

## Related concepts
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Scalability]] — A system's ability to handle growth in load without breaking.
- [[Consistency]]

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
