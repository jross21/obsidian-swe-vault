---
title: "Bun"
aliases: []
tags: ["runtimes-build/runtime", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Runtime"
status: new
level: intermediate
---

# Bun

> [!abstract] In a nutshell
> A fast, all-in-one [[JavaScript]] [[Runtime]], [[Bundler]], and [[Package manager]].

## What it is
Bun is a tool for running [[JavaScript]] (and [[TypeScript]]) outside the browser, similar to [[Node.js]]. Its big selling point is twofold: it is very fast, and it bundles several jobs into one tool. Normally you'd reach for a [[Runtime]] to execute code, a separate [[Package manager]] to install libraries, and a [[Bundler]] to package your files for shipping. Bun does all three.

Think of it like a Swiss Army knife versus carrying a separate knife, scissors, and screwdriver. The individual tools might each be excellent, but the all-in-one is convenient and travels light. Bun aims to be that single knife for JavaScript development, and to be quicker than the alternatives while it's at it.

It's a younger project than [[Node.js]], but it has grown popular fast precisely because it removes setup friction and feels speedy.

> [!tip] Why it matters
> - It speeds up everyday tasks like installing packages and starting your app.
> - Combining the runtime, [[Package manager]], and [[Bundler]] means fewer separate tools to learn and configure.
> - It is largely compatible with [[Node.js]], so many existing projects can try it with little change.

## Example
Installing dependencies and running a file with Bun — one tool for both:

```bash
bun install      # installs packages, like npm install
bun run index.ts # runs the file directly, even TypeScript
```

The same `bun` command handles installing and running, where you'd otherwise switch between several tools.

> [!warning] Common pitfalls
> - Treating it as a drop-in replacement for everything — some [[Node.js]] features and packages still don't behave identically.
> - Assuming "fast" always means "better choice" for production; maturity and ecosystem support matter too.
> - Confusing Bun the runtime with the bundler and package manager roles it also fills — it's all of them at once, which can be surprising at first.

## Review
Which three roles does Bun combine into one tool?::A runtime, a package manager, and a bundler. #flashcard
What are Bun's two big selling points?::It is very fast, and it bundles several jobs (running, installing, bundling) into a single tool. #flashcard
Why might "fast" not always make Bun the better choice for production?::Maturity and ecosystem support matter too, and some Node.js features and packages don't behave identically. #flashcard

> [!info]- Learn more
> - [Welcome to Bun](https://bun.com/docs)
> - [Bun — A fast all-in-one JavaScript runtime](https://bun.com/)

## Related concepts
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.
- [[Bundler]] — A tool that combines and optimizes your source files into a few files for delivery.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
