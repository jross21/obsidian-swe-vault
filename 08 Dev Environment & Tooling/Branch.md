---
title: "Branch"
aliases: []
tags: ["dev-tooling/version-control", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Version control"
status: new
level: intermediate
---

# Branch

> [!abstract] In a nutshell
> A separate line of development that lets you work without affecting the main code.

## What it is
A branch in [[Git]] is a separate line of development — your own private copy of the project where you can make changes safely. While you experiment on your branch, the main code stays untouched, so nothing you try can break what everyone else is using.

When your work is ready, you combine it back into the main code. That combining step is called a [[Merge]], and on shared projects it usually happens after others review the changes. This setup means many people can build different features at the same time without stepping on each other.

Think of it like everyone editing their own copy of a group essay. You each draft your section separately, so no one's edits clobber anyone else's, and only when a section is polished do you fold it back into the master document.

> [!tip] Why it matters
> - It lets people build features in parallel without interfering with one another.
> - It keeps the main code stable while risky or unfinished work happens off to the side.
> - It makes review possible — a branch can be checked over before it joins the main code.

## Example
A developer creates a branch named `feature/login` to build a new login screen. They commit freely on that branch; when it works, they open a request to [[Merge]] it into the main branch for the team to review.

## Diagram
```mermaid
gitGraph
    commit
    commit
    branch feature/login
    checkout feature/login
    commit
    commit
    checkout main
    merge feature/login
    commit
```

> [!warning] Common pitfalls
> - Letting a branch live too long, so it drifts far from the main code and becomes painful to [[Merge]].
> - Committing directly to the main branch when a separate branch would have been safer.
> - Forgetting which branch you're on and making changes in the wrong place.

## Review
What is a branch in Git and what does it protect?::A separate line of development where you can make changes safely while the main code stays untouched, so experiments can't break what everyone else uses. #flashcard
How does branching enable a team to build features in parallel?::Each person works on their own branch without stepping on others, then merges back into the main code only when their work is ready. #flashcard
Why is letting a branch live too long a pitfall?::It drifts far from the main code and becomes painful to merge. #flashcard

> [!info]- Learn more
> - [Git Book — Branches in a Nutshell](https://git-scm.com/book/en/v2/Git-Branching-Branches-in-a-Nutshell)
> - [Using Branches — Atlassian Git Tutorial](https://www.atlassian.com/git/tutorials/using-branches)
> - [git branch — git-tower](https://www.git-tower.com/learn/git/commands/git-branch/)

## Related concepts
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Merge]] — Merging combines branches; a PR proposes and reviews changes before merging.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
