---
title: "Kanban"
aliases: []
tags: ["sdlc/framework", "type/practice"]
category: "SDLC & Practices"
sub-category: "Framework"
status: new
level: intermediate
---

# Kanban

> [!abstract] In a nutshell
> A visual method for managing work as cards that move across columns like To Do, Doing, and Done.

## What it is
Kanban is a way to manage work by making it visible. You put every task on a card, and you arrange cards into columns that represent stages of progress — typically "To Do," "Doing," and "Done." As work proceeds, a card slides from left to right across the board. At a glance, anyone can see what's waiting, what's in progress, and what's finished.

Unlike [[Scrum]], Kanban doesn't use fixed [[Sprint|sprints]]. Work flows continuously: as soon as you finish one card, you pull the next from "To Do." A key idea is limiting how many cards can sit in "Doing" at once (a "work-in-progress limit"), which stops the team from starting everything and finishing nothing — and makes bottlenecks obvious.

Picture a kitchen's order ticket rail during a dinner rush. New orders come in on the left, move along as the cooks work them, and get pulled when the dish is plated. If tickets pile up at one station, everyone can see the jam instantly. Kanban brings that same visible flow to software work.

> [!tip] Why it matters
> - It's great for continuous flow — ideal when work arrives steadily rather than in planned batches (like support or maintenance).
> - It makes bottlenecks visible: if cards pile up in one column, you can see exactly where work is stuck.
> - Work-in-progress limits keep teams from overloading themselves and encourage finishing before starting.
> - It's lightweight and flexible — you can adopt it without the roles and ceremonies of [[Scrum]].

## Example
A Trello or Jira board with three columns: **To Do | Doing | Done**. A card reading "Fix login bug" starts in To Do, moves to Doing when someone picks it up, and lands in Done when it ships. The team caps "Doing" at, say, three cards so nobody juggles too much at once.

> [!warning] Common pitfalls
> - Skipping work-in-progress limits, which lets everything start and nothing finish — the main benefit lost.
> - Treating the board as decoration instead of keeping it honestly up to date.
> - Letting the "To Do" column become an endless dumping ground with no prioritization (that's what a [[Backlog]] discipline helps with).
> - Assuming Kanban means "no process" — the flow and the limits *are* the process.

## Review
How does Kanban differ from Scrum in how work flows?::Kanban has no fixed sprints; work flows continuously, and as soon as you finish one card you pull the next from "To Do." #flashcard
What is a work-in-progress (WIP) limit and what does it accomplish?::A cap on how many cards can sit in "Doing" at once, which stops the team from starting everything and finishing nothing, and makes bottlenecks obvious. #flashcard
Why is skipping WIP limits the main pitfall in Kanban?::Without them everything starts and nothing finishes, losing the method's central benefit of focused, completed flow. #flashcard

> [!info]- Learn more
> - [What is Kanban in Project Management? (Atlassian)](https://www.atlassian.com/agile/kanban)
> - [Working with WIP limits for kanban (Atlassian)](https://www.atlassian.com/agile/kanban/wip-limits)

## Related concepts
- [[Agile]] — An iterative approach delivering software in small, frequent increments with feedback.
- [[Scrum]] — An Agile framework using fixed sprints, defined roles, and regular ceremonies.
- [[Backlog]] — The prioritized list of everything that might be built.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
