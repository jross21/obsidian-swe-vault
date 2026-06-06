---
title: "SPA (Single-Page Application)"
aliases: ["Single-Page Application", "SPA (Single-Page Application)"]
tags: ["frontend/architecture", "type/concept", "topic/web", "topic/architecture"]
category: "Frontend, UI & UX"
sub-category: "Architecture"
status: new
level: intermediate
---

# SPA

> [!abstract] In a nutshell
> A web app that loads once and updates content dynamically without full page reloads.

## What it is
A Single-Page Application (SPA) is a website that loads a single web page up front, then quietly swaps out the content as you click around — instead of fetching a brand-new page from the server each time. When you move between sections, the page doesn't blank out and reload; it just updates the part that changed. This makes it feel quick and app-like rather than like flipping through static documents.

Imagine a restaurant where, instead of leaving and re-entering the building for every course, a waiter just brings each new dish to your same table. You stay put; only what's in front of you changes. A SPA works the same way: the browser stays on one "page," and the app fetches just the new data it needs and redraws the relevant piece.

SPAs are usually built with [[Frontend]] libraries like [[React]] or Vue, which manage updating the screen efficiently. Moving between "pages" inside the app is handled by [[Routing]] that runs in the browser rather than asking the server for a fresh document.

> [!tip] Why it matters
> - Gives users a smooth, app-like feel with no jarring full-page reloads between clicks.
> - Reduces repeated work: the browser fetches only the data that changed, not the entire page each time.
> - It's the dominant pattern for interactive products built with [[React]], Vue, and similar tools, so you'll meet it constantly.

## Example
Gmail and Trello are classic SPAs: you open them once, then archive emails or drag cards around and the screen updates instantly without the whole window reloading. Compare that to an old forum where every click means a visible white flash and full reload.

## Diagram
```mermaid
sequenceDiagram
    participant U as User
    participant B as Browser SPA
    participant S as Server
    U->>S: Initial load
    S-->>B: HTML plus JS bundle
    Note over B: App renders in browser
    U->>B: Click another section
    B->>S: Fetch only new data
    S-->>B: JSON data
    B-->>U: Redraw changed part
```

> [!warning] Common pitfalls
> - Assuming SPAs are always better — they can hurt SEO and initial load time, which is part of why [[SSR]] exists.
> - Forgetting that a slow first load is common: the browser must download a big chunk of code before anything appears.
> - Breaking the browser's Back button or shareable URLs because in-app [[Routing]] wasn't set up properly.
> - Loading everything at once instead of splitting the code, which makes the initial download painfully large.

## Review
What defines a Single-Page Application?::It loads a single web page up front and then updates content dynamically as you navigate, instead of fetching a brand-new page from the server on each click. #flashcard
How is navigation between "pages" handled in a SPA?::By routing that runs in the browser (client-side routing) rather than asking the server for a fresh document each time. #flashcard
What are common downsides of SPAs?::They can hurt SEO and initial load time, since the browser must download a big chunk of code before anything appears — part of why SSR exists. #flashcard

> [!info]- Learn more
> - [SPA (Single-page application) — MDN Glossary](https://developer.mozilla.org/en-US/docs/Glossary/SPA)
> - [Single-page application — Wikipedia](https://en.wikipedia.org/wiki/Single-page_application)

## Related concepts
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Routing]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
