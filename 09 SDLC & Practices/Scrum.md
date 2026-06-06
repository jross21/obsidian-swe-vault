---
title: "Scrum"
aliases: []
tags: ["sdlc/framework", "type/practice"]
category: "SDLC & Practices"
sub-category: "Framework"
status: new
level: intermediate
---

# Scrum

> [!abstract] In a nutshell
> An Agile framework that organizes work into fixed sprints with defined roles and regular ceremonies.

## What it is
Scrum is a specific, structured way of doing [[Agile]]. Where Agile is the philosophy ("build in small steps, get feedback"), Scrum is one popular recipe for actually pulling that off. It gives a team a clear rhythm, a set of roles, and a handful of recurring meetings (called ceremonies) so everyone knows what happens when.

The work happens in [[Sprint|sprints]] — short, fixed cycles, usually two weeks — and at the end of each sprint the team should have something done and reviewable. There are defined roles: a Product Owner who decides priorities, a Scrum Master who keeps the process healthy, and the developers who build. The ceremonies include sprint planning (decide what to do), the daily [[Standup]] (quick sync), the review (show the work), and the retrospective (discuss how to improve).

Think of a sports team running set plays. Everyone has a position, there's a regular practice schedule, and after each game they huddle to review what worked. Scrum brings that same predictable structure and teamwork to building software.

> [!tip] Why it matters
> - It's the most common way [[Agile]] is actually practiced, so most "Agile teams" you meet are really doing Scrum.
> - The fixed cadence creates a reliable heartbeat of planning, building, and reviewing.
> - The defined roles and ceremonies reduce confusion about who decides what and when problems get surfaced.
> - The retrospective builds in continuous improvement, so the team gets better over time, not just the product.

## Example
A typical Scrum week: Monday is sprint planning, where the team pulls items from the [[Backlog]] into the sprint. Every morning there's a 15-minute [[Standup]]. Two weeks later, they demo the finished work in a sprint review, then hold a retrospective to discuss what to do differently — and the cycle starts again.

## Diagram
```mermaid
flowchart LR
    Backlog[Product backlog] --> Planning[Sprint planning]
    Planning --> Sprint[Two week sprint]
    Sprint --> Standup[Daily standup]
    Standup --> Sprint
    Sprint --> Review[Sprint review]
    Review --> Retro[Retrospective]
    Retro -->|next cycle| Planning
```

> [!warning] Common pitfalls
> - Doing the ceremonies mechanically while ignoring the point ("we have standups, so we're Agile") — process without the spirit.
> - Letting the daily standup balloon into a long status meeting instead of a quick sync on progress and blockers.
> - Cramming too much into a [[Sprint]], so nothing actually finishes and work spills over repeatedly.
> - Treating the Scrum Master as a boss; the role is to remove obstacles and protect the process, not to assign tasks.

## Review
How does Scrum relate to Agile?::Agile is the philosophy of building in small steps with feedback, and Scrum is one popular, structured recipe for actually doing it with a defined rhythm, roles, and ceremonies. #flashcard
What are the three defined roles in Scrum?::A Product Owner who decides priorities, a Scrum Master who keeps the process healthy, and the developers who build. #flashcard
What is the purpose of the sprint retrospective?::To discuss how the team can improve, building continuous improvement into the process so the team gets better over time, not just the product. #flashcard

> [!info]- Learn more
> - [What is Scrum? Guide to the Agile Framework (Atlassian)](https://www.atlassian.com/agile/scrum)
> - [The Scrum Events (Scrum Alliance)](https://resources.scrumalliance.org/Article/scrum-events)

## Related concepts
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Sprint]] — A short, fixed time box (often 2 weeks) to complete a set of work.
- [[Standup]] — A brief daily meeting where the team syncs on progress and blockers.
- [[Kanban]] — A visual method managing work as cards moving across columns (To Do, Doing, Done).

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
