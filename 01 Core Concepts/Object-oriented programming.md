---
title: "Object-oriented programming (OOP)"
aliases: ["Object-oriented programming (OOP)", "OOP"]
tags: ["core-concepts/paradigms", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Paradigms"
status: new
level: intermediate
---

# Object-oriented programming

> [!abstract] In a nutshell
> A style of programming that organizes code around objects, which bundle related data together with the behavior that acts on it.

## What it is
Object-oriented programming, or OOP, is a way of structuring a program. Instead of keeping data in one pile and the actions that use it somewhere else, you group them into [[Object]]s. Each object holds some data (its properties) and the behavior that operates on that data (its [[Method]]s). A bank account object, for instance, might hold a balance and also know how to deposit and withdraw.

Objects are usually built from a [[Class]], which is a blueprint describing what data and behavior every object of that kind will have. Once you have the blueprint, you can stamp out as many objects as you need. OOP also lets one class build on another through [[Inheritance]], reusing and extending existing behavior.

Think of objects as little machines on a factory floor. Each machine has its own internal parts (data) and buttons that make it do things (behavior). You don't reach inside and rewire it; you press its buttons. A program becomes a set of these self-contained machines talking to each other.

> [!tip] Why it matters
> - A dominant style for building large applications, so you'll meet it constantly.
> - Modeling code after real-world things (users, orders, accounts) makes big systems easier to reason about.
> - [[Inheritance]] and grouping promote reusing code instead of repeating it.

## Example
```python
class BankAccount:          # the blueprint (class)
    def __init__(self, balance):
        self.balance = balance    # data

    def deposit(self, amount):    # behavior
        self.balance += amount

account = BankAccount(100)   # an object made from the class
account.deposit(50)          # balance is now 150
```

## Diagram
```mermaid
classDiagram
    class Account {
        +balance
        +deposit()
        +withdraw()
    }
    class SavingsAccount {
        +interestRate
        +addInterest()
    }
    Account <|-- SavingsAccount
    Account ..> Money : operates on
```

> [!warning] Common pitfalls
> - Confusing a [[Class]] (the blueprint) with an [[Object]] (a thing built from it).
> - Over-engineering with deep [[Inheritance]] chains that become tangled and hard to change.
> - Forgetting OOP is one style among several, not the only "right" way to write code.

## Review
What does an object bundle together in OOP?::Related data (its properties) and the behavior (its methods) that acts on that data. #flashcard
What is the difference between a class and an object?::A class is the blueprint describing data and behavior; an object is a concrete thing stamped out from that blueprint. #flashcard
What does inheritance let one class do?::Build on another class, reusing and extending its existing data and behavior. #flashcard

> [!info]- Learn more
> - [Object-oriented programming — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Advanced_JavaScript_objects/Object-oriented_programming)
> - [Inheritance (object-oriented programming) — Wikipedia](https://en.wikipedia.org/wiki/Inheritance_(object-oriented_programming))

## Connections
contrast:: [[Functional programming]]

## Related concepts
- [[Object]] — A bundle of related data (properties) and behavior (methods) treated as one thing.
- [[Class]] — A blueprint that defines what data and behavior its objects will have.
- [[Inheritance]] — A class can reuse and extend the data/behavior of another class.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
