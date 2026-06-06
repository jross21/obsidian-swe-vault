---
title: "npm"
aliases: []
tags: ["runtimes-build/package-manager", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Package manager"
status: new
level: intermediate
---

# npm

> [!abstract] In a nutshell
> The default [[Package manager]] and registry for [[JavaScript]]/[[Node.js]].

## What it is
npm is two things rolled into one. First, it's a [[Package manager]]: a command-line tool that installs, updates, and keeps track of the outside code (called [[Package|packages]] or libraries) your project depends on. Second, it's a registry: a giant online warehouse where developers around the world publish those packages for anyone to download.

It comes bundled with [[Node.js]], so if you install Node, you get npm automatically. When you ask npm to install something, it fetches the package from the registry, drops it into your project, and notes it down so the same setup can be recreated later.

Think of npm like an app store for code. Just as you tap "install" to add an app to your phone without building it yourself, you run a short command and npm pulls in ready-made building blocks made by others. The npm registry is the largest such "store" in the software world.

> [!tip] Why it matters
> - It is how you add ready-made [[Package|libraries]] to [[JavaScript]] and [[Node.js]] projects instead of writing everything from scratch.
> - It tracks exactly which versions your project uses, so teammates and servers can reproduce the same setup.
> - Its registry is the biggest software library collection in existence, so almost any tool you need is one command away.

## Example
Adding the popular React library to a project:

```bash
npm install react
```

This downloads React from the registry, places it in a `node_modules` folder, and records it in your project's `package.json` file so the dependency is remembered.

> [!warning] Common pitfalls
> - Committing the huge `node_modules` folder to version control — you usually just record the dependency list and re-install instead.
> - Ignoring the `package-lock.json` file, which pins exact versions; deleting it can cause "works on my machine" surprises.
> - Confusing npm (the tool) with [[Node.js]] (the runtime it ships with) — they're related but not the same.

## Review
What two things is npm rolled into one?::A package manager (command-line tool that installs, updates, and tracks dependencies) and a registry (the online warehouse where packages are published). #flashcard
What does the package-lock.json file do, and why does deleting it cause problems?::It pins the exact versions of installed packages; removing it can let versions drift and cause "works on my machine" surprises. #flashcard
Why shouldn't you commit the node_modules folder to version control?::It is huge and reproducible — you record the dependency list (package.json) and re-install instead of storing the folder itself. #flashcard

> [!info]- Learn more
> - [npm Docs](https://docs.npmjs.com/)
> - [About the public npm registry](https://docs.npmjs.com/about-the-public-npm-registry/)

## Related concepts
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Yarn]] — Alternative JavaScript package managers focused on speed and efficiency.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
