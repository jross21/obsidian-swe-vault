---
title: "Next.js"
aliases: []
tags: ["frontend/framework", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Framework"
status: new
level: intermediate
---

# Next.js

> [!abstract] In a nutshell
> A React framework that adds routing, server rendering, and full-stack features.

## What it is
[[React]] on its own is great at building user interfaces, but it leaves a lot of decisions up to you, like how to handle navigation between pages, how to make pages load fast, and how to talk to a server. Next.js is a framework built on top of React that fills in those gaps with sensible, ready-made answers.

Out of the box, Next.js gives you routing (each file in a special folder becomes a page automatically), [[SSR]] (rendering pages on the server before sending them, which helps speed and search engines), and [[Full-stack]] abilities (you can write backend code right alongside your frontend). It bundles the everyday infrastructure of a production web app so you can focus on building features.

Think of plain React as a high-quality engine and Next.js as the complete car built around it: steering, wheels, dashboard, and chassis. The engine is excellent, but Next.js adds everything else you need to actually drive it down the road.

> [!tip] Why it matters
> - It's the go-to choice for production [[React]] apps, with conventions that handle the tedious setup for you.
> - Its [[SSR]] support improves performance and SEO, so pages load fast and show up well in search results.
> - It blurs the line between frontend and [[Backend]], letting you build [[Full-stack]] features in one project.

## Example
Create a file at `app/about/page.js` and it instantly becomes the `/about` page of your site, no manual routing setup required. Next.js can render that page on the server so it arrives fast and is easy for search engines to read.

> [!warning] Common pitfalls
> - Trying to learn Next.js before understanding [[React]] — Next.js builds on React, so the basics come first.
> - Confusing where code runs: some code runs on the server and some in the browser, and mixing them up causes errors.
> - Reaching for Next.js's heavy features on a tiny static page where plain [[React]] or even just [[HTML]] would be enough.

## Review
What gaps in plain React does Next.js fill in?::Routing, server-side rendering for speed and SEO, and full-stack abilities — letting you write backend code alongside your frontend with ready-made conventions. #flashcard
How does routing work in Next.js?::It is file-system based — each file placed in a special folder automatically becomes a page, so no manual routing setup is required. #flashcard
Why should you understand React before learning Next.js?::Because Next.js is built on top of React, so its features and abstractions assume you already know the React basics. #flashcard

> [!info]- Learn more
> - [Next.js — official documentation](https://nextjs.org/docs)
> - [Next.js by Vercel — The React Framework](https://nextjs.org/)
> - [Rendering: Server-side Rendering (SSR) — Next.js docs](https://nextjs.org/docs/pages/building-your-application/rendering/server-side-rendering)

## Related concepts
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[SSR]] — Rendering web pages on the server before sending them, instead of building them in the browser.
- [[Full-stack]] — Working across both frontend and backend.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
