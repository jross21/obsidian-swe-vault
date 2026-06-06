---
title: "Architecture & Systems (MOC)"
tags: [moc]
category: "Architecture & Systems"
---

# Architecture & Systems

> Map of Content for the **Architecture & Systems** category — 71 concepts.

Back to [[Home]] · Browse the others from there.

## Concept
- [[Cloud computing]] — Renting computing resources (servers, storage, databases) over the internet on demand.
- [[Design pattern]] — A proven, reusable solution to a common software design problem.
- [[Distributed system]] — A system whose parts run on multiple networked computers acting as one.
- [[High availability]] — Designing systems to stay up despite failures.
- [[Horizontal vs vertical scaling]] — Horizontal adds more machines; vertical adds more power to one machine.
- [[IaaS]] — Cloud service tiers: Infrastructure, Platform, or Software as a Service (increasing managed-ness).
- [[Latency vs throughput]] — Latency is delay per request; throughput is how much work per unit time.
- [[Scalability]] — A system's ability to handle growth in load without breaking.
- [[Single point of failure]] — One component whose failure takes down the whole system.
- [[Software architecture]] — The high-level structure of a system: its major parts and how they fit together.

## Pattern
- [[API gateway]] — A single entry point that routes requests to the right backend services.
- [[Event-driven architecture]] — A design where components react to events rather than calling each other directly.
- [[Message queue]] — A buffer where one service drops messages for another to process later.
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Monolith]] — An application built and deployed as one single, unified codebase.
- [[Serverless]] — Running code in the cloud without managing servers; you pay per execution.

## Trade-off
- [[Monolith vs microservices]] — Monolith = one unit (simple, fast to start); microservices = many units (scalable, complex).

## Product
- [[AWS]] — The three major cloud providers (Amazon, Microsoft, Google).

## Infrastructure
- [[CDN]] — A network of global servers that cache content close to users.

## Design patterns
- [[Adapter pattern]] — Translating one interface into another so incompatible classes can work together.
- [[Builder pattern]] — Constructing a complex object step by step, separating construction from its representation.
- [[Command pattern]] — Wrapping an action and its data as an object, enabling queues, undo, and logging.
- [[Decorator pattern]] — Wrapping an object to add behavior dynamically without changing its class.
- [[Dependency injection]] — Giving a component the things it depends on from outside, instead of having it create them itself.
- [[Facade pattern]] — Providing a simple, unified interface over a complex subsystem.
- [[Factory pattern]] — A pattern where a dedicated function or class creates objects, hiding the messy details of how they're built.
- [[Observer pattern]] — A pattern where objects subscribe to another object and get notified automatically when it changes.
- [[Publish-subscribe]] — A messaging pattern where senders publish events and any interested subscribers receive them, without knowing each other.
- [[Repository pattern]] — A layer that abstracts data access so business code doesn't know about the database details.
- [[Singleton]] — A pattern that ensures a class has only one shared instance across the whole program.
- [[Strategy pattern]] — A pattern that lets you swap interchangeable algorithms at runtime behind a common interface.

## Patterns
- [[Backend for frontend]] — A dedicated backend tailored to one frontend's needs, instead of one generic API for all clients.
- [[CAP theorem]] — The rule that a distributed system can fully guarantee only two of: Consistency, Availability, and Partition tolerance.
- [[Idempotency]] — A property where doing the same operation many times has the same effect as doing it once.
- [[Service mesh]] — An infrastructure layer that handles service-to-service networking, security, and observability.
- [[Sidecar]] — A helper container deployed alongside a main service to add features like logging or proxying.
- [[Strangler fig pattern]] — Gradually replacing a legacy system by routing pieces of it to new code until the old one is gone.

## Cloud
- [[Auto-scaling]] — Automatically adding or removing servers based on current demand to balance cost and performance.

## More concepts
- [[Consistency]]
- [[FaaS]]
- [[Redundancy]]

## Distributed systems
- [[Consensus algorithm]] — A method for many machines to agree on a single value or order of events despite failures.
- [[CRDT]] — Conflict-free Replicated Data Type: a structure that merges concurrent edits without conflicts.
- [[Eventual consistency]] — A guarantee that replicas will converge to the same value given enough time, not instantly.
- [[Leader election]] — The process by which distributed nodes pick one node to coordinate work.
- [[Paxos]] — A foundational but famously tricky consensus algorithm for agreement among unreliable machines.
- [[Quorum]] — The minimum number of nodes that must agree for a distributed operation to count as successful.
- [[Raft]] — A understandable consensus algorithm that elects a leader to keep replicas in sync.
- [[Saga pattern]] — Managing a multi-service transaction as a sequence of local steps with compensating undo actions.
- [[Split-brain]] — A failure where a cluster splits into groups that each think they're in charge, risking data divergence.
- [[Two-phase commit]] — A protocol to commit a transaction across multiple systems atomically, with a prepare then commit step.

## Principles
- [[Cohesion]] — How focused a module is on a single purpose; high cohesion is a sign of good design.
- [[Coupling]] — How dependent one module is on another; loose coupling is easier to change and test.
- [[Dependency inversion principle]] — Depend on abstractions, not concrete implementations, so high-level code isn't coupled to details.
- [[Interface segregation principle]] — Prefer many small, specific interfaces over one large, general-purpose one.
- [[KISS]] — Keep It Simple, Stupid: prefer the simplest design that works.
- [[Liskov substitution principle]] — Subtypes must be usable anywhere their base type is expected, without breaking behavior.
- [[Open-closed principle]] — Software should be open to extension but closed to modification.
- [[Separation of concerns]] — Splitting a program into distinct parts that each handle one aspect of the problem.
- [[Single responsibility principle]] — The idea that a class or module should have one, and only one, reason to change.
- [[SOLID]] — A memorable set of five object-oriented design principles for maintainable, flexible code.
- [[YAGNI]] — You Aren't Gonna Need It: don't build features until they're actually required.

## Architecture styles
- [[Clean architecture]] — An architecture that keeps business rules at the center, independent of frameworks, UI, and databases.
- [[CQRS]] — Command Query Responsibility Segregation: separating the read model from the write model.
- [[Domain-driven design]] — Designing software around the real-world business domain and a shared language with experts.
- [[Event sourcing]] — Storing state as a log of events rather than just the current snapshot, so you can replay history.
- [[Hexagonal architecture]] — A 'ports and adapters' design that isolates core logic from external systems behind interfaces.
- [[Layered architecture]] — Organizing code into stacked layers (presentation, business, data) that each talk only to the one below.

## Resilience
- [[Bulkhead]] — Isolating resources so a failure in one part can't sink the whole system, like ship compartments.
- [[Circuit breaker]] — A pattern that stops calling a failing service for a while, letting it recover and failing fast meanwhile.
- [[Retry and backoff]] — Retrying a failed operation with growing delays to avoid hammering a struggling system.

