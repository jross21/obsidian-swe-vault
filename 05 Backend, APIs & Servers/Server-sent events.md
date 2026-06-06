---
title: "Server-sent events"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# Server-sent events

> [!abstract] In a nutshell
> A simple one-way stream that lets a server push updates to the browser over a single HTTP connection.

## What it is
Server-sent events (SSE) is a way for a server to keep pushing fresh data to a browser without the browser asking again and again. The browser opens one [[HTTP]] connection, the server keeps it open, and whenever there is news, the server sends a small text message down that same connection.

It is a one-way street: data flows only from server to browser. The browser uses a built-in tool called `EventSource` to listen, and it even reconnects automatically if the connection drops. Each message is plain text with simple fields like `data` and `id`.

Think of subscribing to a newspaper. You sign up once, and from then on the paper arrives on your doorstep whenever a new edition is printed; you do not have to call the publisher each morning to ask if there is news. SSE is that subscription, delivering updates as they happen.

> [!tip] Why it matters
> - Perfect for live dashboards, stock tickers, notifications, news feeds, and progress bars.
> - Far simpler than [[WebSocket|WebSockets]] when you only need server-to-client updates.
> - Works over ordinary HTTP, so it passes through most firewalls and proxies easily.
> - Built-in automatic reconnection means less code to handle dropped connections.

## Example
```javascript
// Browser side
const stream = new EventSource("/updates");

stream.onmessage = (event) => {
  console.log("New update:", event.data);
};
```
```
// What the server keeps sending (text/event-stream):
data: Order #1234 shipped

data: Order #1235 shipped
```
The browser fires `onmessage` each time a new `data:` line arrives, with no extra requests.

## Diagram
```mermaid
sequenceDiagram
    participant B as Browser
    participant S as Server
    B->>S: Open connection to /updates
    S-->>B: data: update 1
    S-->>B: data: update 2
    S-->>B: data: update 3
    Note over B,S: One connection stays open, server pushes when ready
```

> [!warning] Common pitfalls
> - Trying to send data from browser to server over SSE; it is one-way only, so use a normal request or WebSockets for that.
> - Forgetting to set the `Content-Type: text/event-stream` header, which breaks the stream.
> - Hitting browser limits on the number of simultaneous SSE connections per domain over HTTP/1.1.
> - Sending binary data; SSE is text only, so encode binary as text first.

## Review
- What is SSE used for?::Pushing one-way real-time updates from a server to a browser over a single HTTP connection. #flashcard
- Which browser API consumes server-sent events?::The EventSource API. #flashcard
- How does SSE differ from WebSockets?::SSE is one-way (server to client) over HTTP, while WebSockets are two-way. #flashcard

## Related concepts
- [[WebSocket|WebSockets]] — two-way alternative for real-time communication
- [[Long polling]] — an older trick for near-real-time updates
- [[HTTP]] — the protocol SSE rides on
- [[REST API]] — the request/response style SSE complements
- [[Webhook]] — server-to-server push, conceptually similar in spirit

> [!info]- Learn more
> - [Server-sent events - Wikipedia](https://en.wikipedia.org/wiki/Server-sent_events)
> - [Using server-sent events - MDN](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
> - [HTML Server-Sent Events API - W3Schools](https://www.w3schools.com/html/html5_serversentevents.asp)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
