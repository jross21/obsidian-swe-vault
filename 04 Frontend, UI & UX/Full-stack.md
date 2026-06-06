---
title: "Full-stack"
aliases: []
tags: ["frontend/concept", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# Full-stack

> [!abstract] In a nutshell
> Working across both the frontend and the backend of an application.

## What it is
Software apps are usually split into two halves. The [[Frontend]] is what users see and touch in their browser or phone. The [[Backend]] is the hidden server-side part that stores data and runs the core logic. "Full-stack" simply means working on both halves rather than specializing in just one.

A full-stack developer can build a feature from top to bottom: design the button a user clicks, write the [[API]] call that sends the request, handle that request on the server, save it to the [[Database]], and send the answer back to the screen. The "stack" is the whole pile of technologies, from the screen down to the data store.

Think of a homebuilder who can do both the visible finishing work (paint, fixtures, the kitchen you'll actually use) and the structural work behind the walls (plumbing, wiring, foundation). They aren't the deepest expert in any single trade, but they understand how the whole house fits together.

> [!tip] Why it matters
> - Full-stack developers can build a complete feature end to end without waiting on other people for each piece.
> - They're versatile and valuable on small teams and startups, where one person often wears many hats.
> - Understanding both sides helps you design better connections between the [[Frontend]] and [[Backend]].

## Example
A full-stack developer adds a "save to favorites" feature: they create the heart icon in [[React]], write the [[API]] endpoint on the server, add a "favorites" table in the [[Database]], and wire it all so a click instantly saves and shows the result.

## Diagram
```mermaid
flowchart LR
    User[User]
    UI[Frontend UI]
    API[API call]
    Server[Backend logic]
    DB[Database]
    User --> UI
    UI -->|request| API --> Server
    Server -->|query| DB
    DB -->|data| Server
    Server -->|response| UI
    UI -->|render| User
```

> [!warning] Common pitfalls
> - Expecting to be equally expert at everything — most full-stack developers lean stronger toward either frontend or backend.
> - Thinking "full-stack" means you must know every tool; it really means comfort moving across the whole stack.
> - Neglecting depth: jack-of-all-trades skills still need solid fundamentals in each layer to avoid shaky code.

## Review
What does "full-stack" actually mean?::Working across both halves of an app, the frontend and the backend, rather than specializing in just one. #flashcard
Why are full-stack developers especially valuable on small teams and startups?::They can build a complete feature end to end without waiting on others for each piece, so one person can wear many hats. #flashcard
Does being full-stack mean being an equal expert at everything?::No; most full-stack developers lean stronger toward either frontend or backend, but stay comfortable moving across the whole stack. #flashcard

> [!info]- Learn more
> - [What is Full Stack Development? - AWS](https://aws.amazon.com/what-is/full-stack-development/)
> - [What is a Full Stack Developer? - freeCodeCamp](https://www.freecodecamp.org/news/what-is-a-full-stack-developer-back-end-front-end-full-stack-engineer/)

## Related concepts
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
