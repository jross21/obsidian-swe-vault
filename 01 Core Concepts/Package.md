---
title: "Package"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Package

> [!abstract] In a nutshell
> A bundled, versioned unit of code (often a library) that can be installed and shared.

## What it is
A package is reusable code wrapped up into a tidy, named, version-numbered unit so other people (and projects) can install and use it. Inside a package you usually find a [[Library]] plus some extra information: its name, its version number, and a list of other code it needs to work.

The "versioned" part is important. Each release gets a number like 2.4.1, so you can ask for an exact version and get the same code every time. That makes builds repeatable and lets teams agree on precisely which code they're using.

Think of a boxed product on a store shelf with a barcode and an edition label. The box has a known name and version, so anyone can grab the exact same one. A package is that labeled, shareable box for code.

> [!tip] Why it matters
> - It's the standard way to distribute and reuse code across many projects.
> - Version numbers make installs predictable, so your project keeps working over time.
> - It lets a huge community share code through public registries instead of copy-pasting files.

## Example
```bash
# Install a specific version of a package from the npm registry
npm install lodash@4.17.21
```
You get the exact "lodash" package at version 4.17.21, the same code anyone else would get.

> [!warning] Common pitfalls
> - Confusing a package with a [[Library]]: the library is the code; the package is the bundled, versioned wrapper used to ship it.
> - Not pinning versions, so an automatic upgrade quietly changes behavior and breaks your app.
> - Installing packages from untrusted sources, which is a real security risk for your [[Dependency|dependencies]].

## Review
What makes a package different from a plain [[Library]]?::A package wraps the library code in a named, version-numbered bundle with metadata so it can be installed and shared reliably. #flashcard
Why does pinning an exact version (like 4.17.21) matter?::It makes installs repeatable, so everyone gets the same code and automatic upgrades can't silently change behavior. #flashcard
What kind of metadata lives inside a package besides the code?::Its name, its version number, and a list of other code (dependencies) it needs to work. #flashcard

> [!info]- Learn more
> - [About semantic versioning (npm Docs)](https://docs.npmjs.com/about-semantic-versioning/)
> - [An introduction to the npm package manager (Node.js)](https://nodejs.org/learn/getting-started/an-introduction-to-the-npm-package-manager)

## Related concepts
- [[Library]] — A collection of prewritten code you call when you need it; you stay in control of the flow.
- [[Dependency]] — External code your project relies on to work.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
