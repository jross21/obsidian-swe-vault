---
title: "SDLC (Software Development Life Cycle)"
aliases: ["SDLC (Software Development Life Cycle)", "Software Development Life Cycle"]
tags: ["sdlc/process", "type/practice"]
category: "SDLC & Practices"
sub-category: "Process"
status: new
level: advanced
---

# SDLC

> [!abstract] In a nutshell
> The full process of building software, from planning and design through building, testing, deploying, and maintaining.

## What it is
SDLC stands for Software Development Life Cycle. It's the name for the whole journey a piece of software takes, from a vague idea in someone's head all the way to a live product that real people use — and then keeping that product running and improving for years afterward.

The "life cycle" usually breaks into recognizable stages: plan (figure out what to build), design (decide how it'll work), build (write the code), test (check it works), deploy (ship it to users), and maintain (fix and improve it over time). Different teams arrange and name these stages differently, but the overall shape is similar.

Think of building a house. You don't just start nailing boards together — you plan the rooms, draw blueprints, lay the foundation, build the structure, inspect it, move people in, then handle repairs for decades. The SDLC is the same disciplined sequence for software, making sure nothing important gets skipped.

> [!tip] Why it matters
> - It gives everyone a shared map of how software actually gets made and kept alive, so nobody assumes "build" is the only step.
> - It clarifies that shipping isn't the end — maintenance and upkeep are a real, ongoing phase.
> - Different methodologies like [[Agile]] and [[Waterfall]] are really just different *ways of moving through* the SDLC.
> - It helps teams plan time and budget realistically by accounting for every stage, not just the fun coding part.

## Example
A simple way to picture it: **Idea → Plan → Design → Build → Test → Deploy → Maintain → (back to Plan for the next improvement)**.

For instance, a note-taking app starts as an idea, gets planned and designed, is coded and tested, launches to users, and then enters a long maintenance loop where bugs are fixed and new features cycle back through the same stages.

## Diagram
```mermaid
flowchart LR
    Plan[Plan] --> Design[Design]
    Design --> Build[Build]
    Build --> Test[Test]
    Test --> Deploy[Deploy]
    Deploy --> Maintain[Maintain]
    Maintain -->|next improvement| Plan
```

> [!warning] Common pitfalls
> - Thinking SDLC means one rigid, document-heavy process — it's a concept that [[Agile]] practices implement just as much as [[Waterfall]] does.
> - Treating "deploy" as the finish line and underinvesting in the maintenance phase, where most software actually spends its life.
> - Skipping the planning or testing stages to "save time," which usually costs far more time later.
> - Confusing the *life cycle* (the stages) with a specific *methodology* (how you run through them).

## Review
What does SDLC stand for, and what does it describe?::Software Development Life Cycle — the whole journey software takes from an idea through planning, design, building, testing, deploying, and ongoing maintenance. #flashcard
How do methodologies like Agile and Waterfall relate to the SDLC?::They are different ways of moving through the SDLC stages, not alternatives to it. #flashcard
Why is treating "deploy" as the finish line a mistake?::Most software spends its life in the maintenance phase, so underinvesting there ignores where the real, ongoing work happens. #flashcard

> [!info]- Learn more
> - [Software Development Life Cycle (SDLC) - GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/software-development-life-cycle-sdlc/)
> - [What is SDLC? Software Development Lifecycle Explained (AWS)](https://aws.amazon.com/what-is/sdlc/)

## Connections
prerequisite:: [[Agile]], [[Waterfall]], [[CI]]

## Related concepts
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Waterfall]] — A linear approach completing each phase fully before the next.
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
