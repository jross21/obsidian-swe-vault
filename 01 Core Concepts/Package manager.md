---
title: "Package manager"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Package manager

> [!abstract] In a nutshell
> A tool that installs, updates, and tracks the packages your project depends on.

## What it is
A package manager is a tool that handles all the busywork of getting outside code into your project. You tell it which [[Package|packages]] you want, and it fetches them, installs the right versions, and keeps a record of everything you're using.

Crucially, it also resolves the chain of [[Dependency|dependencies]] automatically. If the package you asked for needs ten other packages, the package manager finds and installs all of them, picking versions that work together. It keeps a list (and often a "lock file") so anyone on your team can install the exact same set of code.

Think of an app store on your phone. You tap "install," and it downloads the app, grabs anything extra the app needs, and later tells you when updates are available. A package manager is that app store for your project's code.

> [!tip] Why it matters
> - It automates fetching the right versions and all their sub-dependencies, saving huge amounts of effort.
> - It makes installs repeatable, so every teammate and server gets identical code.
> - It makes updating and auditing dependencies for security far easier.

## Example
```bash
npm install            # reads your project's needs and installs every package + sub-dependency
npm update axios       # upgrades one package to a newer version
```
With one command, the package manager pulls in everything your project depends on, in compatible versions.

> [!warning] Common pitfalls
> - Confusing the package manager (the tool) with a [[Registry]] (the online store of packages it downloads from).
> - Deleting or ignoring the lock file, which lets versions drift and causes "works on my machine" bugs.
> - Running install commands from untrusted projects, which can execute harmful setup scripts.

## Review
What does a package manager do beyond just downloading a package?::It resolves the whole dependency chain automatically, picking compatible versions and recording everything you use. #flashcard
What is the purpose of a lock file?::It pins the exact versions of every package and sub-dependency so every teammate and server installs an identical dependency tree. #flashcard
How does a package manager differ from a registry?::The package manager is the tool that installs and tracks packages; the registry is the online store it downloads them from. #flashcard

> [!info]- Learn more
> - [package-lock.json (npm Docs)](https://docs.npmjs.com/cli/v11/configuring-npm/package-lock-json/)
> - [An introduction to the npm package manager (Node.js)](https://nodejs.org/learn/getting-started/an-introduction-to-the-npm-package-manager)

## Related concepts
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Dependency]] — External code your project relies on to work.
- [[Registry]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
