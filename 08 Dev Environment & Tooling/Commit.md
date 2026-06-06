---
title: "Commit"
aliases: []
tags: ["dev-tooling/version-control", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Version control"
status: new
level: intermediate
---

# Commit

> [!abstract] In a nutshell
> A saved snapshot of changes in Git, paired with a message describing what changed.

## What it is
A commit is a saved snapshot of your work in [[Git]]. When you commit, you tell Git, "this batch of changes belongs together — remember it." Git stores exactly what you changed and attaches a short message explaining why, so the project's history reads like a clear, labeled timeline.

A commit is the basic unit of recorded progress in [[Version control]]. Each one builds on the ones before it, so the full chain of commits tells the story of how the project got to where it is. Good commit messages make that story easy to follow.

Think of it like saving a checkpoint in a video game, but with a sticky note attached saying what you just did. If something goes wrong later, you can return to a checkpoint — and the notes tell you exactly what each one was.

> [!tip] Why it matters
> - A commit is the unit of recorded progress — it is how your work officially gets saved into history.
> - Clear commit messages help your teammates (and future you) understand why a change was made.
> - Small, focused commits make it easy to review changes and revert just the part that caused a problem.

## Example
```bash
git commit -m "Fix login bug"
```
This saves all the staged changes as one snapshot, labeled with the message "Fix login bug" so anyone scanning the history knows what it did.

## Diagram
```mermaid
flowchart LR
    Working[Working changes] --> Staged[git add staged files]
    Staged --> Commit[Commit snapshot plus message]
    Commit --> C1[Commit Fix login bug]
    C1 --> C2[Next commit builds on it]
    C2 --> Timeline[Labeled history timeline]
```

> [!warning] Common pitfalls
> - Writing vague messages like "update" or "stuff" that tell the reader nothing.
> - Cramming many unrelated changes into one giant commit, making it hard to review or undo.
> - Forgetting that committing only saves locally — you still need to share it (push) for teammates to see it.

## Review
What is a commit in Git?::A saved snapshot of staged changes paired with a message describing what changed, forming the basic unit of recorded progress. #flashcard
Why does committing alone not make your work visible to teammates?::Committing only saves locally; you still need to push it for others to see it. #flashcard
What makes a good commit message and scope?::A clear message explaining why the change was made, on a small focused set of related changes that is easy to review and revert. #flashcard

> [!info]- Learn more
> - [git-commit Documentation — git-scm](https://git-scm.com/docs/git-commit)
> - [Git Guides — git commit](https://github.com/git-guides/git-commit)
> - [What is Git Commit? — GeeksforGeeks](https://www.geeksforgeeks.org/git/what-is-git-commit/)

## Related concepts
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Version control]] — Recording and managing changes to files over time so you can review or revert.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
