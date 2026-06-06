---
title: "Backend for frontend"
aliases: []
tags: ["architecture/patterns", "type/concept", "topic/web", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: intermediate
---

# Backend for frontend

> [!abstract] In a nutshell
> A dedicated backend tailored to one frontend's needs, instead of one generic API for all clients.

## What it is
Backend for frontend (BFF) is an architecture pattern where each kind of frontend gets its own backend service, shaped exactly for what that frontend needs. A mobile app gets a mobile BFF, a web app gets a web BFF, a smart TV gets a TV BFF, and so on. Each BFF sits between its frontend and the deeper [[Microservices]] that hold the real data.

The job of a BFF is to gather data from several services, trim out anything the frontend doesn't need, and hand back a tidy, ready-to-use response. A mobile app might want a small, lightweight payload to save bandwidth, while a web app might want a richer one. With a single shared [[API]], you'd be stuck serving both with awkward compromises. With a BFF, each client gets something custom.

Think of a restaurant kitchen with one set of ingredients but several waiters. The dine-in waiter plates food on china, the takeaway waiter packs it in boxes, and the delivery waiter seals it for a courier. Same kitchen, but each waiter prepares the order in the form their customer actually wants.

> [!tip] Why it matters
> - Each frontend gets responses shaped for its exact needs, with no wasted data or awkward one-size-fits-all endpoints.
> - It keeps client code simple: the BFF does the heavy lifting of calling and combining many services.
> - Teams can move faster, since the mobile team can change its BFF without breaking the web app.
> - It hides the messy details of the underlying [[Microservices]] behind a clean, client-specific layer.

## Example
A streaming service home screen needs the user's profile, their watchlist, and trending shows. Without a BFF, the app makes three calls and stitches the data together itself.

```http
GET /mobile-bff/home
-> {
     "greeting": "Welcome back, Sam",
     "continueWatching": [ ... 3 items, tiny thumbnails ... ],
     "trending": [ ... 5 titles ... ]
   }
```

The mobile BFF made the three internal calls, merged them, and shrank the images for a phone. The app gets exactly one neat response.

## Diagram
```mermaid
flowchart TD
    M[Mobile app] --> MB[Mobile BFF]
    W[Web app] --> WB[Web BFF]
    MB --> S1[Profile service]
    MB --> S2[Catalog service]
    WB --> S1
    WB --> S2
    WB --> S3[Recommendations service]
```

> [!warning] Common pitfalls
> - Letting business logic leak into the BFF; it should orchestrate and shape data, not become a second app.
> - Duplicating the same logic across every BFF instead of sharing it through the underlying services.
> - Creating too many BFFs (one per tiny client) so they become a maintenance burden.
> - Treating a BFF as a generic [[API gateway]]; the point is that it is client-specific.

## Review
What problem does a Backend for frontend solve?::Serving very different client types from a single generic API forces awkward compromises; a BFF gives each frontend a backend shaped for its needs. #flashcard
Who typically owns a given BFF?::The team that builds the matching frontend, so they can evolve both together. #flashcard
How is a BFF different from an API gateway?::A gateway is a shared single entry point for all clients; a BFF is dedicated and tailored to one specific frontend. #flashcard

## Related concepts
- [[Microservices]] — the deeper services a BFF gathers data from
- [[API gateway]] — a shared entry point, contrasted with the client-specific BFF
- [[API]] — the interface a BFF exposes to its frontend
- [[Microservices]] — small services a BFF orchestrates behind the scenes
- [[Facade pattern]] — a related idea of a simplifying layer over complexity

> [!info]- Learn more
> - [Backends for Frontends Pattern (AWS)](https://aws.amazon.com/blogs/mobile/backends-for-frontends-pattern/)
> - [Backend for Frontend Pattern (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/backend-for-frontend-pattern/)
> - [BFF Pattern: Microservices for UX (Teleport)](https://goteleport.com/learn/cybersecurity-best-practices/backend-for-frontend-bff-pattern/)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
