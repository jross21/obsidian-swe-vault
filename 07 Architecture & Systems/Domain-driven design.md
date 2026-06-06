---
title: "Domain-driven design"
aliases: []
tags: ["architecture/architecture-styles", "type/concept", "topic/web", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Architecture styles"
status: new
level: advanced
---

# Domain-driven design

> [!abstract] In a nutshell
> Designing software around the real-world business domain and a shared language with experts.

## What it is
Domain-driven design (DDD) is an approach to building software that puts the real-world business problem — the "domain" — at the center of the design. Rather than starting from databases or frameworks, you start by deeply understanding how the business actually works, and you let that understanding shape the code. It was introduced by Eric Evans in his 2003 book.

A core idea is the *ubiquitous language*: developers and business experts agree on a shared vocabulary, and that exact vocabulary appears in the code. If the business says "policyholder" and "claim," the code uses `Policyholder` and `Claim` too — no translation layer where meaning gets lost. Another key idea is the *bounded context*: a boundary within which a particular set of terms and rules applies consistently, so the word "account" can mean one thing in billing and another in login without confusion.

Think of building a house with an architect. A good architect doesn't start by ordering bricks; they sit with you to understand how you live — where you cook, where the kids play, how you entertain. The blueprint reflects your real life. DDD does the same for software: the design mirrors how the business genuinely operates.

> [!tip] Why it matters
> - Aligns software structure with the business, so it's easier to evolve as the business changes.
> - The shared language reduces costly misunderstandings between developers and domain experts.
> - Bounded contexts keep large systems from collapsing into one tangled mess.
> - Maps cleanly onto [[Microservices]] boundaries.

## Example
The ubiquitous language showing up directly in code:

```python
class Policyholder:
    def file_claim(self, incident):
        claim = Claim(self, incident)
        return claim
```

A business expert reading this can follow it: a policyholder files a claim about an incident. The code speaks the domain's language.

## Diagram
```mermaid
flowchart TB
    E[Domain experts] <-->|Ubiquitous language| D[Developers]
    D --> M[Domain model in code]
    subgraph System
      M --> BC1[Bounded context: Billing]
      M --> BC2[Bounded context: Shipping]
    end
```

> [!warning] Common pitfalls
> - Treating DDD as just folders and patterns while skipping the conversations with experts — the modeling is the point.
> - Applying its heavyweight tactics to a simple CRUD app where they add needless complexity.
> - Drawing bounded contexts wrong, so terms leak between contexts and ambiguity creeps back in.

## Review
- What is the ubiquitous language in DDD?::A shared vocabulary used by both experts and developers, appearing directly in the code. #flashcard
- What is a bounded context?::A boundary within which a particular set of terms and rules applies consistently. #flashcard

## Related concepts
- [[Microservices]] — service boundaries often follow DDD bounded contexts.
- [[Separation of concerns]] — bounded contexts separate concerns at a large scale.
- [[CQRS]] — a tactical pattern often used within DDD systems.
- [[Event sourcing]] — frequently combined with DDD to capture domain events.

> [!info]- Learn more
> - [Domain-driven design — Wikipedia](https://en.wikipedia.org/wiki/Domain-driven_design)
> - [Bounded Context — Martin Fowler](https://martinfowler.com/bliki/BoundedContext.html)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
