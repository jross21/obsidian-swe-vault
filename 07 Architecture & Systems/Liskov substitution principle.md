---
title: "Liskov substitution principle"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Liskov substitution principle

> [!abstract] In a nutshell
> Subtypes must be usable anywhere their base type is expected, without breaking behavior.

## What it is
The Liskov Substitution Principle (LSP) — the "L" in [[SOLID]], named after Barbara Liskov — says that if your code works with a base type, it should keep working when you hand it any subtype instead. A child class must honor the promises its parent makes, so callers never get a surprise.

It's not enough for a subclass to merely have the same methods. It must also behave consistently: don't make input rules stricter, don't weaken the guarantees on outputs, and don't throw unexpected errors. If a subclass quietly breaks an assumption the parent set up, it violates LSP — even if the code compiles fine.

The classic example: a `Bird` class assumes every bird can `fly()`. A `Penguin` is a bird, but it can't fly. If you put a penguin where the code expects "a bird that flies," it breaks. The fix is to design the hierarchy so the substitution never lies — for instance, separating "birds" from "flying birds."

> [!tip] Why it matters
> - It makes inheritance safe — you can rely on subtypes behaving like their parents.
> - It's what makes the [[Open-closed principle]] actually work; substitution must be trustworthy.
> - Violations cause subtle bugs that only show up with certain subclasses.
> - It guides you toward correct, honest class hierarchies.

## Example
```python
class Rectangle:
    def set_width(self, w): self.w = w
    def set_height(self, h): self.h = h
    def area(self): return self.w * self.h

# Violates LSP: a Square forces width == height,
# breaking code that sets them independently
class Square(Rectangle):
    def set_width(self, w):  self.w = self.h = w
    def set_height(self, h): self.w = self.h = h

# Caller expecting Rectangle behavior gets a wrong area:
def stretch(rect):
    rect.set_width(5); rect.set_height(4)
    assert rect.area() == 20   # fails for Square (gives 16)
```

The Square "is a" Rectangle on paper, but substituting it breaks the caller's expectation.

## Diagram
```mermaid
flowchart LR
    Caller["Code expecting a Bird"] --> Base[Bird.fly]
    Base --> S1[Sparrow flies: OK]
    Base --> P1["Penguin can't fly: LSP violation"]
```

> [!warning] Common pitfalls
> - Assuming "is a" in English means a valid subtype in code (penguin/bird, square/rectangle).
> - Subclasses throwing "not supported" exceptions for inherited methods.
> - Tightening input requirements or loosening output guarantees in a subclass.
> - Overriding a method to do something surprisingly different from the parent.

## Review
What does the Liskov Substitution Principle require?::That objects of a subtype can replace objects of their base type without changing the program's correctness. #flashcard
Why isn't matching method signatures enough for LSP?::The subtype must also preserve the base type's behavior and guarantees, not just its method names. #flashcard
What's a classic LSP violation?::A Square subclassing Rectangle (or a Penguin subclassing a flying Bird) that breaks caller assumptions. #flashcard

## Related concepts
- [[SOLID]] — LSP is the "L" of these five principles.
- [[Open-closed principle]] — LSP makes safe extension via substitution possible.
- [[Polymorphism]] — LSP defines when polymorphic substitution is correct.
- [[Inheritance]] — LSP sets the rules for honest inheritance hierarchies.
- [[Interface segregation principle]] — a companion SOLID principle.

> [!info]- Learn more
> - [Liskov substitution principle - Wikipedia](https://en.wikipedia.org/wiki/Liskov_substitution_principle)
> - [SOLID Design Principles: The Liskov Substitution - Stackify](https://stackify.com/solid-design-liskov-substitution-principle/)
> - [Liskov Substitution Principle in Java - Baeldung](https://www.baeldung.com/java-liskov-substitution-principle)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
