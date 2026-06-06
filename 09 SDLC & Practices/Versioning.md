---
title: "Versioning (semantic)"
aliases: ["semantic", "Versioning (semantic)"]
tags: ["sdlc/concept", "type/practice"]
category: "SDLC & Practices"
sub-category: "Concept"
status: new
level: intermediate
---

# Versioning

> [!abstract] In a nutshell
> A numbering scheme (MAJOR.MINOR.PATCH) that signals the size of changes in a release.

## What it is
Versioning is the practice of attaching a version number to each [[Release]] of software so people can tell which one they have and how it compares to others. The most common system is **semantic versioning**, written as three numbers like `2.1.0` — MAJOR.MINOR.PATCH.

Each number means something specific. You bump **PATCH** (the last number) for small bug fixes that don't change how things work. You bump **MINOR** (the middle) when you add new features that don't break existing usage. You bump **MAJOR** (the first) when you make a *breaking* change — something that could stop existing users' code from working. Reading the number alone tells you how cautious to be about upgrading.

Think of it like editions of a textbook. A new printing that fixes typos is a patch. A new edition that adds a chapter but keeps everything else in place is a minor update. A completely reorganized edition where the page numbers no longer match your old citations is a major one — you can't just swap it in without checking.

> [!tip] Why it matters
> - Tells users at a glance whether an update is safe to take or might break their setup.
> - Lets a [[Dependency]] declare which versions it's compatible with, so package managers can upgrade safely.
> - Provides a shared language: "we're on 2.x" instantly communicates a lot about compatibility.
> - Makes it possible to pin to a known-good version and upgrade deliberately.

## Example
Reading a version history:

```
1.4.2 -> 1.4.3   PATCH: fixed a crash on empty input (safe to update)
1.4.3 -> 1.5.0   MINOR: added a new export option (safe; new feature)
1.5.0 -> 2.0.0   MAJOR: renamed core functions (breaking; read the notes!)
```

The jump to `2.0.0` is your signal to slow down and check what changed before upgrading.

> [!warning] Common pitfalls
> - Bumping the wrong number — sneaking a breaking change into a MINOR release surprises everyone relying on it.
> - Assuming higher always means "just better" — a MAJOR bump can require you to change your own code.
> - Forgetting that a `0.x` version often means "anything can still break," even between minor bumps.
> - Not pinning a [[Dependency]] version, so an automatic upgrade silently pulls in a breaking change.

## Review
In semantic versioning (MAJOR.MINOR.PATCH), what does each number signal?::PATCH = small backward-compatible bug fixes; MINOR = new backward-compatible features; MAJOR = breaking changes that may stop existing usage. #flashcard
Why does reading a version number tell you how cautiously to upgrade?::Because a MAJOR bump warns of breaking changes you must check, while PATCH and MINOR bumps are safe to take. #flashcard
What's special about a 0.x version under semantic versioning?::It often means "anything can still break," even between minor bumps, since the public API isn't yet stable. #flashcard

> [!info]- Learn more
> - [Semantic Versioning 2.0.0 (semver.org)](https://semver.org/)
> - [A Guide to Semantic Versioning (Baeldung)](https://www.baeldung.com/cs/semantic-versioning)

## Related concepts
- [[Dependency]] — External code your project relies on to work.
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Release]]

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
