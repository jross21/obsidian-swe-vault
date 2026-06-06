---
title: "Repository (repo)"
aliases: ["repo", "Repository (repo)"]
tags: ["dev-tooling/concept", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Concept"
status: new
level: intermediate
---

# Repository

> [!abstract] In a nutshell
> A project's complete folder of code plus its full version history, all tracked together as one unit.

## What it is
A **repository** (or "repo" for short) is the home for everything in a software project: all the source files, plus a hidden record of every change ever made to them. It's not just the current snapshot of your code — it's the whole story of how the code got to where it is.

This history is what makes a repo special. Because [[Git]] tracks every commit, you can see who changed what and when, go back to an older version, or compare two points in time. The folder of files and that change log live together as one package.

Imagine a recipe binder where, instead of just holding the latest version of each recipe, it also keeps every past draft with notes on what you tweaked. A repository is that binder for a [[Codebase]]: the current recipes and the complete trail of edits.

> [!tip] Why it matters
> - It's the container that holds a codebase and all its changes together.
> - It lets a team collaborate on the same project without losing track of who did what.
> - Hosting a repo on [[GitHub]] gives it a shared online home and backup.

## Example
Turning a normal folder into a repository:
```bash
cd my-project
git init        # creates a new, empty repository here
git add .       # start tracking the files
git commit -m "First commit"
```
After this, `my-project` is a repo: the files plus a growing history Git manages for you.

> [!warning] Common pitfalls
> - Thinking a repo is just a folder of files — the version history is the part that makes it a repository.
> - Putting unrelated projects in one giant repo, which makes history and permissions messy.
> - Committing huge files or generated output that bloat the repo and slow everyone down.

## Review
What does a repository contain beyond the current source files?::A hidden record of every change ever made — the complete version history — tracked together with the files as one unit. #flashcard
What turns an ordinary folder into a Git repository?::Running git init, which creates the hidden tracking structure so Git can record a history of changes. #flashcard
Why is putting unrelated projects in one giant repo a pitfall?::It makes history and permissions messy; separate projects are better kept in separate repos. #flashcard

> [!info]- Learn more
> - [About repositories — GitHub Docs](https://docs.github.com/en/repositories/creating-and-managing-repositories/about-repositories)
> - [Getting a Git Repository — git-scm](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository)
> - [What is a Git Repository? — GeeksforGeeks](https://www.geeksforgeeks.org/git/what-is-a-git-repository/)

## Related concepts
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Codebase]]
- [[GitHub]] — Web platforms that host Git repositories and add collaboration tools.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
