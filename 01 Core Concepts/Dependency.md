---
title: "Dependency"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Dependency

> [!abstract] In a nutshell
> External code your project relies on to work.

## What it is
A dependency is any outside code your project needs in order to run. If you use a [[Library]] or [[Package]] that someone else wrote, your project now "depends on" it. Take that code away and your project breaks, because parts of it lean on the outside code to do their job.

Dependencies often have dependencies of their own. The package you install might rely on five more packages, and each of those on a few more. This chain is why a tiny project can end up pulling in hundreds of pieces of external code without you ever naming them directly.

Think of baking a cake using a boxed mix. Your recipe depends on the mix, the mix depends on flour and sugar, and those depend on wheat and cane farms. If any link in that chain fails, your cake is in trouble. Software dependencies form the same kind of chain.

> [!tip] Why it matters
> - Tracking dependencies is critical: you need to know what your project actually relies on.
> - Outdated dependencies cause bugs and open security holes that attackers can exploit.
> - Updating a dependency can fix problems but can also break things, so it must be done carefully.

## Example
A web app's dependency list might start like this:
```json
"dependencies": {
  "react": "18.2.0",
  "axios": "1.6.0"
}
```
Your app depends on React 18 to build its interface; without it, the app won't run.

> [!warning] Common pitfalls
> - Adding dependencies casually until the project is bloated and hard to maintain ("dependency hell").
> - Never updating, which leaves known security vulnerabilities in place.
> - Forgetting about indirect (transitive) dependencies, the packages your packages pull in. A [[Package manager]] helps you see and manage them.

## Review
What is a transitive (indirect) dependency?::A package your project pulls in not directly, but because one of your direct dependencies relies on it, forming a chain. #flashcard
Why is keeping dependencies up to date a balancing act?::Updates can fix bugs and close security holes, but they can also break things, so they must be done carefully. #flashcard
Why can a tiny project end up with hundreds of dependencies?::Each dependency can have its own dependencies, so a single install cascades down a long chain of external code. #flashcard

> [!info]- Learn more
> - [Transitive dependency (Wikipedia)](https://en.wikipedia.org/wiki/Transitive_dependency)
> - [Understanding Software Dependencies: A Guide for Beginners (Sonatype)](https://www.sonatype.com/blog/software-dependencies-a-beginners-guide)

## Related concepts
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.
- [[Dependency hell]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
