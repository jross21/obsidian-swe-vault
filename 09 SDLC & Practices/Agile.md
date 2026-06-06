---
title: "Agile"
aliases: []
tags: ["sdlc/methodology", "type/practice"]
category: "SDLC & Practices"
sub-category: "Methodology"
status: new
level: intermediate
---

# Agile

> [!abstract] In a nutshell
> An iterative approach to building software in small, frequent increments, guided by ongoing feedback.

## What it is
Agile is a way of building software that favors small steps over one giant leap. Instead of planning everything up front and disappearing for a year, an Agile team builds a little, shows it, gets feedback, and adjusts — then repeats. The goal is to stay flexible and respond to change rather than rigidly follow a plan that was written before anyone knew what users really wanted.

The big idea is captured in the Agile Manifesto, which values working software, collaboration, and adaptability. Work is delivered in short cycles (often called [[Sprint|sprints]]), and the plan is allowed to evolve as the team learns.

Imagine cooking a new dish for a friend. The rigid way is to follow a recipe exactly and only let them taste at the very end — too late to fix anything. The Agile way is to taste as you go, ask "needs more salt?", and adjust each step. You end up with something they actually like, because you kept checking in.

> [!tip] Why it matters
> - It's the dominant modern way teams build software, so understanding it is essential to working with almost any engineering team.
> - It reduces the risk of spending months building the wrong thing, because feedback comes early and often.
> - It embraces change instead of fighting it — requirements *will* shift, and Agile expects that.
> - Frameworks like [[Scrum]] and [[Kanban]] are concrete ways to actually *do* Agile day to day.

## Example
A team building a checkout feature works in two-week [[Sprint|sprints]]. In sprint one they ship a basic "add to cart"; users try it, the team learns the button is confusing, and in sprint two they fix it and add payment. Each cycle delivers something usable and incorporates real feedback — the contrast with [[Waterfall]], which would design the entire checkout before building any of it.

## Diagram
```mermaid
flowchart LR
    Plan[Plan increment] --> Build[Build small slice]
    Build --> Show[Show to users]
    Show --> Feedback[Gather feedback]
    Feedback --> Adjust[Adjust plan]
    Adjust -->|next sprint| Plan
```

> [!warning] Common pitfalls
> - Treating Agile as "no planning" — it's *adaptive* planning, not the absence of it.
> - "Fake Agile": doing the ceremonies (standups, sprints) but ignoring the actual values of feedback and flexibility.
> - Confusing Agile (the philosophy) with [[Scrum]] (one specific framework that implements it).
> - Using constant change as an excuse for never finishing anything or never writing things down.

## Review
What is the core idea of Agile compared to planning everything up front?::Build a little, show it, get feedback, and adjust — then repeat in short cycles — so the team stays flexible and responds to change instead of rigidly following an early plan. #flashcard
Why is calling Agile "no planning" a misconception?::Agile is adaptive planning, not the absence of it; the plan is allowed to evolve as the team learns, but planning still happens. #flashcard
How does Agile relate to Scrum?::Agile is the underlying philosophy, while Scrum is one specific framework that implements it day to day. #flashcard

> [!info]- Learn more
> - [Manifesto for Agile Software Development](https://agilemanifesto.org/)
> - [Agile Manifesto for Software Development (Atlassian)](https://www.atlassian.com/agile/manifesto)

## Connections
contrast:: [[Waterfall]]

## Related concepts
- [[Scrum]] — An Agile framework using fixed sprints, defined roles, and regular ceremonies.
- [[Kanban]] — A visual method managing work as cards moving across columns (To Do, Doing, Done).
- [[Sprint]] — A short, fixed time box (often 2 weeks) to complete a set of work.
- [[SDLC]] — The full process of building software: plan, design, build, test, deploy, maintain.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
