---
title: "Yarn / pnpm"
aliases: ["pnpm", "Yarn / pnpm"]
tags: ["runtimes-build/package-manager", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Package manager"
status: new
level: intermediate
---

# Yarn

> [!abstract] In a nutshell
> Alternative [[JavaScript]] [[Package manager|package managers]] focused on speed and efficiency.

## What it is
Yarn and pnpm are [[Package manager|package managers]] for [[JavaScript]], doing the same core job as [[npm]]: installing and tracking the outside libraries your project depends on. They were created because, in npm's earlier days, installs could be slow and occasionally inconsistent. Yarn and pnpm set out to make the process faster and more reliable.

They still pull packages from the same online registry that [[npm]] uses, so you're not getting different libraries — you're getting a different tool to fetch and manage them. pnpm goes a step further by cleverly sharing a single copy of each package across all your projects, saving a lot of disk space.

Imagine three different delivery companies that all deliver from the same warehouse. The parcels are identical; what differs is how quickly they arrive, how neatly they're stacked, and how much room they take in your garage. [[npm]], Yarn, and pnpm are those three couriers — same goods, different delivery experience.

> [!tip] Why it matters
> - They often install dependencies faster than classic [[npm]], which adds up across many installs.
> - They can be more consistent, reducing "it installed differently on my machine" headaches.
> - pnpm in particular saves significant disk space by not duplicating the same packages everywhere.

## Example
Adding the lodash utility library with Yarn:

```bash
yarn add lodash
```

It does the same thing as `npm install lodash`, just through Yarn's faster machinery and using its own lock file to pin versions.

> [!warning] Common pitfalls
> - Mixing tools in one project (using both [[npm]] and Yarn) — this creates competing lock files and confusing results; pick one.
> - Assuming Yarn or pnpm need a separate package source — they use the same registry as [[npm]].
> - Forgetting that commands differ slightly (for example `yarn add` versus `npm install`), which trips people up when switching.

## Review
Do Yarn and pnpm pull packages from a different source than npm?::No — they use the same online registry as npm; what differs is the tool that fetches and manages the packages. #flashcard
How does pnpm save disk space compared to npm and Yarn?::It shares a single copy of each package across all your projects instead of duplicating packages in every project. #flashcard
Why is mixing npm and Yarn in one project a pitfall?::It creates competing lock files and inconsistent results — you should pick one package manager per project. #flashcard

> [!info]- Learn more
> - [pnpm - Benchmarks of JavaScript Package Managers](https://pnpm.io/benchmarks)
> - [Yarn classic package documentation](https://classic.yarnpkg.com/en/package/pnpm)

## Related concepts
- [[npm]] — The default package manager and registry for JavaScript/Node.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
