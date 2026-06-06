---
title: "Code smell"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Code smell

> [!abstract] In a nutshell
> A code smell is a surface sign in code that hints at a deeper design problem, code that still works but looks "off" and probably should be cleaned up.

## What it is
A code smell is not a bug. The program runs fine and gives correct answers. Instead, a smell is a warning sign that something about the design is likely to cause trouble later, making the code hard to read, change, or extend. The name captures the idea perfectly: like a faint bad smell in a kitchen, it doesn't mean the meal is ruined, but it suggests something underneath needs attention.

Common smells include very long functions that try to do too much, duplicated code copied in several places, huge "god" classes that know about everything, and dead code that is never used. None of these break the program today, but each makes future changes riskier and slower. The term was popularized by Kent Beck and Martin Fowler, who paired it with the cure: [[Refactoring]], improving the structure without changing behavior.

Whether something counts as a smell is partly subjective, it varies by language, team, and context, so smells are best treated as prompts to investigate, not absolute rules to obey.

> [!tip] Why it matters
> - Spotting smells early helps you fix design problems before they harden into expensive [[Technical debt]].
> - They give teams a shared vocabulary ("this function is a long-method smell") for code review discussions.
> - Smelly code raises the risk of bugs and slows down everyone who has to work in it later.

## Example
```python
# Smell: a long function doing many unrelated things (low cohesion)
def handle_order(order):
    # validate
    if not order.items: raise ValueError("empty")
    # calculate price
    total = sum(i.price for i in order.items)
    # apply tax
    total *= 1.2
    # send email
    send_email(order.customer, f"Total: {total}")
    # write to db
    db.save(order, total)
```
This one function validates, prices, taxes, emails, and saves. The smell is doing too much; splitting it into focused functions would make it easier to test and change.

## Diagram
```mermaid
flowchart LR
    A[Working code] --> B{Notice a smell?}
    B -- No --> A
    B -- Yes, long method or duplication --> C[Investigate design]
    C --> D[Refactor]
    D --> E[Cleaner code, same behavior]
    E --> A
```

> [!warning] Common pitfalls
> - Treating every smell as a must-fix; some are fine in context, judgment matters.
> - Confusing a smell with a bug, smells don't break behavior, they signal design risk.
> - Refactoring to chase smells without tests in place, which can accidentally change behavior.

## Review
Is a code smell the same as a bug?::No, the code still works; a smell is a sign of a deeper design problem. #flashcard
Name two common code smells.::Long methods and duplicated code (also large/god classes, dead code). #flashcard
What is the usual cure for a code smell?::Refactoring, improving the structure without changing behavior. #flashcard

## Related concepts
- [[Refactoring]] — restructuring code to remove smells without changing behavior
- [[Technical debt]] — the accumulated cost of shortcuts that smells often signal
- Clean code — code written to be readable and easy to change
- DRY (Don't Repeat Yourself) — the principle violated by duplicated-code smells
- [[Code review]] — where smells are commonly spotted and discussed

> [!info]- Learn more
> - [Code smell - Wikipedia](https://en.wikipedia.org/wiki/Code_smell)
> - [Code Smells - Refactoring Guru](https://refactoring.guru/refactoring/smells)
> - [Code Smells: A General Introduction and Their Types - GeeksforGeeks](https://www.geeksforgeeks.org/blogs/code-smell-a-general-introduction-and-its-type/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
