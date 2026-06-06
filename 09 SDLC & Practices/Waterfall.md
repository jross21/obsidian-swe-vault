---
title: "Waterfall"
aliases: []
tags: ["sdlc/methodology", "type/practice"]
category: "SDLC & Practices"
sub-category: "Methodology"
status: new
level: intermediate
---

# Waterfall

> [!abstract] In a nutshell
> A linear approach to building software where each phase is fully completed before the next begins.

## What it is
Waterfall is the old-school, step-by-step way of building software. You finish all the planning, then finish all the design, then write all the code, then test everything, then ship — each phase fully done before the next one starts. The name comes from the picture of water flowing down a series of steps: once you've gone over an edge, you don't flow back up.

The appeal is predictability. Everything is decided up front, documented, and signed off, so in theory you know exactly what you're getting and when. The downside is rigidity: if you discover halfway through that the plan was wrong, going back is expensive and awkward, because later phases were built on the early decisions.

Think of building a bridge from a blueprint. You can't pour the foundation, then decide partway through to move the whole bridge 50 meters east. The plan is locked early because changing it later is enormously costly — that's the spirit of Waterfall.

> [!tip] Why it matters
> - It's mostly legacy now, but it's worth knowing as the contrast that makes [[Agile]] easier to understand.
> - It still fits projects where requirements genuinely can't change and up-front certainty matters (some hardware, regulated, or fixed-contract work).
> - It illustrates *why* the industry shifted toward iterative methods: real software requirements almost always change as you learn.

## Example
A classic Waterfall project: spend three months writing a complete requirements document, three months designing, six months coding, three months testing — and only *then* do users see the product. By the time it ships, the world (or the requirements) may have moved on, which is exactly the problem [[Agile]] was created to solve.

## Diagram
```mermaid
flowchart TD
    Requirements[Requirements] --> Design[Design]
    Design --> Code[Code]
    Code --> Test[Test]
    Test --> Deploy[Deploy]
```

> [!warning] Common pitfalls
> - Assuming requirements known at the start will stay correct for the whole project — they rarely do.
> - Discovering problems only at the testing phase, late and expensive to fix, because no feedback happened earlier.
> - Dismissing it entirely as "wrong" — for some narrow, stable, well-understood projects it's a reasonable fit.
> - Confusing Waterfall's *phases* (plan, design, build, test) with the [[SDLC]] itself; Waterfall is one way of moving through those phases, not the only one.

## Review
What defines the Waterfall approach to building software?::Each phase is fully completed before the next begins — plan, then design, then code, then test, then ship — with no flowing back up. #flashcard
What is the main appeal and the main downside of Waterfall?::Its appeal is predictability since everything is decided and signed off up front; its downside is rigidity, because going back to fix early decisions is expensive. #flashcard
When is Waterfall still a reasonable fit?::On projects where requirements genuinely can't change and up-front certainty matters, such as some hardware, regulated, or fixed-contract work. #flashcard

> [!info]- Learn more
> - [Waterfall Model - Software Engineering (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/waterfall-model/)
> - [Waterfall model - Wikipedia](https://en.wikipedia.org/wiki/Waterfall_model)

## Connections
contrast:: [[Agile]]

## Related concepts
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[SDLC]] — The full process of building software: plan, design, build, test, deploy, maintain.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
