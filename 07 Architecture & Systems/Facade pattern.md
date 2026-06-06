---
title: "Facade pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Facade pattern

> [!abstract] In a nutshell
> Providing a simple, unified interface over a complex subsystem.

## What it is
The facade pattern puts a simple front door on a complicated set of parts. Instead of forcing callers to learn and coordinate many classes, you give them one object, the facade, with a few easy methods. The facade knows how to talk to all the messy internal pieces and hides that complexity behind a clean interface.

The callers don't need to understand the steps, the ordering, or which class does what. They just call something like `placeOrder()` and trust the facade to handle the rest. Inside, the facade might call five different subsystems in the right sequence, but none of that leaks out.

Think of a universal remote for a home theater. To watch a movie, you'd normally have to turn on the TV, switch the input, power up the receiver, dim the lights, and start the player. The remote's single "Watch Movie" button does all of that for you. You press one button; behind the scenes, it orchestrates every device.

> [!tip] Why it matters
> - It shields callers from complexity, so they don't need to know how the internals work.
> - It reduces coupling: code depends on the simple facade, not on dozens of moving parts.
> - It makes a subsystem far easier to learn and use, lowering the ramp-up for new developers.
> - It gives you a single place to coordinate steps that must happen in a specific order.

## Example
An order system has separate inventory, payment, and shipping subsystems. A facade wraps them in one call.

```java
class OrderFacade {
    void placeOrder(Cart cart) {
        inventory.reserve(cart);
        payment.charge(cart);
        shipping.schedule(cart);
    }
}

// Caller only sees:
orderFacade.placeOrder(cart);
```

The caller does not touch inventory, payment, or shipping directly; the facade orchestrates all three.

## Diagram
```mermaid
flowchart TD
    C[Client] --> F[Order facade]
    F --> A[Inventory subsystem]
    F --> B[Payment subsystem]
    F --> D[Shipping subsystem]
```

> [!warning] Common pitfalls
> - Letting the facade grow into a "god object" that does far too much.
> - Hiding subsystems so completely that advanced callers can't access features they need.
> - Putting real business logic in the facade; it should coordinate, not become the whole app.
> - Confusing it with the [[Adapter pattern]]; a facade simplifies, an adapter converts an interface.

## Review
What does a facade provide over a complex subsystem?::A single, simplified interface that hides the subsystem's internal complexity from callers. #flashcard
How does a facade reduce coupling?::Callers depend only on the simple facade instead of on many internal classes. #flashcard
How is a facade different from an adapter?::A facade simplifies a whole subsystem; an adapter converts one interface into another expected one. #flashcard

## Related concepts
- [[Adapter pattern]] — also wraps things, but converts an interface rather than simplifying
- [[Decorator pattern]] — wraps to add behavior, not to simplify access
- [[Backend for frontend]] — a service-level facade tailored to a client
- [[Abstraction]] — the general idea of hiding detail behind a simpler view
- [[Coupling]] — what a facade helps reduce

> [!info]- Learn more
> - [Facade (Refactoring Guru)](https://refactoring.guru/design-patterns/facade)
> - [Facade pattern (Wikipedia)](https://en.wikipedia.org/wiki/Facade_pattern)
> - [Facade Design Pattern (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/facade-design-pattern-introduction/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
