---
title: "mTLS"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: advanced
---

# mTLS

> [!abstract] In a nutshell
> Mutual TLS: both client and server present certificates, so each proves its identity to the other.

## What it is
Normally when you visit a website over [[HTTPS]], only the server proves who it is. It sends a [[Digital certificate]], your browser checks it, and an encrypted connection is set up. The server, however, has no certificate-based proof of who *you* are; it usually relies on a password or token instead.

mTLS, short for mutual TLS, adds the missing half. Both sides hold a certificate, and both sides verify the other before any data flows. The client proves its identity to the server, and the server proves its identity to the client. Only when both checks pass does the conversation begin.

Imagine a secret club where, instead of just the doorman showing his badge, *you* also have to show a club-issued membership card, and the doorman checks it against the club's records. Both of you confirm the other belongs there before letting the meeting happen. That two-way check is exactly what mTLS does for software talking to software.

> [!tip] Why it matters
> - It's the standard way [[microservices]] inside a company trust each other without passwords.
> - It blocks a [[Man-in-the-middle attack]]: an attacker can't authenticate as either side.
> - It secures machine-to-machine traffic where there's no human to type a password, like IoT devices or [[API]] integrations.
> - It's a core building block of "zero trust" networks, where nothing is trusted by default.

## Example
A typical mTLS handshake, in plain steps:

```text
1. Client connects to Server.
2. Server sends its certificate  -> Client verifies it (normal TLS).
3. Server requests the Client's certificate.
4. Client sends its certificate  -> Server verifies it (the extra "mutual" step).
5. Both verified -> encrypted, mutually authenticated session begins.
```

The only difference from ordinary TLS is steps 3 and 4: the server demands proof of identity from the client too.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: Hello, let's connect
    Server->>Client: Here is my certificate
    Client->>Client: Verify server certificate
    Server->>Client: Now show me YOUR certificate
    Client->>Server: Here is my certificate
    Server->>Server: Verify client certificate
    Note over Client,Server: Both verified, encrypted session begins
```

> [!warning] Common pitfalls
> - Every client now needs its own certificate, which means real work to issue, rotate, and revoke them at scale.
> - Forgetting to rotate client certificates before they expire silently breaks connections.
> - mTLS authenticates identity but doesn't decide *permissions*; pair it with [[RBAC]] or similar to control what each client may do.
> - It's overkill for typical public websites where users authenticate with passwords; it shines for internal service-to-service traffic.

## Review
How does mTLS differ from regular TLS?::In mTLS both the client and server present and verify certificates, not just the server. #flashcard
Where is mTLS most commonly used?::For machine-to-machine traffic like microservices, APIs, and IoT devices inside a network. #flashcard
Why does mTLS stop man-in-the-middle attacks?::An attacker can't produce a valid certificate for either side, so neither will trust them. #flashcard

## Related concepts
- [[TLS]] — the one-way version mTLS extends
- [[Digital certificate]] — the credential each side presents
- Certificate authority — issues and vouches for the certificates
- [[Man-in-the-middle attack]] — the threat mTLS defends against
- [[microservices]] — a common place mTLS secures internal traffic

> [!info]- Learn more
> - [What is mTLS? — Cloudflare](https://www.cloudflare.com/learning/access-management/what-is-mutual-tls/)
> - [What is Mutual TLS (mTLS)? — Teleport](https://goteleport.com/learn/what-is-mtls/)
> - [Mutual TLS: A Tutorial — Built In](https://builtin.com/software-engineering-perspectives/mutual-tls-tutorial)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
