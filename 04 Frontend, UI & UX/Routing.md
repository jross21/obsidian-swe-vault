---
title: "Routing"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Routing

> [!abstract] In a nutshell
> Routing is the system that maps a URL to the right screen or content, so the address bar and the page the user sees stay in sync.

## What it is
Every page on the web has an address (a URL) like `/about` or `/products/42`. Routing is the logic that decides "given this address, what should we show?" When you click a link or type an address, the router figures out which view to display.

There are two flavors. In **server-side routing**, each new URL triggers a fresh request and the server sends back a whole new HTML page. In **client-side routing** — common in [[SPA|single-page apps]] — JavaScript in the browser intercepts the navigation, updates the URL, and swaps in new content without a full page reload. The page never truly "reloads"; it just rearranges itself.

Think of routing like the front desk of a big office building. You walk up and say "I'm here for Accounting." The receptionist (the router) looks at your request and directs you to the right floor and room. The address you give maps cleanly to a destination.

> [!tip] Why it matters
> - It lets users **bookmark and share** specific screens, because each view has its own URL.
> - It makes the **back and forward buttons** work as expected.
> - Client-side routing gives a **faster, smoother** feel since only the needed data loads, not a whole new page.
> - It keeps a complex app organized into clear, addressable sections.

## Example
```jsx
// Client-side routing with React Router
import { Routes, Route } from "react-router-dom";

<Routes>
  <Route path="/" element={<Home />} />
  <Route path="/about" element={<About />} />
  <Route path="/products/:id" element={<Product />} />
</Routes>
```
Visiting `/about` renders the `About` view; `/products/42` renders `Product` for item 42 — no full page reload.

## Diagram
```mermaid
flowchart TD
  U[User clicks link or types URL] --> R{Router matches path}
  R -->|/| H[Home view]
  R -->|/about| A[About view]
  R -->|/products/:id| P[Product view]
```

> [!warning] Common pitfalls
> - **Broken deep links.** Client-side routes can 404 on refresh if the server isn't configured to serve the app for all paths.
> - **Hurting SEO.** Content loaded only by JavaScript can be hard for crawlers to index; see [[SEO]].
> - **Forgetting accessibility.** After a client-side navigation, screen readers may not announce the new content unless you handle focus.
> - **Confusing the two types.** Client-side and server-side routing solve the same problem differently; mixing them up causes surprises.

## Review
What does routing do?::Maps a URL to the correct screen or content so the address and the visible page stay in sync. #flashcard
How does client-side routing differ from server-side routing?::Client-side swaps content via JavaScript with no full reload; server-side fetches a whole new page per URL. #flashcard
Why does each view needing its own URL matter?::It lets users bookmark, share, and use back/forward buttons for specific screens. #flashcard

## Related concepts
- URL — the address that routing maps to a view
- [[SPA|Single Page Application]] — apps that rely heavily on client-side routing
- [[SEO]] — affected by how routing exposes content to crawlers
- [[HTTP]] — the protocol behind server-side route requests
- [[React]] — commonly paired with a client-side router

> [!info]- Learn more
> - [Understanding single page apps and client-side routing](https://bholmes.dev/blog/spas-clientside-routing/)
> - [Understanding Client Side Routing – Medium](https://jainishshah12.medium.com/understanding-client-side-routing-what-made-single-page-applications-possible-5f2851a96f2d)
> - [Client-Side Routing chapter – Client-Side Web Development](https://info340.github.io/client-side-routing.html)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
