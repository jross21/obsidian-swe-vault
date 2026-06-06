---
title: "SEO"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# SEO

> [!abstract] In a nutshell
> SEO (Search Engine Optimization) is the practice of making a website easier for search engines to understand and rank, so more people find it through unpaid search results.

## What it is
When you type something into Google, it returns a ranked list of pages. SEO is everything you do to help your page show up higher on that list — without paying for ads. The goal is more visitors arriving through "organic" (free) search.

Search engines work in three steps: they **crawl** the web with automated bots, **index** what they find, and then **rank** pages using hundreds of signals to decide which results best match a search. SEO is about sending clear, honest signals at each step: writing useful content with the words people actually search for, structuring pages cleanly, and making the site fast and trustworthy.

Think of SEO like organizing a giant library so the librarian can find your book. If your book has a clear title, sits on the right shelf, and is referenced by other respected books, the librarian recommends it first when someone asks about that topic.

> [!tip] Why it matters
> - It drives **free, ongoing traffic** — a well-optimized page can keep attracting visitors for months or years.
> - It compounds over time, unlike paid ads that stop the moment you stop paying.
> - Good SEO overlaps with good engineering: fast load times, clean [[Semantic HTML]], and sensible [[Routing]] all help.
> - For most public-facing products, search is a major way new users discover you.

## Example
```html
<!-- On-page SEO basics: descriptive title, meta description, semantic structure -->
<head>
  <title>Beginner's Guide to Composting at Home</title>
  <meta name="description" content="Learn how to start composting with simple steps and common kitchen scraps.">
</head>
<body>
  <h1>Composting at Home</h1>
  <article>...helpful, relevant content using the words searchers use...</article>
</body>
```
A clear title, an accurate description, and a single meaningful `<h1>` help search engines understand and rank the page.

## Diagram
```mermaid
flowchart LR
  C[Crawl: bots discover pages] --> I[Index: store and organize]
  I --> R[Rank: score by 200+ signals]
  R --> S[Search results page]
```

> [!warning] Common pitfalls
> - **Keyword stuffing.** Cramming in keywords reads badly and can hurt ranking; write for humans first.
> - **JavaScript-only content.** If content appears only after JS runs, crawlers may miss it — relevant for [[SPA|SPAs]].
> - **Ignoring page speed and mobile.** Slow or non-[[Responsive Design|responsive]] pages rank worse.
> - **Chasing tricks.** SEO is a long game built on useful content and a sound site, not one-time hacks.

## Review
What does SEO stand for and aim to do?::Search Engine Optimization; making a site easier to understand and rank so it gets more unpaid search traffic. #flashcard
What are the three steps search engines use?::Crawl pages, index their content, then rank them by many signals. #flashcard
Why is SEO often called a long game?::Its benefits compound over time and depend on useful content and a healthy site rather than quick tricks. #flashcard

## Related concepts
- [[Semantic HTML]] — clear structure helps search engines understand a page
- [[Routing]] — how content is exposed at URLs affects crawling
- [[SPA|Single Page Application]] — JS-rendered content can be hard to index
- [[Responsive Design]] — mobile-friendliness is a ranking factor
- URL — clean, descriptive addresses aid both users and crawlers

> [!info]- Learn more
> - [Search Engine Optimization (SEO) Starter Guide – Google](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)
> - [Search engine optimization – Wikipedia](https://en.wikipedia.org/wiki/Search_engine_optimization)
> - [SEO Basics Tutorial – GeeksforGeeks](https://www.geeksforgeeks.org/techtips/search-engine-optimization-seo-basics/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
