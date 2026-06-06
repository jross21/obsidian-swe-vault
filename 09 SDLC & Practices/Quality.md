---
title: "Quality"
aliases: []
tags: ["sdlc/more-concepts", "type/practice"]
category: "SDLC & Practices"
sub-category: "More concepts"
status: new
level: intermediate
---

# Quality

> [!abstract] In a nutshell
> Software quality is how well a product does what users need, both in the features it offers and in being reliable, safe, and easy to maintain underneath.

## What it is
Quality in software is about more than "no bugs." It is the degree to which a product meets its requirements and genuinely serves the people using it. That splits into two sides: functional quality (does it do the right things correctly?) and structural quality (is the code underneath robust, secure, and maintainable?).

The functional side is what users notice directly: the button works, the total adds up, the page loads. The structural side is hidden but just as important: clean code, good design, and resilience that keep the product working as it grows and changes.

Think of building a house. Functional quality is whether the doors open, the taps run, and the rooms match the blueprint. Structural quality is whether the foundation is solid and the wiring is safe. A house can look fine on day one and still be a disaster if the structure is weak, just like software.

> [!tip] Why it matters
> - High quality means fewer outages, security holes, and angry users.
> - Good structural quality keeps the software cheap to change as needs evolve.
> - Catching defects early is far cheaper than fixing them after release.
> - Quality is built in through good practices, not bolted on at the end by testing alone.

## Example
The same feature can pass its visible behavior yet differ wildly in quality underneath.

```text
Low quality:   works today, but copy-pasted logic, no tests, breaks on edge cases
High quality:  works today, clear code, automated tests, handles errors gracefully
```

## Diagram
```mermaid
flowchart TD
    A[Software Quality] --> B[Functional quality]
    A --> C[Structural quality]
    B --> D[Meets requirements]
    B --> E[Behaves correctly]
    C --> F[Maintainable]
    C --> G[Robust and secure]
```

> [!warning] Common pitfalls
> - Treating quality as only [[Testing|testing]] at the end instead of something built in throughout.
> - Ignoring structural quality because it is invisible to users until it causes trouble.
> - Chasing zero bugs while neglecting whether the software meets real user needs.
> - Vague or missing requirements, which make it impossible to judge if quality goals are met.

## Review
What are the two main sides of software quality?::Functional quality (does the right thing correctly) and structural quality (robust, secure, maintainable code). #flashcard
Why is catching defects early important for quality?::Fixing a defect early is far cheaper than fixing it after release. #flashcard
Is quality only about finding bugs?::No, it also covers meeting user needs and keeping the code maintainable and robust. #flashcard

## Related concepts
- [[Testing]] — a key activity for measuring and protecting quality.
- [[Code Review]] — peer checks that catch quality issues early.
- [[Technical Debt]] — accumulated shortcuts that erode structural quality.
- [[Refactoring]] — improving internal quality without changing behavior.
- Static Analysis — automated tools that flag quality problems in code.

> [!info]- Learn more
> - [Software quality (Wikipedia)](https://en.wikipedia.org/wiki/Software_quality)
> - [Software Quality - Software Engineering (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/software-engineering-software-quality/)
> - [What is Software Quality? (IEEE Computer Society)](https://www.computer.org/resources/what-is-software-quality)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
