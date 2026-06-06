---
title: "Interface segregation principle"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# Interface segregation principle

> [!abstract] In a nutshell
> Prefer many small, specific interfaces over one large, general-purpose one.

## What it is
The Interface Segregation Principle (ISP) — the "I" in [[SOLID]] — says no class should be forced to depend on methods it doesn't use. When you have one big "fat" interface that bundles many unrelated abilities, every class that implements it is dragged into supporting things it has no business with. Splitting that into several small, focused interfaces fixes this.

These small, role-based interfaces let each class declare only the capabilities it actually needs. A simple printer that can only print shouldn't be forced to also implement `scan()` and `fax()` just because it implements a single all-in-one `Machine` interface.

Picture a restaurant menu. A giant menu that mixes breakfast, sushi, and steak forces every diner to wade through irrelevant pages, and the kitchen to be ready for everything at once. Smaller, focused menus — breakfast menu, drinks menu, dessert menu — let each customer (and each cook) deal only with what's relevant. ISP is choosing focused menus over one bloated one.

> [!tip] Why it matters
> - Classes implement only what they need, avoiding empty or "not supported" methods.
> - It lowers coupling: a change to one capability doesn't ripple to unrelated implementers.
> - Small interfaces are easier to understand, implement, and reuse.
> - It keeps systems easier to refactor and redeploy.

## Example
```java
// Fat interface forces SimplePrinter to implement methods it can't use
interface Machine { void print(); void scan(); void fax(); }

// Segregated: small, focused interfaces
interface Printable { void print(); }
interface Scannable { void scan(); }
interface Faxable   { void fax(); }

// A basic printer implements ONLY what it actually does
class SimplePrinter implements Printable {
    public void print() { /* ... */ }
}
```

`SimplePrinter` no longer carries dead `scan()` and `fax()` methods.

## Diagram
```mermaid
classDiagram
    class Printable {
        <<interface>>
        +print()
    }
    class Scannable {
        <<interface>>
        +scan()
    }
    class Faxable {
        <<interface>>
        +fax()
    }
    Printable <|.. SimplePrinter
    Printable <|.. AllInOne
    Scannable <|.. AllInOne
    Faxable <|.. AllInOne
```

> [!warning] Common pitfalls
> - Designing one "do-everything" interface that grows unrelated methods over time.
> - Implementers leaving methods empty or throwing "not supported" — a smell of ISP violation.
> - Over-splitting into one method per interface, which becomes its own kind of noise.
> - Confusing ISP with [[Single responsibility principle]] — ISP is about interfaces clients depend on.

## Review
What does the Interface Segregation Principle state?::Clients should not be forced to depend on methods (interfaces) they do not use. #flashcard
What is a "fat" interface?::An interface with many unrelated methods that forces implementers to support things they don't need. #flashcard
How does ISP fix a fat interface?::By splitting it into several small, role-focused interfaces so each class implements only what it needs. #flashcard

## Related concepts
- [[SOLID]] — ISP is the "I" of these five principles.
- [[Interface]] — the abstraction ISP says to keep small and focused.
- [[Single responsibility principle]] — a related idea applied to classes.
- [[Coupling]] — ISP reduces unnecessary dependencies between parts.
- [[Dependency inversion principle]] — a companion SOLID principle.

> [!info]- Learn more
> - [Interface segregation principle - Wikipedia](https://en.wikipedia.org/wiki/Interface_segregation_principle)
> - [Interface Segregation with Code Examples - Stackify](https://stackify.com/interface-segregation-principle/)
> - [Interface Segregation Principle - Reflectoring](https://reflectoring.io/interface-segregation-principle/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
