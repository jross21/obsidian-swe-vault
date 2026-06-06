---
title: "Documentation"
aliases: []
tags: ["sdlc/practice", "type/practice"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Documentation

> [!abstract] In a nutshell
> Written explanations of how code or a system works and how to use it.

## What it is
Documentation is the written material that explains a piece of software: what it does, how to set it up, how to use it, and how it's put together. It can live in a project's [[README]], in comments inside the code, on a wiki, or as a full reference describing every part of an [[API]]. The goal is simple — let a human understand the system without having to reverse-engineer it from scratch.

Code tells the computer what to do, but it rarely tells a *person* why it was done that way or how to get started. Documentation fills that gap. It's written for future readers: new teammates, users of your [[Library]], or even yourself six months from now after you've forgotten the details.

Think of it like the manual and recipe card that come with a kitchen appliance. The machine works without them, but the manual is what lets a stranger walk up, plug it in, and use it correctly instead of guessing and breaking something.

> [!tip] Why it matters
> - Saves enormous time for you and others later — answering a question once in writing beats answering it ten times in person.
> - Lets new people get productive faster instead of interrupting everyone to ask how things work.
> - Reduces the "bus factor" — knowledge isn't trapped in one person's head.
> - Makes a [[Library]] or [[API]] usable by outsiders, which is often the difference between adoption and abandonment.

## Example
A project's [[README]] gives a newcomer everything they need to start:

```markdown
# Weather CLI

Get the forecast from your terminal.

## Install
    npm install -g weather-cli

## Usage
    weather "San Francisco"
```

In a few lines, someone who's never seen the project can install and run it.

> [!warning] Common pitfalls
> - Writing it once and never updating it, so it slowly drifts from the actual [[Codebase]] and starts misleading people.
> - Explaining *what* the code does (which the code already shows) instead of *why* it does it.
> - Assuming knowledge the reader doesn't have, leaving beginners stuck.
> - Treating documentation as optional and putting it off until "later" that never comes.

## Review
What gap does documentation fill that the code itself can't?::Code tells the computer what to do, but documentation tells a person *why* it was done that way and how to get started. #flashcard
How does documentation reduce the "bus factor"?::By writing knowledge down so it isn't trapped in one person's head, the team isn't crippled if that person leaves. #flashcard
What's the difference between good documentation and a common pitfall?::Good docs explain *why* the code does something; a common pitfall is explaining *what* it does, which the code already shows. #flashcard

> [!info]- Learn more
> - [Documentation Best Practices (Google styleguide)](https://google.github.io/styleguide/docguide/best_practices.html)
> - [Essential Sections for a README Project (Welcome to the Jungle)](https://www.welcometothejungle.com/en/articles/btc-readme-documentation-best-practices)

## Related concepts
- [[README]]
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Codebase]]

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
