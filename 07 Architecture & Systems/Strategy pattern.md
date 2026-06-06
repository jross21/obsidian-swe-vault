---
title: "Strategy pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Strategy pattern

> [!abstract] In a nutshell
> A pattern that lets you swap interchangeable algorithms at runtime behind a common interface.

## What it is
The strategy pattern is about having several different ways to do the same job, and being able to pick which one to use while the program is running. Each "way of doing it" is bundled into its own self-contained piece, and they all share the same shape (the same interface), so the rest of your code can use any of them without caring which it got.

This keeps your main code clean. Instead of a tangle of `if` statements deciding *how* to do something, the main code just says "do it" and hands the work to whichever strategy is currently selected. Adding a new approach means writing a new strategy, not editing the existing logic.

Think of a GPS app. To get from A to B, you can choose "fastest route," "shortest route," or "avoid highways." Each is a different strategy for the same goal. The app's screen and buttons don't change; you just plug in a different routing strategy and it recalculates.

> [!tip] Why it matters
> - Lets you choose or change behavior at runtime instead of hard-coding one approach.
> - Avoids sprawling `if/else` or `switch` blocks for picking behavior.
> - New strategies can be added without modifying existing code (the Open-closed principle).
> - Each strategy is easy to test on its own.

## Example
```python
# Each strategy shares the same "shape": a calculate(total) method
def regular(total):   return total
def member(total):    return total * 0.9
def clearance(total): return total * 0.5

def checkout(total, discount_strategy):
    return discount_strategy(total)

checkout(100, member)     # -> 90
checkout(100, clearance)  # -> 50
```
The `checkout` code never changes; you just pass in a different pricing strategy.

## Diagram
```mermaid
flowchart TD
    Context["Context picks a strategy"] --> Interface["Common interface: calculate"]
    Interface --> S1["Regular price"]
    Interface --> S2["Member discount"]
    Interface --> S3["Clearance discount"]
```

> [!warning] Common pitfalls
> - For just one or two simple cases, a plain `if` is clearer than a full strategy setup.
> - The caller still has to know enough to pick the right strategy.
> - If strategies need wildly different inputs, forcing them into one interface gets awkward.

## Review
What does the strategy pattern let you swap, and when?::Interchangeable algorithms or behaviors, chosen at runtime. #flashcard
How does the strategy pattern keep main code clean?::It replaces big if/else blocks with a single call to the selected strategy. #flashcard
Which principle does adding new strategies without editing old code support?::The open-closed principle. #flashcard

## Related concepts
- [[Factory pattern]] — often used to create the strategy object you'll plug in
- [[Polymorphism]] — the mechanism that lets different strategies share one interface
- Open-closed principle — strategies make code open to extension, closed to modification
- [[Interface]] — the shared contract all strategies implement
- [[Design pattern]] — the broader family this belongs to

> [!info]- Learn more
> - [Strategy - Refactoring Guru](https://refactoring.guru/design-patterns/strategy)
> - [Strategy Design Pattern - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/strategy-pattern-set-1/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
