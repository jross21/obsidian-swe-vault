---
title: "Dependency inversion principle"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Dependency inversion principle

> [!abstract] In a nutshell
> Depend on abstractions, not concrete implementations, so high-level code isn't coupled to details.

## What it is
The Dependency Inversion Principle (DIP) — the "D" in [[SOLID]] — has two parts. First, high-level code (the important business logic) shouldn't depend directly on low-level details (like a specific database or email library). Both should depend on an abstraction, such as an [[Interface]]. Second, abstractions shouldn't depend on details — the details depend on the abstractions.

The word "inversion" refers to flipping the usual arrow of dependency. Normally high-level code reaches down and grabs a concrete low-level class. DIP inverts that: both sides point at a shared interface in the middle, so swapping the low-level implementation doesn't ripple up into the business logic.

Think of a wall outlet. Your lamp doesn't depend on one specific power plant — it depends on the standard socket "interface." Behind that socket the power could come from coal, solar, or wind, and your lamp neither knows nor cares. The socket is the abstraction both sides agree on. DIP asks you to wire your code through sockets like that.

> [!tip] Why it matters
> - High-level logic stays stable even when low-level details (database, API, library) change.
> - It enables easy testing: swap a real database for a fake one behind the same interface.
> - It produces loosely coupled, swappable components.
> - It's the foundation under [[Dependency injection]] and inversion-of-control frameworks.

## Example
```python
from abc import ABC, abstractmethod

# The abstraction both sides depend on
class MessageSender(ABC):
    @abstractmethod
    def send(self, msg: str): ...

# Low-level details depend on the abstraction
class EmailSender(MessageSender):
    def send(self, msg): print("email:", msg)

class SmsSender(MessageSender):
    def send(self, msg): print("sms:", msg)

# High-level code depends on the abstraction, not a concrete sender
class Notifier:
    def __init__(self, sender: MessageSender):
        self.sender = sender
    def alert(self, msg): self.sender.send(msg)

Notifier(EmailSender()).alert("hi")   # swap to SmsSender freely
```

`Notifier` never names a concrete sender, so you can swap implementations without editing it.

## Diagram
```mermaid
flowchart TD
    H[High-level: Notifier] --> A[Abstraction: MessageSender]
    E[EmailSender] --> A
    S[SmsSender] --> A
```

> [!warning] Common pitfalls
> - Confusing DIP (a design principle) with [[Dependency injection]] (a technique that helps achieve it).
> - Creating an abstraction for things that have only one implementation and never will — needless indirection.
> - Letting the abstraction leak details of one specific implementation.
> - Having high-level modules `import` and `new` up concrete classes directly, defeating the inversion.

## Review
What are the two parts of the Dependency Inversion Principle?::High-level modules shouldn't depend on low-level modules — both depend on abstractions; and abstractions shouldn't depend on details. #flashcard
What does "inversion" refer to in DIP?::Flipping the dependency so both high- and low-level code point at a shared abstraction instead of high-level depending on concrete details. #flashcard
How does DIP make testing easier?::You can substitute a fake implementation behind the same interface in place of the real one. #flashcard

## Related concepts
- [[SOLID]] — DIP is the "D" of these five principles.
- [[Dependency injection]] — a common technique for applying DIP.
- [[Interface]] — the abstraction both high- and low-level code depend on.
- [[Coupling]] — DIP reduces coupling between modules.
- [[Interface segregation principle]] — a companion SOLID principle.

> [!info]- Learn more
> - [Dependency inversion principle - Wikipedia](https://en.wikipedia.org/wiki/Dependency_inversion_principle)
> - [SOLID Design Principles Explained: Dependency Inversion - Stackify](https://stackify.com/dependency-inversion-principle/)
> - [Dependency Inversion Principle - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/dependecy-inversion-principle-solid/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
