---
title: "DRY"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# DRY

> [!abstract] In a nutshell
> DRY (Don't Repeat Yourself) is the principle that every piece of knowledge in a system should have a single, authoritative home, so you change it in one place rather than many.

## What it is
DRY stands for "Don't Repeat Yourself." The idea, coined by Andy Hunt and Dave Thomas in *The Pragmatic Programmer*, is simple: if the same piece of logic or information shows up in several places, that's a problem waiting to happen. Instead, you put it in one spot and refer to it from everywhere else.

When code is DRY, fixing a bug or updating a rule means editing one [[Function]] or one Constant, not hunting through ten copies. The opposite of DRY is jokingly called WET ("Write Everything Twice").

Imagine a restaurant where the prices are written on every single menu, the wall, the receipts, and the website. Raise one price and you must remember to update all of them, or some will disagree. DRY says: keep the price in one master list and have everything else read from it.

> [!tip] Why it matters
> - **One source of truth** — change a rule once and it updates everywhere automatically.
> - **Fewer bugs** — duplicated code means duplicated bugs, and fixing one copy but forgetting another causes inconsistency.
> - **Easier reading** — less code overall is easier to understand and maintain.

## Example
```python
# WET: tax rate repeated everywhere — change it and you must edit every line
total_a = price_a * 1.08
total_b = price_b * 1.08

# DRY: one source of truth
TAX_RATE = 1.08
def with_tax(price):
    return price * TAX_RATE
```
Now if the tax rate changes, you edit a single line instead of searching the whole codebase.

## Diagram
```mermaid
flowchart TD
    R[Single source of truth: TAX_RATE] --> A[Checkout page]
    R --> B[Receipt printer]
    R --> C[Reports]
    R --> D[Admin dashboard]
```

> [!warning] Common pitfalls
> - **Over-applying it** — forcing unrelated code to share one function just because it looks similar can create tangled, fragile [[Abstraction]]s.
> - The **rule of three**: many developers wait until something is repeated three times before extracting it, to avoid premature abstraction.
> - DRY is about duplicated *knowledge*, not duplicated *characters* — two lines that look alike but mean different things should stay separate.

## Review
What does DRY stand for and mean?::Don't Repeat Yourself; every piece of knowledge should have one single, authoritative place in the system. #flashcard
What is the main benefit of DRY code?::You change a rule or fix a bug in one place instead of many, reducing errors and effort. #flashcard
What is the rule of three?::Wait until code is repeated three times before abstracting it, to avoid premature or over-engineered abstraction. #flashcard

## Connections
prerequisite:: [[Function]]

## Related concepts
- [[Refactoring]] — restructuring code, often to remove duplication and make it DRY
- [[Abstraction]] — pulling shared logic into one reusable place
- [[Function]] — the most common tool for avoiding repetition
- Single source of truth — the data-side cousin of DRY
- KISS — a related design principle about keeping things simple

> [!info]- Learn more
> - [Don't repeat yourself - Wikipedia](https://en.wikipedia.org/wiki/Don%27t_repeat_yourself)
> - [DRY Principle in Software Development - GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/dont-repeat-yourselfdry-in-software-development/)
> - [DRY Software Design Principle | Baeldung on Computer Science](https://www.baeldung.com/cs/dry-software-design-principle)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
