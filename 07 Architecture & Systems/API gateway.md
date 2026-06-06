---
title: "API gateway"
aliases: []
tags: ["architecture/pattern", "type/concept", "topic/web"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: intermediate
---

# API gateway

> [!abstract] In a nutshell
> A single entry point that takes incoming requests and routes each one to the right backend service.

## What it is
When an app is built from many [[Microservices]], a client (like a phone app or website) shouldn't have to know the address of every single service. An API gateway solves this by being one front door: every request comes to the gateway first, and the gateway figures out which service should handle it and forwards it there.

Along the way, the gateway can do shared jobs that every service would otherwise have to repeat — checking that the user is logged in, limiting how many requests someone can make, logging traffic, and combining responses from several services into one.

Think of the front desk at a large office building. Visitors don't wander the halls looking for the right department. They check in at one reception desk, which verifies their ID, then directs them to the correct floor. The reception desk is the API gateway; the departments are the backend services.

> [!tip] Why it matters
> - Centralizes cross-cutting concerns like authentication (Auth), rate limiting, and logging so each service doesn't reinvent them.
> - Gives clients one stable [[API]] address even as services move, split, or get renamed behind the scenes.
> - Can simplify the client's life by merging several internal calls into a single response.

## Example
One front door routing to many services based on the URL path:

```
Client request:  GET api.shop.com/orders/42
        │
   ┌────▼────────────┐
   │   API gateway   │  → checks auth, rate limit
   └────┬────────────┘
        ├─ /users/*    → Users service
        ├─ /orders/*   → Orders service   ← routed here
        └─ /payments/* → Payments service
```

The client only ever talks to `api.shop.com`; the gateway handles the rest.

## Diagram
```mermaid
flowchart LR
    Client --> Gateway[API gateway<br/>auth plus rate limit]
    Gateway -->|/users| Users[Users service]
    Gateway -->|/orders| Orders[Orders service]
    Gateway -->|/payments| Payments[Payments service]
```

> [!warning] Common pitfalls
> - It can become a single point of failure — if the gateway goes down, everything behind it is unreachable, so it usually needs a [[Load balancer]] and redundancy.
> - Piling too much business logic into the gateway turns it into a bottleneck and a mini-monolith.
> - The extra hop adds a little latency to every request.
> - Confusing it with a plain [[Load balancer]]: a load balancer just spreads traffic, while a gateway makes routing and policy decisions.

## Review
What problem does an API gateway solve for clients of a microservices app?::Clients don't need to know the address of every service — they send all requests to one front door, and the gateway routes each request to the right backend service. #flashcard
What cross-cutting jobs can an API gateway handle so individual services don't have to?::Shared concerns like authentication, rate limiting, and logging, plus merging responses from several services into one. #flashcard
How does an API gateway differ from a plain load balancer?::A load balancer just spreads traffic across servers, while a gateway makes routing and policy decisions (auth, rate limiting, request routing by path). #flashcard

> [!info]- Learn more
> - [Pattern: API Gateway (microservices.io)](https://microservices.io/patterns/apigateway.html)
> - [API gateway pattern (AWS Prescriptive Guidance)](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-integrating-microservices/api-gateway-pattern.html)
> - [API Gateway Patterns in Microservices (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/api-gateway-patterns-in-microservices/)

## Related concepts
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
