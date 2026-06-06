---
title: "Sprint"
aliases: []
tags: ["sdlc/concept", "type/practice"]
category: "SDLC & Practices"
sub-category: "Concept"
status: new
level: intermediate
---

# Sprint

> [!abstract] In a nutshell
> A short, fixed time box — often two weeks — in which a team commits to completing a set of work.

## What it is
A sprint is a bounded chunk of time during which a team focuses on finishing an agreed slice of work. It has a clear start and end, and crucially the length doesn't change: if the work isn't done when the clock runs out, the sprint still ends, and leftover work rolls into the next one. This fixed length is the whole point — it creates a steady, repeatable rhythm.

Sprints are a core building block of [[Scrum]] and most [[Agile]] teams. At the start, the team plans what they'll tackle; at the end, they review what got done and reflect on how it went. Then a fresh sprint begins.

Think of a TV show's season. A season has a set length and a planned set of episodes; you commit to telling a satisfying story within that window. You don't stretch a season indefinitely — you wrap it up, then plan the next one. Sprints give software work that same contained, repeatable shape.

> [!tip] Why it matters
> - It creates a steady cadence of delivery and review, so progress is visible at regular, predictable intervals.
> - The fixed deadline forces the team to break big work into achievable pieces.
> - Regular endpoints give natural moments to gather feedback and adjust direction.
> - It makes planning more honest: you can only fit so much into two weeks, which curbs over-promising.

## Example
A team starts a two-week sprint having pulled five items from the [[Backlog]]. They work through them, sync each morning at the [[Standup]], and at the end demo what's finished. Anything incomplete doesn't extend the sprint — it goes back on the backlog for next time.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Planning
    Planning --> InProgress
    InProgress --> Review
    Review --> Retrospective
    Retrospective --> Planning
    Review --> Backlog
    Backlog --> Planning
```

> [!warning] Common pitfalls
> - Extending the deadline when work isn't finished — that defeats the fixed time box and destroys the rhythm.
> - Over-committing: packing in more than the team can realistically finish, sprint after sprint.
> - Changing the sprint's scope mid-stream, so the team can never get to "done."
> - Confusing a sprint (a time box) with a [[Sprint]]'s contents — the box is fixed, what goes in it is what you plan.

## Review
What is the defining feature of a sprint's length?::It is fixed — if the work isn't done when the clock runs out, the sprint still ends and leftover work rolls into the next one, creating a steady, repeatable rhythm. #flashcard
Why is extending a sprint's deadline considered a pitfall?::It defeats the fixed time box and destroys the predictable rhythm that makes sprints valuable. #flashcard
How does the fixed deadline of a sprint help a team?::It forces them to break big work into achievable pieces and makes planning more honest, since only so much fits into the time box. #flashcard

> [!info]- Learn more
> - [Benefits of the Sprint Timebox (Scrum.org)](https://www.scrum.org/resources/blog/benefits-sprint-timebox)
> - [What Is Timeboxing in Scrum and What Are the Benefits? (Scrum Alliance)](https://resources.scrumalliance.org/Article/timeboxing-scrum)

## Related concepts
- [[Scrum]] — An Agile framework using fixed sprints, defined roles, and regular ceremonies.
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Backlog]] — The prioritized list of everything that might be built.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
