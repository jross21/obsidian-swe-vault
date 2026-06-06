---
title: "GitHub / GitLab"
aliases: ["GitHub / GitLab", "GitLab"]
tags: ["dev-tooling/product", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Product"
status: new
level: intermediate
---

# GitHub

> [!abstract] In a nutshell
> Web platforms that host your Git repositories online and add collaboration tools on top, like reviewing code and tracking issues.

## What it is
[[Git]] is the system that tracks changes to your code, but Git by itself lives on your own computer. **GitHub** and **GitLab** are websites that store your [[Repository]] in the cloud so it has a shared home everyone on a team can reach.

On top of just storing code, these platforms add the tools teams need to work together: opening a [[Pull request]] to propose changes, leaving comments during [[Code review]], tracking bugs and tasks as "issues," and running automated checks through [[CI]]. They turn raw version control into a full collaboration hub.

It's a bit like the difference between saving a document on your laptop versus putting it in a shared online folder where the whole team can see it, comment, and track every revision. The file system is Git; the shared online folder with all the extra features is GitHub or GitLab.

> [!tip] Why it matters
> - It's where code lives so distributed teams can collaborate on the same project.
> - Your public profile and projects double as a portfolio that employers actually look at.
> - It centralizes reviews, issue tracking, and automation in one place.

## Example
Cloning a project from GitHub to your machine:
```bash
git clone https://github.com/torvalds/linux.git
```
You can then browse the same project on github.com to read its history, open issues, and review pull requests in your browser.

## Diagram
```mermaid
flowchart TD
    Local[Local Git repository] -->|git push| Host[GitHub or GitLab cloud repo]
    Host --> PR[Pull requests]
    Host --> Issues[Issue tracking]
    Host --> Review[Code review]
    Host --> CI[CI automated checks]
    Host -->|git clone or pull| Teammate[Teammate machine]
```

> [!warning] Common pitfalls
> - Confusing GitHub with [[Git]] itself — Git is the underlying tool; GitHub is one of several websites that host it.
> - Accidentally pushing secrets (passwords, API keys) into a public repository where anyone can read them.
> - Assuming GitHub and GitLab are identical — they're very similar but have different features, pricing, and built-in automation.

## Review
What do GitHub and GitLab add on top of plain Git?::They host your repository in the cloud and add collaboration tools like pull requests, code review, issue tracking, and CI automation. #flashcard
Why is confusing GitHub with Git itself a mistake?::Git is the underlying tool that tracks changes locally; GitHub is one of several websites that host Git repositories online. #flashcard
What is a common security pitfall when pushing to a public repository?::Accidentally pushing secrets like passwords or API keys, where anyone can read them. #flashcard

> [!info]- Learn more
> - [GitHub Docs — About Git](https://docs.github.com/en/get-started/using-git/about-git)
> - [GitLab Docs](https://docs.gitlab.com/)
> - [Git Hosting Platforms (GitHub, GitLab, Bitbucket) — apxml](https://apxml.com/courses/getting-started-with-git/chapter-5-working-with-remote-repositories/git-hosting-platforms)

## Connections
contrast:: [[Git]]

## Related concepts
- [[Git]] — A system that tracks every change to your code and enables collaboration.
- [[Repository]] — A project's complete folder of code plus its full version history.
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
