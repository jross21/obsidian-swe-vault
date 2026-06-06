---
title: "Coupling"
aliases: []
tags: ["architecture/principles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Coupling

> [!abstract] In a nutshell
> How dependent one module is on another; loose coupling is easier to change and test.

## What it is
Coupling describes how tightly two parts of a program are tied to each other. If changing one module forces you to also change another, they are tightly coupled. If you can change one freely without touching the other, they are loosely coupled. Good design aims for loose coupling.

Tight coupling happens when one piece of code knows too much about the inner workings of another — it reaches into private details, depends on exact internal structures, or breaks the moment the other side is tweaked. Loose coupling means modules talk through clean, stable interfaces and don't care how the other side does its job internally.

Picture electrical appliances. A lamp that plugs into a standard wall socket is loosely coupled to the power grid — you can unplug it and plug in a toaster, no rewiring needed. A lamp soldered directly into the house wiring is tightly coupled: to change it, you'd have to rewire the wall. The socket is the clean interface that keeps things loose.

> [!tip] Why it matters
> - Loosely coupled modules can be changed, replaced, or upgraded independently.
> - They are far easier to test in isolation (you can swap in fakes).
> - They limit the blast radius of a bug or change.
> - Tight coupling makes code rigid, fragile, and scary to modify.

## Example
Tight vs loose coupling in code:

```python
# Tight: Order builds its own emailer; hard to swap or test
class Order:
    def confirm(self):
        SmtpEmailer().send("Order confirmed")

# Loose: Order accepts any notifier through an interface
class Order:
    def __init__(self, notifier):
        self.notifier = notifier
    def confirm(self):
        self.notifier.send("Order confirmed")
```

The loose version lets you pass in email, SMS, or a test fake without changing `Order`.

## Diagram
```mermaid
flowchart LR
    subgraph Tight
      A[Module A] --- B[Module B]
      A --- C[Module C]
      B --- C
    end
    subgraph Loose
      D[Module D] -->|interface| E[Module E]
      F[Module F] -->|interface| E
    end
```

> [!warning] Common pitfalls
> - Hidden coupling through shared global state or a shared database, even when code looks independent.
> - Chasing zero coupling — modules must talk somehow; the goal is *loose*, not *none*.
> - Adding so many interfaces and indirection that the code becomes hard to follow (Over-engineering).

## Review
- What is coupling?::A measure of how dependent one module is on another. #flashcard
- Why is loose coupling desirable?::It makes modules easier to change, replace, and test independently. #flashcard

## Related concepts
- [[Cohesion]] — its partner metric; aim for high cohesion and low coupling.
- [[Dependency injection]] — a common technique for loosening coupling.
- [[Separation of concerns]] — splitting concerns helps keep coupling low.
- [[Interface]] — the stable contract that lets modules stay loosely coupled.

> [!info]- Learn more
> - [Coupling (computer programming) — Wikipedia](https://en.wikipedia.org/wiki/Coupling_(computer_programming))
> - [Coupling and Cohesion — GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/software-engineering-coupling-and-cohesion/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
