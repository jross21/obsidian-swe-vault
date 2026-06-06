---
title: "Hexagonal architecture"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: advanced
---

# Hexagonal architecture

> [!abstract] In a nutshell
> A 'ports and adapters' design that isolates core logic from external systems behind interfaces.

## What it is
Hexagonal architecture, also called "ports and adapters," puts your application's core logic in the middle and surrounds it with a clear boundary. The core never talks directly to the outside world. Instead it defines **ports** (interfaces describing what it needs or offers), and **adapters** plug into those ports to connect the real world: a web controller, a database driver, a test script, a message queue.

The big payoff is symmetry. The same core can be driven by a user clicking a button, an automated test, or a batch job, and it can store data in a real database or a fake in-memory one for testing. Nothing in the core changes when you swap an adapter.

Imagine a power outlet on the wall (a port). Your laptop, a lamp, and a phone charger (adapters) all plug into the same standard shape. The wall doesn't care which device you plug in, and the device doesn't care about the wiring behind the wall. Hexagonal architecture gives your code those standard outlets.

> [!tip] Why it matters
> - Test your core logic with fake adapters, no real database or network needed.
> - Swap technologies (REST to gRPC, MySQL to Postgres) by writing a new adapter.
> - Keep business logic free of UI and framework clutter, so it stays readable.
> - Support multiple entry points (web, CLI, queue) into the same logic.

## Example
A port is just an interface the core owns; an adapter implements it.

```java
// Port (defined by the core)
interface OrderRepository {
    void save(Order order);
}

// Adapter (lives outside, plugs into the port)
class PostgresOrderRepository implements OrderRepository {
    public void save(Order order) { /* SQL here */ }
}
```

The core calls `OrderRepository.save(...)` and never knows Postgres exists. A test can pass an in-memory implementation instead.

## Diagram
```mermaid
flowchart LR
    UI["Web UI Adapter"] --> PortIn["Driving Port"]
    Test["Test Adapter"] --> PortIn
    PortIn --> Core["Application Core"]
    Core --> PortOut["Driven Port"]
    PortOut --> DB["Database Adapter"]
    PortOut --> Queue["Message Queue Adapter"]
```

> [!warning] Common pitfalls
> - Thinking the "hexagon" shape is meaningful; it just signals multiple sides, not six layers.
> - Putting business logic inside adapters instead of the core, defeating the isolation.
> - Letting the core import adapter or framework types, which reverses the dependency.
> - Creating ports for everything, even trivial code, adding interfaces with no real benefit.

## Review
What are the two halves of "ports and adapters"?::Ports are interfaces the core defines; adapters are implementations that plug into them. #flashcard
Why is hexagonal architecture great for testing?::You can plug a fake in-memory adapter into a port and run the core with no real database or network. #flashcard
Who invented hexagonal architecture?::Alistair Cockburn, who later renamed it "ports and adapters." #flashcard

## Related concepts
- [[Clean architecture]] — a very similar inward-dependency design.
- [[Dependency injection]] — how adapters get supplied to the core.
- [[Interface]] — the building block of a port.
- Loose coupling — the property ports and adapters create.
- [[Domain-driven design]] — frequently used to model the core inside the hexagon.

> [!info]- Learn more
> - [hexagonal-architecture — Alistair Cockburn](https://alistair.cockburn.us/hexagonal-architecture)
> - [Hexagonal architecture (software) — Wikipedia](https://en.wikipedia.org/wiki/Hexagonal_architecture_(software))
> - [Hexagonal architecture pattern — AWS Prescriptive Guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/hexagonal-architecture.html)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
