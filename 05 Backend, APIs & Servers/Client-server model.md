---
title: "Client-server model"
aliases: []
tags: ["backend/architecture", "type/concept", "topic/ai", "topic/architecture"]
category: "Backend, APIs & Servers"
sub-category: "Architecture"
status: new
level: intermediate
---

# Client-server model

> [!abstract] In a nutshell
> The pattern where clients request and servers respond.

## What it is
The client-server model is a simple, repeating arrangement: one side asks, the other side answers. The asking side is the [[Client]] (like a browser or app), and the answering side is the [[Server]] (a computer or program that holds the data and does the work). The client makes a request, the server sends a response, and the cycle repeats.

It works like ordering at a counter. Customers (clients) line up and place orders; the staff behind the counter (the server) take each order, prepare it, and hand it back. The customers don't cook, and the staff don't decide what you want — each side has a clear, separate job. That separation is the whole point: clients stay simple and focused on the user, while servers handle the heavy lifting and shared data.

This model is the basic structure of almost all networked software. The web, email, online games, and mobile apps all follow it. Because the roles are clearly split, you can change one side without rebuilding the other — for example, building a new app (client) that talks to the same backend (server).

> [!tip] Why it matters
> - It's the default shape of networked software, so recognizing it helps you understand how nearly any online system fits together.
> - Splitting work into client and server keeps data centralized and consistent for everyone.
> - It lets many different clients (web, mobile, desktop) share one [[Server]] and one [[API]].

## Example
A browser and a web server exchanging requests and responses:

```
Browser (client)  --- request --->  Web server
Browser (client)  <-- response ---  Web server
```

The browser asks for a page; the server sends it back. That single round trip is the model in action.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: Request
    Server-->>Client: Response
    Client->>Server: Next request
    Server-->>Client: Next response
```

> [!warning] Common pitfalls
> - Thinking the client and server must be on different machines — during development, both can run on your own laptop.
> - Assuming the server always starts the conversation; in this model the [[Client]] almost always asks first.
> - Overlooking that one server serves many clients at once, so its design has to handle lots of simultaneous requests.
> - Confusing it with peer-to-peer setups, where every participant is both client and server at the same time.

## Review
What is the basic request-response cycle in the client-server model?::The client makes a request, the server sends a response, and the cycle repeats. #flashcard
Why does separating client and server roles make systems easier to evolve?::Because the roles have clear, distinct jobs, you can change one side (e.g. build a new app) without rebuilding the other, and many clients can share one server and API. #flashcard
How does the client-server model differ from peer-to-peer?::In client-server, roles are split (clients ask, servers answer), while in peer-to-peer every participant is both client and server at once. #flashcard

> [!info]- Learn more
> - [Client–server model (Wikipedia)](https://en.wikipedia.org/wiki/Client%E2%80%93server_model)
> - [Client-Server Model (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/client-server-model/)

## Related concepts
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Client]] — Any program or device that requests services from a server.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
