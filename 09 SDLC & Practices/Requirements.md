---
title: "Requirements"
aliases: []
tags: ["sdlc/process", "type/practice"]
category: "SDLC & Practices"
sub-category: "Process"
status: new
level: advanced
---

# Requirements

> [!abstract] In a nutshell
> A clear statement of what software must do and the constraints it must meet.

## What it is
Requirements describe what a piece of software needs to accomplish before anyone starts building it. They answer questions like "What should this feature do?", "Who is it for?", and "What limits must it respect?" (such as speed, security, or how many people it must support at once).

There are roughly two flavors. *Functional* requirements describe behavior ("users can reset their password by email"). *Non-functional* requirements describe qualities and constraints ("the page must load in under two seconds"). Together they form the agreed-upon definition of what "done" means.

Think of building a house. Before any concrete is poured, you agree on the blueprint: three bedrooms, two bathrooms, must withstand local weather. Requirements are that blueprint for software. Skip it, and you might build a beautiful house with no door to the kitchen.

> [!tip] Why it matters
> - Vague or missing requirements are one of the top causes of failed projects, wasted money, and rebuilt work.
> - They give everyone (developers, designers, customers) a shared target so the team builds the *right* thing, not just *a* thing.
> - They make it possible to know when a feature is actually finished, and to test whether it works.

## Example
A weak requirement versus a clear one:

> Weak: "The site should be fast and handle lots of users."
> Clear: "The product page must load in under 2 seconds and the system must support 1000 simultaneous users without errors."

The clear version can be designed for, built toward, and tested against.

## Diagram
```mermaid
flowchart TD
    Stakeholders[Stakeholders<br/>and Users] --> Gather[Gather needs]
    Gather --> Functional[Functional<br/>what it does]
    Gather --> NonFunctional[Non functional<br/>qualities and limits]
    Functional --> Spec[Agreed requirements]
    NonFunctional --> Spec
    Spec --> Build[Design and build]
    Build --> Verify[Test against requirements]
    Verify --> Spec
```

> [!warning] Common pitfalls
> - Writing requirements that are too vague to verify ("must be user-friendly").
> - Confusing a solution with a requirement, e.g. demanding a specific technology when you only care about the outcome.
> - Forgetting non-functional needs like performance, security, and accessibility until it is too late to add them cheaply.
> - Treating requirements as frozen forever instead of refining them as you learn more.

## Review
What is the difference between functional and non-functional requirements?::Functional requirements describe what the system must do (behavior); non-functional requirements describe qualities and constraints like speed, security, or scale. #flashcard
What makes a requirement "clear" rather than "weak"?::A clear requirement is specific and verifiable (e.g. "load in under 2 seconds, support 1000 simultaneous users") rather than vague ("fast and handle lots of users"). #flashcard
Why do good requirements matter so much?::Vague or missing requirements are a top cause of failed projects; clear ones give a shared target and let you test whether a feature is actually done. #flashcard

> [!info]- Learn more
> - [Functional vs. nonfunctional requirements in software engineering (TechTarget)](https://www.techtarget.com/searchsoftwarequality/answer/Functional-and-nonfunctional-requirements)
> - [Functional and Non Functional Requirements (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/functional-vs-non-functional-requirements/)

## Connections
prerequisite:: [[User story]]

## Related concepts
- [[User story]] — A short, user-focused description of a feature ('As a user, I want...').
- [[SDLC]] — The full process of building software: plan, design, build, test, deploy, maintain.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
