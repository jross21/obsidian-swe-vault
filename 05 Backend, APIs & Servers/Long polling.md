---
title: "Long polling"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# Long polling

> [!abstract] In a nutshell
> A trick for near-real-time updates where the client holds a request open until the server has data.

## What it is
Long polling is a clever workaround that makes ordinary [[HTTP]] feel almost real-time. Normally a browser asks the server a question and gets an instant answer. With long polling, the browser asks "any new data?" and the server, instead of replying "nope" right away, just holds the request open and waits. The moment something new appears, the server responds. The browser then immediately asks again, keeping the cycle going.

This is different from "short polling," where the browser keeps asking every few seconds and usually gets "nothing yet." Long polling cuts down on all that wasted chatter by waiting for actual news.

Imagine calling a friend and asking them to text you the second the concert tickets go on sale. Instead of you texting "are they out yet?" every minute, your friend simply holds the line and replies only when it actually happens. Long polling is the server holding the line for you.

> [!tip] Why it matters
> - Gives near-real-time updates using plain HTTP, so it works almost everywhere, even behind strict firewalls.
> - Simpler to implement than [[WebSocket|WebSockets]] and needs no special protocol support.
> - A good fallback for older browsers or restrictive networks where newer techniques fail.
> - A stepping stone: many real-time frameworks fall back to long polling when better transports are unavailable.

## Example
```
Client:  GET /messages   (server holds it open... waiting...)
                         (15 seconds later, new message arrives)
Server:  200 OK  { "message": "Hi there!" }
Client:  GET /messages   (immediately asks again, server holds again)
```
Each response is followed instantly by a new request, so the connection is almost always open and ready.

## Diagram
```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: Request any new data
    Note over S: Holds request open, waits for data
    S-->>C: Responds when data is ready
    C->>S: Immediately requests again
    Note over S: Holds open again
```

> [!warning] Common pitfalls
> - Confusing long polling with short polling; short polling asks repeatedly on a timer, long polling waits for data.
> - Not handling timeouts; servers and proxies may close idle connections, so the client must re-request.
> - Higher server load than [[WebSocket|WebSockets]] or [[Server-sent events]] because each update means a fresh HTTP request.
> - Race conditions where updates arrive between one response and the next request, so the server must buffer or track event IDs.

## Review
- What is long polling?::A technique where the client holds an HTTP request open until the server has new data, then immediately re-requests. #flashcard
- How does long polling differ from short polling?::Short polling asks on a fixed timer; long polling waits for actual data before responding. #flashcard
- When is long polling a good choice?::When you need near-real-time updates over plain HTTP, especially as a fallback in restrictive networks. #flashcard

## Related concepts
- [[Server-sent events]] — a cleaner one-way push alternative
- [[WebSocket|WebSockets]] — full two-way real-time communication
- [[HTTP]] — the protocol long polling builds on
- Polling — the simpler, repeated-request approach long polling improves on
- [[REST API]] — the request/response model long polling stretches

> [!info]- Learn more
> - [Polling vs. Long Polling vs. SSE vs. WebSockets vs. Webhooks - AlgoMaster](https://blog.algomaster.io/p/polling-vs-long-polling-vs-sse-vs-websockets-webhooks)
> - [Long Polling vs WebSockets - WebSocket.org](https://websocket.org/comparisons/long-polling/)
> - [WebSockets vs. SSE vs. Long Polling - OpenReplay](https://blog.openreplay.com/websockets-sse-long-polling/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
