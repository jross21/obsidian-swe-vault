---
title: "Encapsulation"
aliases: []
tags: ["core-concepts/oop", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "OOP"
status: new
level: intermediate
---

# Encapsulation

> [!abstract] In a nutshell
> Bundling data with the methods that use it, and hiding internal details.

## What it is
Encapsulation means keeping related information and the actions that work on that information together in one place, and then controlling who is allowed to reach inside. Instead of letting any part of your program poke at the raw data directly, you wrap it up and only expose a few safe, well-defined ways to interact with it.

Think of a vending machine. Inside there are coin counters, motors, and stock levels, but you never touch those directly. You only get a few buttons and a coin slot. The machine decides what happens internally when you press a button. You can't reach in and yank a soda out for free, because the inner workings are sealed off and only the approved controls are exposed.

In code, encapsulation usually means marking some data as "private" (off-limits to the outside) and offering public [[Method|methods]] to read or change it in a controlled way. This is a core idea in [[Object-oriented programming]] and a close cousin of [[Abstraction]].

> [!tip] Why it matters
> - Protects data from being changed in invalid ways, because all access goes through code you control.
> - Lets you change the internal workings later without breaking everything that uses your [[Object]].
> - Makes code easier to understand: people only need to learn the small public surface, not the messy internals.

## Example
```python
class BankAccount:
    def __init__(self):
        self._balance = 0          # "private" data, not touched directly

    def deposit(self, amount):     # public method controls access
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance
```
The balance can only change through `deposit`, which rejects negative amounts, so the data stays valid.

## Diagram
```mermaid
flowchart LR
    Caller[Outside code] -->|deposit| Method[Public method<br/>validates input]
    Caller -->|get_balance| Method
    Method --> Data[Private balance]
    Caller -. blocked .-> Data
```

> [!warning] Common pitfalls
> - Adding getters and setters for everything, which exposes all the data anyway and defeats the purpose.
> - Confusing encapsulation (hiding internals) with [[Abstraction]] (simplifying an interface); they overlap but aren't the same.
> - Assuming "private" means truly secure; in many languages it's a convention or soft barrier, not bulletproof protection.

## Review
What does encapsulation bundle and control?::It bundles data with the methods that use it and controls who is allowed to reach inside. #flashcard
How is encapsulation usually achieved in code?::By marking some data as private and offering public methods to read or change it in a controlled way. #flashcard
How does encapsulation differ from abstraction?::Encapsulation hides internals, while abstraction simplifies an interface; they overlap but are not the same. #flashcard

> [!info]- Learn more
> - [Data encapsulation - Wikipedia](https://en.wikipedia.org/wiki/Data_encapsulation)
> - [Encapsulation in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/encapsulation-in-java/)

## Related concepts
- [[Object]] — A bundle of related data (properties) and behavior (methods) treated as one thing.
- [[Abstraction]] — Hiding complex details behind a simple interface so you only deal with what matters.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
