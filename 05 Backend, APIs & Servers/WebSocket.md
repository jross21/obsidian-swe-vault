---
title: "WebSocket"
aliases: []
tags: ["backend/networking", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# WebSocket

> [!abstract] In a nutshell
> A persistent two-way connection between browser and server for real-time updates like chat or live scores.

## What it is
A WebSocket is a long-lived connection that stays open between a browser and a server so both sides can send messages whenever they like. Normal web requests work like sending a letter: you ask, you wait, you get one reply, and the conversation ends. A WebSocket is more like a phone call that stays connected — either side can speak at any moment without redialing.

This "full-duplex" channel is perfect for things that need to update the instant something happens. Instead of the browser constantly asking "any news yet?" over and over (called polling), the server can simply push new data the moment it arrives.

Imagine an old-fashioned walkie-talkie that everyone has to take turns on, versus a regular phone where both people can talk at once. WebSockets give you the phone: continuous, two-way, and immediate.

> [!tip] Why it matters
> - **Real-time updates** — chat apps, live sports scores, stock tickers, and collaborative documents all need instant data.
> - **Lower overhead** — one persistent connection avoids the cost of repeatedly opening new requests.
> - **Server push** — the server can send data without waiting for the client to ask first.

## Example
Opening a WebSocket from the browser in JavaScript:

```javascript
const socket = new WebSocket("wss://example.com/chat");

socket.onopen = () => socket.send("Hello server!");
socket.onmessage = (event) => console.log("Got:", event.data);
```

The connection stays open; `onmessage` fires every time the server pushes something new, with no extra requests needed.

## Diagram
```mermaid
sequenceDiagram
    participant Browser
    participant Server
    Browser->>Server: HTTP request with Upgrade header
    Server-->>Browser: 101 Switching Protocols
    Note over Browser,Server: Connection now open both ways
    Browser->>Server: send message
    Server-->>Browser: push update
    Server-->>Browser: push another update
```

> [!warning] Common pitfalls
> - Forgetting to handle reconnection when the connection drops; networks are unreliable and sockets do close.
> - Using WebSockets for simple request/response where a normal [[REST API]] call would be simpler and cacheable.
> - Not securing the channel: use `wss://` (encrypted) rather than plain `ws://` in production.
> - Assuming messages always arrive in order or at all without your own acknowledgment logic for critical data.

## Review
How is a WebSocket different from a normal HTTP request?::It keeps one connection open so both sides can send messages anytime, instead of one ask-and-reply. #flashcard
What does "full-duplex" mean for a WebSocket?::Both client and server can send data at the same time, independently. #flashcard
Which URL scheme gives you an encrypted WebSocket?::wss:// (secure WebSocket). #flashcard

## Connections
prerequisite:: [[Latency]]

## Related concepts
- [[HTTP]] — the request/response protocol WebSockets upgrade away from for live data.
- Polling — the older approach of repeatedly asking the server, which WebSockets replace.
- [[Latency]] — WebSockets reduce delay by keeping the channel open.
- [[REST API]] — better suited for standard request/response operations.
- [[Server]] — the machine that pushes real-time updates over the socket.

> [!info]- Learn more
> - [The WebSocket API (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/API/WebSockets_API)
> - [WebSocket (Wikipedia)](https://en.wikipedia.org/wiki/WebSocket)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
