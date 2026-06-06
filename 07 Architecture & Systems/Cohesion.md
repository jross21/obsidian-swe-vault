---
title: "Cohesion"
aliases: []
tags: ["architecture/principles", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Cohesion

> [!abstract] In a nutshell
> How focused a module is on a single purpose; high cohesion is a sign of good design.

## What it is
Cohesion measures how well the parts inside a single module belong together. A highly cohesive module does one clear job, and everything in it contributes to that job. A low-cohesion module is a grab-bag of unrelated functions thrown together — it does a bit of this, a bit of that, with no unifying theme.

High cohesion is what you want. When a module has a single, well-defined purpose, it's easier to name, understand, test, and reuse. Low cohesion is a warning sign: it usually means responsibilities are tangled and the module is trying to be too many things at once.

Think of kitchen drawers. A well-organized kitchen has a drawer for cutlery, a drawer for cooking utensils, and a drawer for towels — each focused (high cohesion). A messy kitchen has one "junk drawer" stuffed with batteries, takeout menus, tape, and a single fork. Finding anything in the junk drawer is a pain, and that's exactly what low-cohesion code feels like.

> [!tip] Why it matters
> - High-cohesion modules are easier to name, understand, and locate.
> - They're more reusable, because they do one self-contained thing.
> - They tend to go hand in hand with low [[Coupling]] — focused modules depend less on each other.
> - Low cohesion signals that a module should probably be split up.

## Example
Low vs high cohesion:

```python
# Low cohesion: unrelated jobs in one class
class Utils:
    def calculate_tax(self, amount): ...
    def send_email(self, to, msg): ...
    def resize_image(self, img): ...

# High cohesion: one focused responsibility each
class TaxCalculator:
    def calculate(self, amount): ...
```

`TaxCalculator` has a single clear purpose; `Utils` is a junk drawer.

## Diagram
```mermaid
flowchart TB
    subgraph High["High cohesion"]
        T1[calculate tax] --- T2[apply discount] --- T3[total]
    end
    subgraph Low["Low cohesion"]
        L1[calculate tax]
        L2[send email]
        L3[resize image]
    end
```

> [!warning] Common pitfalls
> - "Utility" or "manager" or "helper" classes that quietly turn into dumping grounds.
> - Confusing "lots of related code in one file" with cohesion — cohesion is about shared *purpose*, not size.
> - Splitting too aggressively, which raises [[Coupling]] as the fragments start calling each other constantly.

## Review
- What is cohesion?::A measure of how focused a module is on a single, well-defined purpose. #flashcard
- What does low cohesion usually indicate?::That a module has mixed unrelated responsibilities and should likely be split. #flashcard

## Related concepts
- [[Coupling]] — its partner metric; aim for high cohesion and low coupling.
- [[Single responsibility principle]] — pushes each unit toward high cohesion.
- [[Separation of concerns]] — keeping concerns apart raises cohesion within each.
- Modularity — high cohesion is a hallmark of well-built modules.

> [!info]- Learn more
> - [Difference Between Cohesion and Coupling — Baeldung](https://www.baeldung.com/cs/cohesion-vs-coupling)
> - [Coupling and Cohesion — GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/software-engineering-coupling-and-cohesion/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
