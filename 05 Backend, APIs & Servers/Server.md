---
title: "Server"
aliases: []
tags: ["backend/concept", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Server

> [!abstract] In a nutshell
> A computer (or program) that provides data or services to other computers over a network.

## What it is
A server is a computer, or a program running on one, whose whole job is to wait for requests and then respond to them. Another program (a [[Client]]) asks for something — a web page, a file, some data — and the server sends it back. The word "server" can mean the physical machine, the software, or both at once, depending on the conversation.

Think of a restaurant kitchen. You (the client) place an order, and the kitchen (the server) prepares it and sends it out. The kitchen doesn't wander around looking for things to do; it sits there, ready, until an order comes in. Many customers can order from the same kitchen at the same time, and the kitchen handles each request in turn.

Most of the [[Backend]] of a web app runs on servers: the code that checks your password, the database that stores your messages, and the [[API]] that mobile apps talk to all live there. When people say "the site is down," they usually mean a server stopped responding.

> [!tip] Why it matters
> - Servers are the foundation of almost every web app, mobile app, and online service you use.
> - They centralize data and logic so every user sees consistent, up-to-date information.
> - Understanding servers helps you reason about where your code actually runs and why apps sometimes feel slow or go offline.

## Example
A single machine running web server software (like Nginx) listens on the internet and answers requests for a website:

```
GET https://example.com/  ->  server responds with the HTML page
```

The browser asks; the server sends the page back.

## Diagram
```mermaid
sequenceDiagram
    participant ClientA
    participant ClientB
    participant Server
    participant Database
    ClientA->>Server: Request page
    ClientB->>Server: Request data
    Server->>Database: Query
    Database-->>Server: Rows
    Server-->>ClientA: Response
    Server-->>ClientB: Response
```

> [!warning] Common pitfalls
> - Confusing the hardware with the software — a "server" can be a program, not just a big box in a data center.
> - Assuming a server is always a separate machine; you can run a server program on your own laptop for development.
> - Forgetting that one server handles many clients at once, so slow code affects everyone, not just you.
> - Thinking "server down" always means broken hardware; often it's a crashed program or overloaded [[Backend]].

## Review
What is the core job of a server in the client-server model?::It waits for incoming requests from clients and sends back data or services in response. #flashcard
Why does slow server code affect every user rather than just one?::Because a single server handles many clients at once, so a performance problem in shared server code is felt by everyone using it. #flashcard
Does "server" always mean a separate physical machine?::No — a server can be a program rather than hardware, and you can run a server program on your own laptop for development. #flashcard

> [!info]- Learn more
> - [Client–server model (Wikipedia)](https://en.wikipedia.org/wiki/Client%E2%80%93server_model)
> - [What is a client-server network? (TechTarget)](https://www.techtarget.com/searchwindowsserver/definition/client-server-network)

## Related concepts
- [[Client]] — Any program or device that requests services from a server.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
