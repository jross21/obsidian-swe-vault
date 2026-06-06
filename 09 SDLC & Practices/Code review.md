---
title: "Code review"
aliases: []
tags: ["sdlc/practice", "type/practice"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Code review

> [!abstract] In a nutshell
> Having teammates examine your code before it's merged.

## What it is
A code review is when one or more teammates read through the changes you wrote and give feedback before those changes are combined into the shared codebase. Usually this happens through a pull request (a proposed set of changes), where reviewers leave comments, ask questions, suggest improvements, and ultimately approve the change or request edits. Nothing gets merged until a reviewer signs off.

The reviewer is looking for several things at once: Does the code actually work and handle edge cases? Is it clear enough that others will understand it later? Does it follow the team's conventions and avoid introducing a [[Bug]] or security hole? It is as much about catching mistakes as it is about keeping the codebase consistent and shareable.

Think of a second editor reading an article before it's published. A fresh pair of eyes catches typos, confusing sentences, and factual errors the author was too close to notice. Code review is that editorial pass for software.

> [!tip] Why it matters
> - Catches bugs and design problems early, while they are still cheap to fix.
> - Spreads knowledge across the team, so more than one person understands each part of the system.
> - Raises overall quality and consistency, since code must meet a shared bar before it ships.
> - Acts as a gentle teaching loop where people learn better techniques from each other.

## Example
A reviewer leaving a comment on a pull request:

> "This loop will crash if the list is empty, can you add a check for that before line 12? Otherwise this looks great."

The author fixes it and updates the [[Pull request]], and only then does the reviewer approve the [[Merge]].

> [!warning] Common pitfalls
> - Rubber-stamping ("looks good to me") without actually reading the change.
> - Making reviews about personal style preferences instead of real correctness and clarity issues.
> - Submitting giant changes that are too large to review carefully, so problems slip through.
> - Delivering feedback harshly; reviews should critique the code, not attack the person.

## Review
Beyond catching bugs, what is a reviewer checking for in a code review?::Whether the code works and handles edge cases, is clear enough for others to understand later, follows team conventions, and avoids bugs or security holes. #flashcard
Besides quality, what team benefit does code review provide?::It spreads knowledge so more than one person understands each part of the system, and acts as a gentle teaching loop. #flashcard
Why are giant changes a code-review pitfall?::They are too large to review carefully, so problems slip through; smaller, focused changes get higher-quality feedback. #flashcard

> [!info]- Learn more
> - [Pull Request Best Practices - Codacy](https://blog.codacy.com/pull-request-best-practices)
> - [Best Practices for Pull Request Reviews - Code Climate](https://codeclimate.com/blog/pull-request-reviews-best-practices)

## Related concepts
- [[Merge]] — Merging combines branches; a PR proposes and reviews changes before merging.
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Quality]]

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
