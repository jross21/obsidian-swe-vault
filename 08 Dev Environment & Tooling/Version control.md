---
title: "Version control"
aliases: []
tags: ["dev-tooling/concept", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Concept"
status: new
level: intermediate
---

# Version control

> [!abstract] In a nutshell
> Recording and managing changes to files over time so you can review or revert them.

## What it is
Version control is the practice of keeping a record of every change made to your files, so you always know what changed, when, and why. Instead of saving over your old work, the system stores each version, letting you go back to any earlier point.

This matters most for code, where small changes can have big effects. With version control you can review the history of a project, see exactly what a change touched, and revert (undo) something that turned out to be a mistake — without losing everything you did afterward. The most widely used tool for this is [[Git]].

Think of it like the "undo" button in an app, but with a memory that never forgets and labels for every step. You can rewind not just one action, but jump to how things looked last Tuesday, compare it to today, and pick which version to keep.

> [!tip] Why it matters
> - It lets teams work together without overwriting each other's changes.
> - It makes mistakes recoverable — you can revert to a known-good version.
> - It creates a clear history, so anyone can see how and why the project changed over time.

## Example
A team builds a website using [[Git]]. One person's change accidentally breaks the homepage. Because every [[Commit]] is recorded, they revert to yesterday's working version in seconds and fix the bug calmly instead of scrambling to reconstruct lost code.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> V1
    V1 --> V2: commit change
    V2 --> V3: commit change
    V3 --> Broken: change breaks site
    Broken --> V3: revert to known good
    V3 --> [*]
```

> [!warning] Common pitfalls
> - Confusing the concept (version control) with one tool that does it ([[Git]]) — Git is the most common, but the idea is broader.
> - Saving huge, infrequent snapshots instead of small, frequent [[Commit]]s, which makes history hard to follow.
> - Assuming it only helps big teams — even a solo developer benefits from being able to undo and review.

## Review
What problem does version control solve for a team working on the same files?::It records every change over time, so teammates can collaborate without overwriting each other and can revert to a known-good version. #flashcard
Why is version control the concept distinct from Git the tool?::Version control is the broad practice of tracking changes; Git is just the most common tool that implements it. #flashcard
Why are small, frequent commits better than huge, infrequent snapshots?::They keep the history easy to follow and let you revert just the part that caused a problem. #flashcard

> [!info]- Learn more
> - [What is version control? — Atlassian](https://www.atlassian.com/git/tutorials/what-is-version-control)
> - [Git Book — About Version Control](https://git-scm.com/book/ms/v2/Getting-Started-About-Version-Control)
> - [Version control — MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Version_control)

## Related concepts
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[GitHub]] — Web platforms that host Git repositories and add collaboration tools.
- [[Commit]] — A saved snapshot of changes in Git, with a message describing them.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
