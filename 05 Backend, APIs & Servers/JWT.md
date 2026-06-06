---
title: "JWT (JSON Web Token)"
aliases: ["JSON Web Token", "JWT (JSON Web Token)"]
tags: ["backend/security", "type/concept", "topic/web", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# JWT

> [!abstract] In a nutshell
> A signed token carrying user identity and claims, used to keep someone logged in across requests.

## What it is
A JWT (JSON Web Token, often pronounced "jot") is a small, self-contained piece of text that says who a user is and what they're allowed to do. After you log in, the server creates this token, cryptographically *signs* it, and hands it back to your browser or app. From then on, you send the token with each request, and the server can trust it without looking anything up.

The token has three parts separated by dots: a header, a payload of "claims" (like your user ID and role), and a signature. The signature is the clever part — it's generated with a secret key only the server knows, so if anyone tampers with the contents, the signature no longer matches and the token is rejected. The data inside is readable by anyone, though, so it's not for secrets.

Think of a JWT like a tamper-proof wristband at a festival. The staff check your ticket once at the gate, then give you a wristband. After that, you flash the wristband to get into different areas — nobody re-checks your ticket. The hologram on the band makes it nearly impossible to fake.

> [!tip] Why it matters
> - It's a common, [[Stateful vs stateless|stateless]] way to handle [[Authentication vs authorization|authentication]] in APIs — the server doesn't have to store session data for every logged-in user.
> - It scales well: any server holding the secret key can verify the token, which suits [[Microservices]] and load-balanced systems.
> - It's the backbone of many modern login flows and works neatly with [[OAuth]].

## Example
After login, the server returns a token, and the client sends it on every later request inside an HTTP header:

```
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOjQyfQ.SflKx...
```

The three dot-separated chunks are the header, the payload (`{"userId":42}`), and the signature.

## Diagram
```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: Login with credentials
    S->>S: Sign token with secret key
    S-->>C: Return JWT
    C->>S: Request with Bearer token
    S->>S: Verify signature
    S-->>C: Response if token valid
```

> [!warning] Common pitfalls
> - Putting sensitive data (passwords, secrets) in the payload — it's only encoded, not encrypted, so anyone can read it.
> - Forgetting an expiry: a stolen token stays valid until it expires, and JWTs are hard to revoke early.
> - Trusting a token without verifying its signature — that defeats the entire point.
> - Storing tokens insecurely in the browser, making them easy to steal via cross-site scripting.

## Review
What are the three dot-separated parts of a JWT?::The header, the payload of claims (like user ID and role), and the signature. #flashcard
Why should you never put sensitive data in a JWT payload?::The payload is only encoded, not encrypted, so anyone holding the token can read it. #flashcard
How does a JWT signature prevent tampering?::It is generated with a secret key only the server knows, so any change to the contents makes the signature no longer match and the token is rejected. #flashcard

> [!info]- Learn more
> - [JSON Web Token Introduction - jwt.io](https://www.jwt.io/introduction)
> - [JSON Web Token - Wikipedia](https://en.wikipedia.org/wiki/JSON_Web_Token)
> - [RFC 7519 - JSON Web Token (JWT)](https://datatracker.ietf.org/doc/html/rfc7519)

## Related concepts
- [[Authentication vs authorization]] — Authentication proves who you are; authorization decides what you're allowed to do.
- [[Stateful vs stateless]] — Stateful remembers data between interactions; stateless treats each request fresh with no memory.
- [[OAuth]] — A standard that lets you grant an app limited access without sharing your password.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*