---
title: "Single responsibility principle"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Single responsibility principle

> [!abstract] In a nutshell
> The idea that a class or module should have one, and only one, reason to change.

## What it is
The Single Responsibility Principle (SRP) — the "S" in [[SOLID]] — says each class or module should do one job and have one reason to change. If a class handles two unrelated concerns, a change to either one forces you to edit (and risk breaking) that same class.

"Reason to change" is the key phrase. A class that both calculates an invoice total and formats it as a PDF has two reasons to change: the tax rules might change, or the PDF layout might change. Those are driven by different people and different needs, so they belong in different classes.

Think of a Swiss Army knife versus a proper toolbox. The knife crams a screwdriver, scissors, and a can opener into one body — handy, but if the scissors break you risk the whole tool, and none of the parts is great. A toolbox keeps each tool separate, so you can improve or replace one without touching the others. SRP favors the toolbox.

> [!tip] Why it matters
> - Classes with one focus are easier to read, understand, and explain.
> - Changes to one responsibility don't ripple into unrelated features.
> - Small, single-purpose units are far easier to unit test.
> - It reduces bugs and tends to speed up day-to-day development.

## Example
```python
# Violates SRP: this class has three reasons to change
class Report:
    def calculate(self): ...      # business rules change
    def format_html(self): ...    # presentation changes
    def save_to_db(self): ...     # storage changes

# Follows SRP: one responsibility each
class ReportCalculator: ...
class ReportFormatter: ...
class ReportRepository: ...
```

Now a change to the database doesn't touch the calculation logic.

## Diagram
```mermaid
flowchart TD
    Big["Report class<br/>calc + format + save"]:::bad
    Big -->|split by responsibility| C[ReportCalculator]
    Big --> F[ReportFormatter]
    Big --> R[ReportRepository]
    classDef bad fill:#fdd,stroke:#c00
```

> [!warning] Common pitfalls
> - Reading SRP as "one method per class" — it's really about one reason to change.
> - Splitting so aggressively that you scatter logic across dozens of tiny classes.
> - Mixing data persistence and business rules in the same class, a very common violation.
> - Confusing "responsibility" with "feature"; a feature may legitimately span several classes.

## Review
What does the Single Responsibility Principle state?::A class or module should have one, and only one, reason to change. #flashcard
What does "reason to change" mean in SRP?::A distinct concern or stakeholder whose needs could force the class to be modified. #flashcard
Give a quick sign that a class violates SRP.::It mixes unrelated concerns, like business logic and saving to a database, in one place. #flashcard

## Related concepts
- [[SOLID]] — SRP is the "S" of these five principles.
- [[Separation of concerns]] — the broader idea SRP applies at the class level.
- [[Coupling]] — SRP reduces how tightly responsibilities are tied together.
- [[Cohesion]] — single-responsibility classes have high cohesion.
- [[Open-closed principle]] — a companion SOLID principle.

> [!info]- Learn more
> - [Single-responsibility principle - Wikipedia](https://en.wikipedia.org/wiki/Single-responsibility_principle)
> - [SOLID Design Principles: The Single Responsibility Explained - Stackify](https://stackify.com/solid-design-principles/)
> - [Single Responsibility in SOLID Design Principle - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/single-responsibility-in-solid-design-principle/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
