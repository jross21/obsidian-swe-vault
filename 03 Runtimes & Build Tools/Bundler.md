---
title: "Bundler"
aliases: []
tags: ["runtimes-build/concept", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Concept"
status: new
level: intermediate
---

# Bundler

> [!abstract] In a nutshell
> A tool that combines and optimizes your source files into a few files for delivery.

## What it is
A bundler is a tool that takes the many separate files making up a project — code, styles, images — and packs them into a small number of optimized files that are ready to be delivered to a user's browser. It's a key step in the [[Build process]] for most modern [[Frontend]] apps.

You write code in lots of small files because that keeps things organized and easy to reason about. But shipping hundreds of tiny files to a browser is slow and messy. A bundler reads through your code, follows every link between files (what imports what), and merges them into tidy bundles. It also shrinks the code and removes anything unused so the final files are as small as possible.

Think of moving house. You don't carry 500 loose items to the truck one at a time — you pack them into a handful of well-organized, labeled boxes and skip the junk you don't need. A bundler does exactly that for your app's files.

> [!tip] Why it matters
> - Reduces load time by cutting the number and size of files a browser has to download.
> - Works out how all your code fits together, so you can split your work into many files freely.
> - Is a near-universal part of building [[JavaScript]] apps, so the concept shows up under many tool names.

## Example
Popular bundlers include [[Webpack]], [[Vite]], and esbuild. You point one at your project's entry file, and it produces deployment-ready output:

```bash
vite build
# many src/ files in → a few optimized files in dist/ out
```

> [!warning] Common pitfalls
> - Mixing up a bundler with a package manager like [[npm]] — npm downloads dependencies, the bundler packs them into your output.
> - Thinking bundling is only about merging files; the bigger wins are minification and removing unused code.
> - Over-bundling everything into one huge file when splitting into smaller chunks would let the browser load pages faster.

## Review
What does a bundler do with your project's many source files?::It follows the import links between files and merges them into a small number of optimized bundles ready for the browser. #flashcard
Beyond merging files, what are the bigger performance wins a bundler provides?::Minification (shrinking the code) and removing unused code so the final files are as small as possible. #flashcard
How does a bundler differ from a package manager like npm?::npm downloads dependencies into your project, while the bundler packs them and your code into the deployable output. #flashcard

> [!info]- Learn more
> - [webpack (official site)](https://webpack.js.org/)
> - [Concepts | webpack](https://webpack.js.org/concepts/)
> - [Introduction to Webpack Module Bundler - GeeksforGeeks](https://www.geeksforgeeks.org/node-js/introduction-to-webpack-module-bundler/)

## Related concepts
- [[Webpack]] — A tool that bundles many JS/CSS/image files into optimized files for the browser.
- [[Vite]] — A fast, modern frontend build tool and dev server.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
