---
title: "SSR (Server-Side Rendering)"
aliases: ["Server-Side Rendering", "SSR (Server-Side Rendering)"]
tags: ["frontend/architecture", "type/concept", "topic/web", "topic/architecture"]
category: "Frontend, UI & UX"
sub-category: "Architecture"
status: new
level: intermediate
---

# SSR

> [!abstract] In a nutshell
> Rendering web pages on the server before sending them, instead of building them in the browser.

## What it is
Server-Side Rendering (SSR) means the web server does the work of assembling a finished, ready-to-view page and sends that complete HTML to the browser. The browser receives content it can show right away, rather than receiving a mostly-empty shell and a pile of code it must run first to build the page itself.

Think of ordering a meal. With SSR, the kitchen cooks the full dish and hands you a ready plate. The alternative — building the page in the browser — is more like getting raw ingredients and a recipe and cooking it yourself at the table. The finished plate appears faster because the work happened before it reached you.

SSR is common in [[Frontend]] frameworks like [[Next.js]], which can render a [[React]] page on the server first and then let the browser take over for interactivity. It's often contrasted with a pure [[SPA]], where almost everything is built in the browser after load.

> [!tip] Why it matters
> - Pages appear faster because users see real content immediately instead of waiting for code to run.
> - It's friendlier to [[SEO]]: search engines and link-preview bots can read the full HTML right away instead of trying to run your app.
> - Slower phones and weak connections benefit, since less heavy work is pushed onto the user's device.

## Example
A blog built with [[Next.js]] renders each article on the server, so the visitor's browser gets a fully written-out page on the first response — great for Google to index and for a fast first paint:

```jsx
// Next.js fetches data on the server, then sends finished HTML
export async function getServerSideProps() {
  const post = await fetchPost();
  return { props: { post } };
}
```

## Diagram
```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    participant D as Data source
    B->>S: Request page
    S->>D: Fetch data
    D-->>S: Data
    Note over S: Render full HTML
    S-->>B: Finished HTML
    Note over B: Show content right away
    B->>B: Hydrate for interactivity
```

> [!warning] Common pitfalls
> - Thinking SSR makes the whole app faster — it speeds up the first view, but interactivity still needs browser code to load.
> - Putting heavy work on every request, which can overload the server since it now builds pages on the fly.
> - Writing code that assumes browser-only things (like `window`) exist, which crashes when run on the server.
> - Confusing SSR with static generation, where pages are built once ahead of time rather than per request.

## Review
What does Server-Side Rendering mean?::The server assembles a finished, ready-to-view HTML page and sends that complete content to the browser, rather than sending a mostly-empty shell the browser must build itself. #flashcard
Why is SSR friendlier to SEO?::Search engines and link-preview bots receive the full HTML right away and can read it, instead of having to run your app's JavaScript to see the content. #flashcard
Does SSR make the whole app faster?::No — it speeds up the first view, but interactivity still requires browser code to load and hydrate the page. #flashcard

> [!info]- Learn more
> - [Server-side rendering (SSR) — MDN Glossary](https://developer.mozilla.org/en-US/docs/Glossary/SSR)
> - [Rendering: Server-side Rendering (SSR) — Next.js docs](https://nextjs.org/docs/pages/building-your-application/rendering/server-side-rendering)

## Related concepts
- [[Next.js]] — A React framework adding routing, server rendering, and full-stack features.
- [[SPA]] — A web app that loads once and updates content dynamically without full page reloads.
- [[SEO]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
