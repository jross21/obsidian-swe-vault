---
title: "GraphQL"
aliases: []
tags: ["backend/api-style", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "API style"
status: new
level: intermediate
---

# GraphQL

> [!abstract] In a nutshell
> An API query language that lets clients request exactly the data they need in one call.

## What it is
GraphQL is a way to design an [[API]] where the client describes precisely what data it wants, and the server returns exactly that — no more, no less. Instead of many fixed [[Endpoint]]s each returning a set shape of data, GraphQL usually has one endpoint that accepts flexible queries. The client writes the query; the server fills in the answer.

Imagine ordering at a build-your-own restaurant. Rather than picking from fixed combo meals (where you might get fries you don't want, or have to order a side separately), you write down exactly the items you want, and the kitchen hands back just that plate. GraphQL gives clients that kind of made-to-order control over data.

This solves two common annoyances with traditional APIs: "over-fetching" (getting back fields you didn't need) and "under-fetching" (having to make several calls to gather related data). With GraphQL, a single query can pull a user, their recent posts, and the comments on each post all at once, in one round trip. The response comes back as [[JSON]] shaped to match the query.

> [!tip] Why it matters
> - It reduces over- and under-fetching, so clients get exactly the data they need.
> - One flexible query can replace several separate [[REST API]] calls, which is handy for complex frontends.
> - Different screens in an app can request different fields from the same API without backend changes.

## Example
A single query asking for a user and their posts in one call:

```graphql
{
  user(id: 42) {
    name
    posts {
      title
    }
  }
}
```

The response mirrors the request: `{ "user": { "name": "Sam", "posts": [ { "title": "Hello" } ] } }`.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Endpoint as Single GraphQL endpoint
    Client->>Endpoint: Query user with name and posts
    Endpoint-->>Client: JSON shaped to match query
    Note over Client,Endpoint: One round trip avoids over and under fetching
```

> [!warning] Common pitfalls
> - Assuming GraphQL replaces [[HTTP]] — it still runs over HTTP, usually through a single endpoint.
> - Letting clients write deeply nested queries that overload the [[Server]]; limits and safeguards are needed.
> - Thinking it's always better than [[REST API]]; for simple data needs, REST is often easier to build and cache.
> - Forgetting that errors can be returned alongside partial data, so you can't just check a single [[Status code]] for success.

## Review
What two common API problems does GraphQL solve?::Over-fetching (getting fields you didn't need) and under-fetching (having to make several calls to gather related data), since one query can pull exactly the data needed in one round trip. #flashcard
How does GraphQL's endpoint structure differ from a typical REST API?::Instead of many fixed endpoints each returning a set shape, GraphQL usually exposes one endpoint that accepts flexible client-written queries. #flashcard
Why can't you rely on a single status code to judge a GraphQL response?::Because errors can be returned alongside partial data, so success isn't signalled by one status code. #flashcard

> [!info]- Learn more
> - [Introduction to GraphQL (graphql.org)](https://graphql.org/learn/introduction/)
> - [GraphQL (Wikipedia)](https://en.wikipedia.org/wiki/GraphQL)

## Connections
contrast:: [[REST API]]

## Related concepts
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[JSON]] — A lightweight, human-readable text format for structured data.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
