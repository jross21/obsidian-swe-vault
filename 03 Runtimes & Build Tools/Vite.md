---
title: "Vite"
aliases: []
tags: ["runtimes-build/bundler-/-dev-server", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Bundler / dev server"
status: new
level: intermediate
---

# Vite

> [!abstract] In a nutshell
> A fast, modern frontend build tool and dev server.

## What it is
Vite (pronounced "veet," French for "quick") is a modern [[Frontend]] build tool with two jobs. While you're developing, it runs a fast dev server that shows your changes in the browser almost instantly. When you're ready to ship, it acts as a [[Bundler]], packaging your code into optimized files for production.

The trick behind its speed is that during development it doesn't bundle everything up front. Modern browsers can load code modules natively, so Vite serves your files on demand and only processes the exact file you just edited. Older tools like [[Webpack]] tended to rebuild large chunks on every change, which got slow as projects grew.

Think of a restaurant kitchen. The old approach is cooking the entire buffet before opening, then re-cooking the whole spread whenever one dish changes. Vite cooks each dish to order the moment it's requested, so the kitchen starts serving immediately and reacts to changes in seconds.

> [!tip] Why it matters
> - Much faster startup and live-reload than older bundlers, which makes day-to-day development feel snappy.
> - Has become a default choice for new Vue, [[React]], and other frontend projects.
> - Gives you a smooth dev experience and a solid production build from one tool, with little configuration.

## Example
Spinning up a dev server for a Vue or React app: Vite starts in a fraction of a second and reloads instantly as you type.

```bash
npm create vite@latest my-app
cd my-app && npm install && npm run dev
# dev server ready in ~300ms; edits appear in the browser instantly
```

## Diagram
```mermaid
flowchart TD
    Vite[Vite]
    Vite --> Dev[Dev mode]
    Vite --> Prod[Production build]
    Dev --> Server[Fast dev server]
    Server --> OnDemand[Serve modules on demand]
    OnDemand --> HMR[Instant live reload]
    Prod --> Bundle[Full bundling]
    Bundle --> Optimized[Optimized output files]
```

> [!warning] Common pitfalls
> - Expecting the same blazing speed in production builds — the dev server is the fast part; the production build still does full bundling.
> - Reaching for old [[Webpack]] config tricks; Vite's configuration is different and usually much simpler.
> - Forgetting that the dev server's relaxed module loading can hide issues that only appear in the bundled production build, so always test the build.

## Review
Why is Vite's dev server so fast compared to older bundlers like Webpack?::It serves source files on demand over native ES modules and only processes the file you just edited, instead of bundling everything up front. #flashcard
What are the two main jobs Vite performs?::A fast dev server during development, and full bundling into optimized files for the production build. #flashcard
Why should you always test the production build even if the dev server works fine?::The dev server's relaxed on-demand module loading can hide issues that only appear once the code is fully bundled. #flashcard

> [!info]- Learn more
> - [Vite | Next Generation Frontend Tooling (official site)](https://vite.dev/)
> - [Getting Started | Vite Guide](https://vite.dev/guide/)
> - [Building for Production | Vite](https://vite.dev/guide/build)

## Related concepts
- [[Webpack]] — A tool that bundles many JS/CSS/image files into optimized files for the browser.
- [[Bundler]] — A tool that combines and optimizes your source files into a few files for delivery.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
