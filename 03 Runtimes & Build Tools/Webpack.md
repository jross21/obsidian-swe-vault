---
title: "Webpack"
aliases: []
tags: ["runtimes-build/bundler", "type/tool", "topic/web"]
category: "Runtimes & Build Tools"
sub-category: "Bundler"
status: new
level: intermediate
---

# Webpack

> [!abstract] In a nutshell
> A tool that bundles many JS/CSS/image files into optimized files for the browser.

## What it is
Webpack is a [[Bundler]]: a tool that takes the hundreds of separate files in a modern web project — your [[JavaScript]], stylesheets, images, fonts — and stitches them together into a small number of optimized files that a browser can download quickly.

Modern [[Frontend]] code is split across many small files to keep it organized while you write it. But sending hundreds of tiny files to a browser one by one is slow. Webpack reads your code, figures out which files depend on which, and packs them into bundles. Along the way it can shrink the code, strip out unused parts, and convert newer syntax into something all browsers understand.

Imagine you're mailing a flat-pack bookshelf to a customer. Instead of shipping 200 loose screws, panels, and brackets in separate envelopes, you box it all into one tidy parcel with the heavy stuff compressed. Webpack is the packing crew that does this for your website.

> [!tip] Why it matters
> - Makes large frontends load fast by reducing the number and size of files the browser must fetch.
> - Untangles how all your files depend on each other, so you can write modular code without worrying about load order.
> - Was the long-standing industry standard, so a huge amount of existing projects and tutorials assume it.

## Example
Building a [[React]] app for production: Webpack reads your entry file, follows every `import`, and outputs a handful of compressed bundles.

```bash
webpack --mode production
# turns src/index.js (and everything it imports) into dist/main.[hash].js
```

The result is a few small files ready to deploy, instead of your sprawling source tree.

> [!warning] Common pitfalls
> - Webpack's configuration is famously complex; beginners often spend more time fighting the config than writing app code.
> - Forgetting to set `--mode production`, which leaves the bundle large and un-optimized.
> - Confusing Webpack with [[npm]] — npm fetches your dependencies, Webpack bundles them.
> - Assuming you always need Webpack today; newer tools like [[Vite]] are often faster and simpler for new projects.

## Review
What problem does a bundler like Webpack solve?::Modern frontends are split across many small files for organization, but sending hundreds of tiny files to a browser is slow; Webpack packs them into a few optimized bundles. #flashcard
How does Webpack decide what to include in a bundle?::It reads your entry file and follows every import to build a dependency graph of which files depend on which. #flashcard
What is the difference between Webpack and npm?::npm fetches your project's dependencies; Webpack bundles and optimizes them into files for the browser. #flashcard

> [!info]- Learn more
> - [webpack - official documentation](https://webpack.js.org/)
> - [Concepts | webpack](https://webpack.js.org/concepts/)

## Related concepts
- [[Bundler]] — A tool that combines and optimizes your source files into a few files for delivery.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[npm]] — The default package manager and registry for JavaScript/Node.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
