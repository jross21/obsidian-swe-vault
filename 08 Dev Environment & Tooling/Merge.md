---
title: "Merge / pull request (PR)"
aliases: ["Merge / pull request", "Merge / pull request (PR)", "PR", "pull request", "pull request (PR)"]
tags: ["dev-tooling/version-control", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Version control"
status: new
level: intermediate
---

# Merge

> [!abstract] In a nutshell
> Merging combines two branches of code into one, while a pull request proposes those changes and lets teammates review them before they're merged.

## What it is
When you work on code, you often do it on a separate [[Branch]] so your changes don't disturb the main version everyone shares. A **merge** is the act of taking the work from one branch and folding it back into another, so the two lines of development become one.

A **pull request** (PR) is the polite, structured way to ask for that merge. Instead of merging your changes yourself, you open a PR that says "here's what I changed, please look it over." Teammates can comment, suggest fixes, and approve it. Once it's approved, the branch gets merged.

Think of it like editing a shared document. A merge is the moment your edits get accepted into the master copy. A pull request is the note you attach saying "I've made these changes, can someone double-check before we make them official?"

> [!tip] Why it matters
> - It's the core team workflow for reviewing and integrating code safely.
> - A [[Pull request]] creates a clear record of what changed, why, and who approved it.
> - It catches mistakes early, before they reach the shared codebase, through [[Code review]].

## Example
A typical flow on the command line and the web:
```bash
git checkout -b add-login-button   # make a branch
# ...edit files...
git commit -m "Add login button"
git push origin add-login-button   # push it up, then open a PR in the web UI
```
On [[GitHub]] you then click "New pull request," teammates review, and clicking "Merge" combines your branch into main.

## Diagram
```mermaid
sequenceDiagram
    participant Dev as Developer
    participant Branch as Feature branch
    participant PR as Pull request
    participant Main as Main branch
    Dev->>Branch: commit and push changes
    Branch->>PR: open pull request
    PR->>Dev: teammates review and comment
    Dev->>PR: address feedback and approve
    PR->>Main: merge branch into main
```

> [!warning] Common pitfalls
> - Confusing the merge with the PR: the PR is the proposal and discussion; the merge is the actual combining of code.
> - Forgetting that a **merge conflict** can happen when two people change the same lines — [[Git]] asks you to resolve it by hand.
> - Merging without review, which defeats the safety purpose of the whole workflow.
> - Letting a PR grow huge; smaller PRs are far easier to review well.

## Review
What is the difference between a merge and a pull request?::A merge is the act of combining two branches into one; a pull request is the structured proposal to make that merge, allowing teammates to review before it happens. #flashcard
When does a merge conflict occur and how is it resolved?::When two people change the same lines; Git asks you to resolve it by hand before the merge can complete. #flashcard
Why are smaller pull requests preferable to huge ones?::Smaller PRs are far easier to review well, so mistakes are caught before reaching the shared codebase. #flashcard

> [!info]- Learn more
> - [What Is a Pull Request? — Atlassian](https://www.atlassian.com/git/tutorials/making-a-pull-request)
> - [Merging a pull request — GitHub Docs](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request)
> - [About merge methods on GitHub — GitHub Docs](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/about-merge-methods-on-github)

## Related concepts
- [[Branch]] — A separate line of development so you can work without affecting the main code.
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Code review]] — Having teammates examine your code before it's merged.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
