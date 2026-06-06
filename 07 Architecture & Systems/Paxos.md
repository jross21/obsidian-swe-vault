---
title: "Paxos"
aliases: []
tags: ["architecture/distributed-systems", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Distributed systems"
status: new
level: advanced
---

# Paxos

> [!abstract] In a nutshell
> A foundational but famously tricky consensus algorithm for agreement among unreliable machines.

## What it is
Paxos is a [[Consensus algorithm]]: a protocol that lets a group of machines agree on a single value even when some of them crash or messages get lost. It was described by Leslie Lamport in 1989 and named after a fictional Greek island parliament, and it is the theoretical foundation that most later algorithms build on.

Paxos splits the work into three roles. **Proposers** suggest values, **acceptors** vote on them, and **learners** find out the final result. The clever core idea is that a majority "represents the whole": if more than half of the acceptors agree on a value, that value wins, because any two majorities must overlap on at least one machine. This overlap is what stops two different values from both being chosen.

Picture a committee where any motion needs more than half the members to sign off. Because every winning vote shares at least one member with every other possible winning vote, the committee can never accidentally approve two contradictory motions, even if some members are out sick.

> [!tip] Why it matters
> - It proves that reliable agreement is possible on top of unreliable networks, which underpins distributed databases and coordination systems.
> - It is the ancestor of nearly every modern consensus design, including [[Raft]].
> - Variants like Multi-Paxos power real systems such as Google Chubby and Spanner.
> - It guarantees safety (never two answers) as long as a [[Quorum]] is reachable.

## Example
Five acceptors must agree on a value. A proposer first asks for permission with a proposal number, then, once a majority promise to consider it, sends the actual value.

```text
Phase 1 (prepare):  Proposer -> "Will you consider proposal #4?"
                    3 of 5 acceptors -> "Yes, promise"
Phase 2 (accept):   Proposer -> "Accept value = X for #4"
                    3 of 5 acceptors -> "Accepted"
Result: X is chosen (majority accepted it)
```

## Diagram
```mermaid
sequenceDiagram
    participant Pr as Proposer
    participant A as Acceptors (majority)
    Pr->>A: Prepare proposal number n
    A-->>Pr: Promise not to accept lower
    Pr->>A: Accept value for n
    A-->>Pr: Accepted
    Pr->>Pr: Value is chosen
```

> [!warning] Common pitfalls
> - Underestimating its difficulty. Basic Paxos only chooses one value; real systems need Multi-Paxos, which is notoriously hard to implement correctly.
> - Confusing the proposal *number* with the chosen *value*. Numbers order proposals; the value is the agreed data.
> - Assuming progress is guaranteed. Two dueling proposers can keep interrupting each other (livelock); a single elected leader avoids this.
> - Reaching for Paxos when [[Raft]] would be far easier to build and reason about.

## Review
Who created Paxos and what is it named after?::Leslie Lamport; named after a fictional parliament on the Greek island of Paxos. #flashcard
What are the three roles in Paxos?::Proposers, acceptors, and learners. #flashcard
Why does a majority guarantee a single chosen value?::Any two majorities must overlap on at least one acceptor, preventing two conflicting choices. #flashcard

## Related concepts
- [[Consensus algorithm]] — the general category Paxos belongs to.
- [[Raft]] — a deliberately simpler alternative inspired by Paxos.
- [[Quorum]] — the majority Paxos relies on for its safety guarantee.
- Fault tolerance — Paxos keeps agreement possible despite failures.
- [[Replication]] — Multi-Paxos is commonly used to replicate a log of operations.

> [!info]- Learn more
> - [Paxos (computer science) — Wikipedia](https://en.wikipedia.org/wiki/Paxos_(computer_science))
> - [PAXOS Consensus Algorithm (GeeksforGeeks)](https://www.geeksforgeeks.org/computer-networks/paxos-consensus-algorithm/)
> - [Paxos Made Simple — Leslie Lamport (PDF)](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
