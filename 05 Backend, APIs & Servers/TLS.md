---
title: "TLS/SSL"
aliases: ["SSL", "TLS/SSL"]
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# TLS

> [!abstract] In a nutshell
> The encryption that turns HTTP into HTTPS, scrambling data so it can't be read in transit.

## What it is
TLS (Transport Layer Security) is the technology that protects data as it travels between your browser and a website. When you see `https://` and a little padlock in the address bar, TLS is doing its job. "SSL" is the older name for the same idea, and people still say "SSL" out of habit, but modern systems all use TLS.

The magic happens in two stages. First comes a quick "handshake" where your browser and the server agree on secret keys, and the browser checks the server's certificate to make sure it's really talking to, say, your bank and not an imposter. After that, everything they send each other is encrypted with those shared secret keys, so anyone snooping on the network sees only scrambled gibberish.

Think of it like passing notes in a classroom using a secret code that only you and your friend know. Even if the note gets intercepted on its way across the room, the person reading it just sees nonsense. The handshake is the moment you both agreed on the code before class started.

> [!tip] Why it matters
> - Keeps passwords, credit-card numbers, and private messages unreadable to attackers on the same network (like public Wi-Fi).
> - Proves a website is who it claims to be, thanks to its certificate, so you don't get tricked by fakes.
> - Detects tampering: if someone alters the data in transit, the connection breaks instead of silently delivering bad data.
> - It's now expected everywhere; browsers warn users away from plain [[HTTP]] sites.

## Example
```
http://example.com    -> data sent in plain text, anyone can read it
https://example.com   -> data wrapped in TLS encryption, unreadable in transit
```
The only visible difference is the `s`, but under the hood TLS adds the handshake and encryption that make the second one safe.

## Diagram
```mermaid
sequenceDiagram
    participant Browser
    participant Server
    Browser->>Server: Hello, lets talk securely
    Server->>Browser: Here is my certificate and public key
    Browser->>Server: Verified. Lets agree on a secret key
    Note over Browser,Server: Both now share a session key
    Browser->>Server: Encrypted request
    Server->>Browser: Encrypted response
```

> [!warning] Common pitfalls
> - Confusing TLS with hashing or storage encryption: TLS protects data *in transit*, not data sitting in a database.
> - Letting certificates expire, which breaks the padlock and scares users away.
> - Assuming HTTPS means the site itself is trustworthy; it only means the connection is private, not that the owner is honest.
> - Mixing HTTP and HTTPS content on one page, which browsers flag as "mixed content."

## Review
What does the TLS handshake accomplish before data is exchanged?::It verifies the server's identity and lets both sides agree on shared secret keys for encryption. #flashcard
What is the difference between TLS and SSL?::TLS is the modern successor to SSL; "SSL" is now mostly an outdated name for the same kind of encryption. #flashcard
Does TLS protect data stored in a database?::No, TLS only protects data while it travels across the network; stored data needs separate encryption. #flashcard

## Related concepts
- [[HTTPS]] — HTTP carried over a TLS-encrypted connection.
- [[HTTP]] — the unencrypted protocol TLS wraps to make it safe.
- Certificate authority — issues the certificates that prove a server's identity.
- Public-key cryptography — the two-key system the handshake relies on.
- [[Hashing]] — a related security tool, but for fingerprints rather than transit encryption.

> [!info]- Learn more
> - [How Does SSL Work? | Cloudflare](https://www.cloudflare.com/learning/ssl/how-does-ssl-work/)
> - [Transport Layer Security (TLS) | MDN](https://developer.mozilla.org/en-US/docs/Web/Security/Defenses/Transport_Layer_Security)
> - [What Happens in a TLS Handshake? | Cloudflare](https://www.cloudflare.com/learning/ssl/what-happens-in-a-tls-handshake/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
