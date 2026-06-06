---
title: "Git"
aliases: []
tags: ["dev-tooling/version-control", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Version control"
status: new
level: intermediate
---

# Git

> [!abstract] In a nutshell
> A system that tracks every change to your code and lets people collaborate safely.

## What it is
Git is a tool that keeps a complete history of every change made to a set of files — usually code. Each time you save a meaningful chunk of work as a [[Commit]], Git records exactly what changed, who changed it, and when. This is called [[Version control]].

Because Git remembers everything, you can look back at old versions, undo mistakes, and see how a project evolved. It also lets many people work on the same project at once. Each person can work on their own [[Branch]] — a separate line of development — and later combine their work.

Think of it like the version history in a shared document, but far more powerful. Instead of one running timeline, Git lets several people each keep their own draft, experiment freely, and then merge the good parts together without overwriting each other.

> [!tip] Why it matters
> - It is the universal standard for version control — practically every software team uses it.
> - It lets you undo mistakes and recover old versions instead of losing work.
> - It makes collaboration safe: teammates can work in parallel and combine changes deliberately.
> - It is non-negotiable to learn; knowing Git is expected of nearly every developer.

## Example
```bash
git add .                       # stage your changed files
git commit -m "Fix login bug"   # save a snapshot with a message
git push                        # send your commits to a shared server
```
These three commands save your work locally and then share it with your team.

## Diagram
```mermaid
flowchart LR
    Edit[Edit files] --> Stage[git add stage changes]
    Stage --> Commit[git commit save snapshot]
    Commit --> History[Local history of commits]
    History --> Push[git push to shared server]
    Push --> Team[Teammates pull changes]
```

> [!warning] Common pitfalls
> - Confusing Git (the tool) with [[GitHub]] (a website that hosts Git projects) — they are not the same thing.
> - Writing vague [[Commit]] messages like "stuff" that don't help anyone later.
> - Forgetting to `push`, so your saved work never reaches teammates.
> - Being afraid to experiment — a [[Branch]] exists precisely so you can try things safely.

## Review
What does Git record each time you make a commit?::Exactly what changed, who changed it, and when, building a complete history of the project. #flashcard
How does a branch let teammates work in parallel safely?::Each person works on a separate line of development and later merges the good parts without overwriting each other. #flashcard
What is the difference between Git and GitHub?::Git is the version-control tool itself; GitHub is a website that hosts Git projects and adds collaboration tools. #flashcard

> [!info]- Learn more
> - [Git - About Version Control (Pro Git book)](https://git-scm.com/book/en/v2/Getting-Started-About-Version-Control)
> - [What Is Git Version Control? (GeeksforGeeks)](https://www.geeksforgeeks.org/git/what-is-git-version-control/)

## Connections
contrast:: [[GitHub]]

## Related concepts
- [[Version control]] — Recording and managing changes to files over time so you can review or revert.
- [[GitHub]] — Web platforms that host Git repositories and add collaboration tools.
- [[Commit]] — A saved snapshot of changes in Git, with a message describing them.
- [[Branch]] — A separate line of development so you can work without affecting the main code.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
