---
title: "REST vs GraphQL"
tags: ["comparison", "type/comparison", "topic/web"]
status: new
level: intermediate
---

# REST vs GraphQL

> A [[REST API]] exposes many fixed endpoints that each return a set shape of data, while [[GraphQL]] exposes one endpoint where the client asks for exactly the fields it wants.

## TL;DR
Reach for a [[REST API]] when you want simple, cacheable, resource-oriented endpoints; reach for [[GraphQL]] when clients need flexible queries and want to avoid over- or under-fetching across many related resources.

## Side by side
| Aspect | [[REST API]] | [[GraphQL]] |
| --- | --- | --- |
| Endpoints | Many, one per resource | Usually one |
| Data shape | Fixed by the server | Chosen by the client |
| Fetching | Often over- or under-fetches | Request exactly the fields needed |
| Caching | Easy via HTTP caching | Harder, needs custom layer |
| Versioning | Often via /v1, /v2 | Evolve schema, deprecate fields |
| Learning curve | Low and familiar | Steeper, needs schema and resolvers |
| Tooling | Mature HTTP ecosystem | Strong typed schema and introspection |

## When to use which
- **Choose [[REST API]] when** … your resources map cleanly to endpoints; you want simple HTTP caching; you favor a low-ceremony, widely understood approach.
- **Choose [[GraphQL]] when** … clients need many different data shapes; you want to cut round trips across related data; you have varied frontends (web, mobile) with different needs.

## Related
- [[REST API]]
- [[GraphQL]]
- [[API]]
- [[HTTP]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
