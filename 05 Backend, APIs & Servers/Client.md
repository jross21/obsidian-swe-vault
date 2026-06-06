---
title: "Client"
aliases: []
tags: ["backend/concept", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Client

> [!abstract] In a nutshell
> Any program or device that requests services from a server.

## What it is
A client is the side that asks. It's any program or device that sends a request to a [[Server]] and waits for a response. Your web browser is a client. A mobile app is a client. Even a small command-line tool that fetches the weather is a client.

Picture ordering food at a restaurant. You're the client: you decide what you want, ask for it, and wait. The kitchen (the [[Server]]) does the work and brings it back. You don't need to know how the kitchen is organized — you just need to know how to place an order.

In the [[Client]]-server pairing, the client usually handles the parts the user sees and touches: the buttons, the screens, the typing. That's why the [[Frontend]] of an app is often called the client side. It sends requests off to a server and then displays whatever comes back.

> [!tip] Why it matters
> - The client is the other half of the model behind nearly all web and mobile software.
> - It's where the user experience lives, so client behavior directly shapes how fast and smooth an app feels.
> - Knowing what runs on the client versus the server helps you reason about security, speed, and what data is exposed.

## Example
A browser acting as a client requests a page, and the server replies:

```
Client (browser):  "GET /home please"
Server:            "Here's the HTML for /home"
```

The same idea applies to a phone app asking an [[API]] for your latest messages.

## Diagram
```mermaid
sequenceDiagram
    participant Client as Client browser or app
    participant Server
    Client->>Server: GET /home please
    Server-->>Client: HTML for /home
    Note over Client: Renders response for the user
```

> [!warning] Common pitfalls
> - Assuming "client" means a person or a customer — here it means a program or device.
> - Trusting the client too much: anything running on the user's device can be inspected or tampered with, so sensitive checks belong on the [[Server]].
> - Forgetting that a client can also be another server (one backend calling another's [[API]] is still a client in that exchange).
> - Mixing up client and [[Frontend]]; they overlap a lot but the frontend is specifically the visible part.

## Review
In the client-server relationship, what role does the client play?::The client is the side that asks — any program or device that sends a request to a server and waits for a response. #flashcard
Why should sensitive checks live on the server rather than the client?::Because anything running on the user's device can be inspected or tampered with, so the client cannot be trusted with security-critical logic. #flashcard
Can one server act as a client to another?::Yes — when one backend calls another's API, it is acting as a client in that exchange. #flashcard

> [!info]- Learn more
> - [Client (computing) (Wikipedia)](https://en.wikipedia.org/wiki/Client_(computing))
> - [What is a client? (TechTarget)](https://www.techtarget.com/searchenterprisedesktop/definition/client)

## Related concepts
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
