---
title: "Caching"
aliases: []
tags: ["core-concepts/concepts", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Concepts"
status: new
level: intermediate
---

# Caching

> [!abstract] In a nutshell
> Storing the result of expensive work so it can be reused instead of recomputed.

## What it is
Caching means keeping a copy of something that was slow or costly to produce, so that next time you need it you can grab the saved copy instead of doing all the work again. The work might be a database lookup, a calculation, or downloading a file — anything you'd rather not repeat.

Think of a chef who keeps a small tray of pre-chopped onions next to the stove. Chopping onions takes time, so instead of chopping fresh ones for every order, the chef chops a batch once and reuses it all night. That tray is a cache: fast to reach for, saving the slow work of starting from scratch each time.

The catch is that a cached copy can go stale. If the chef's onions sit out too long, they're no good — and likewise a cached value can become outdated when the original data changes.

> [!tip] Why it matters
> - Caching is one of the biggest [[Performance]] levers in software — it can turn a slow request into an instant one.
> - It reduces load on databases, servers, and networks, which saves money and keeps systems responsive under heavy traffic.
> - It's everywhere: your browser, your operating system, your database, and the internet's [[CDN]] infrastructure all cache aggressively.

## Example
When you visit a website, your browser caches images, fonts, and stylesheets on your device. The next time you load that page, the browser reuses those saved files instead of re-downloading them — so the page appears almost instantly.

> [!warning] Common pitfalls
> - **Stale data:** the hard part of caching is knowing when to throw away an old copy. There's a famous joke that the two hardest problems in computing are naming things and cache invalidation.
> - Caching things that change constantly, which gives you little benefit and lots of staleness headaches.
> - Forgetting that a cache lives in [[Memory management|memory]] — caching too much can exhaust available RAM.

## Review
What problem does caching solve?::It stores the result of slow or costly work so it can be reused instead of recomputed, improving performance and reducing load. #flashcard
Why is cache invalidation considered one of the hardest problems?::Deciding when a cached copy has gone stale and must be refreshed is tricky — invalidate too often and you lose the benefit, too rarely and you serve outdated data. #flashcard
Where do caches commonly live, and what is a downside of that?::They live in memory (RAM), so caching too much can exhaust available memory. #flashcard

> [!info]- Learn more
> - [Cache Invalidation and the Methods to Invalidate Cache (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/cache-invalidation-and-the-methods-to-invalidate-cache/)
> - [Cache invalidation (Wikipedia)](https://en.wikipedia.org/wiki/Cache_invalidation)

## Related concepts
- [[Performance]]
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[CDN]] — A network of global servers that cache content close to users.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
