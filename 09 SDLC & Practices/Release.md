---
title: "Release"
aliases: []
tags: ["sdlc/more-concepts", "type/practice"]
category: "SDLC & Practices"
sub-category: "More concepts"
status: new
level: intermediate
---

# Release

> [!abstract] In a nutshell
> A release is a specific, labeled version of software that is made available to users, marking the point where new work officially reaches the people it was built for.

## What it is
A release is a packaged-up version of your software that you hand off to an audience, whether that is paying customers, colleagues, or the public. It bundles a set of finished changes under one clear label, usually a version number, so everyone knows exactly which state of the software they are dealing with.

Releases are tied closely to two other ideas. *Versioning* gives each release a unique name, most commonly using Semantic Versioning (like 2.4.1). *Deployment* is the act of installing that version onto servers so it actually runs. A release is the "this is ready for users" decision; deployment is the mechanical step of putting it live.

Think of it like publishing a book. The manuscript goes through many drafts (your daily work), but a release is the moment a specific edition gets printed, given an edition number, and put on shelves for readers. Everyone can now point to "the second edition" and know precisely what they mean.

> [!tip] Why it matters
> - It gives a clear, named checkpoint so teams and users agree on what is live.
> - Version numbers make it easy to track what changed and to roll back if something breaks.
> - Planning releases keeps risky changes from reaching users unexpectedly.
> - It separates "the code is finished" from "the code is now live," which are different decisions.

## Example
Semantic version numbers communicate the size of the change in each release.

```text
1.4.2  ->  1.4.3   patch:  bug fixes only, safe to take
1.4.2  ->  1.5.0   minor:  new features, no breaking changes
1.4.2  ->  2.0.0   major:  breaking changes, upgrade carefully
```

## Diagram
```mermaid
flowchart LR
    A[Code finished] --> B[Bundle as version 1.5.0]
    B --> C[Release: ready for users]
    C --> D[Deploy to servers]
    D --> E[Users get new version]
    E -.problem.-> F[Roll back to 1.4.2]
```

> [!warning] Common pitfalls
> - Confusing release with deployment; you can deploy code without releasing it to users yet.
> - Skipping version numbers, which makes it impossible to say what changed or to roll back cleanly.
> - Bumping the wrong part of a semantic version, hiding breaking changes behind a small number.
> - Releasing huge batches of changes at once, which makes failures hard to pinpoint.

## Review
What is a release in software?::A specific, labeled version of software made available to its intended users. #flashcard
How does a release differ from a deployment?::A release is the decision that a version is ready for users; deployment is the act of putting that version live on servers. #flashcard
In semantic versioning, what does bumping the major number signal?::A breaking change that may require users to upgrade carefully. #flashcard

## Related concepts
- Semantic Versioning — the common scheme for numbering releases.
- [[Deployment]] — the step that puts a release onto running servers.
- [[CI|CI-CD]] — pipelines that automate building, testing, and shipping releases.
- [[Feature Flag]] — a way to release code while keeping features hidden until ready.
- [[Rollback]] — reverting to an earlier release when a new one fails.

> [!info]- Learn more
> - [Software versioning (Wikipedia)](https://en.wikipedia.org/wiki/Software_versioning)
> - [Software Release Versioning - Guide and Best Practices (LaunchDarkly)](https://launchdarkly.com/blog/software-release-versioning/)
> - [The Essential Guide to Release Management (Smartsheet)](https://www.smartsheet.com/release-management-process)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
