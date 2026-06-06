---
title: "HTTP / HTTPS"
aliases: ["HTTP / HTTPS", "HTTPS"]
tags: ["backend/protocol", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Protocol"
status: new
level: intermediate
---

# HTTP

> [!abstract] In a nutshell
> The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.

## What it is
HTTP (HyperText Transfer Protocol) is the shared language browsers and servers use to talk to each other on the web. When you visit a page, your browser sends an HTTP [[Request]] ("please give me this page"), and the [[Server]] sends back an HTTP response ("here it is"). It's a strict set of rules about how those messages are written so both sides always understand each other.

Think of HTTP like the format of a postal letter. There's an agreed structure — an address, a greeting, a body — so anyone can read it. Both the sender and receiver follow the same conventions, so the message gets understood no matter who wrote it. HTTP does the same for web messages: it standardizes how requests and responses are shaped.

HTTPS is HTTP with a lock on it. The "S" means the conversation is encrypted using [[TLS]], so anyone snooping on the network sees only scrambled gibberish instead of your passwords or messages. Today HTTPS is effectively mandatory: browsers warn users away from plain HTTP sites, and trust depends on it.

> [!tip] Why it matters
> - Every web page load, form submission, and [[API]] call rides on HTTP, so it's the backbone of the web.
> - HTTPS protects sensitive data (logins, payments) from eavesdroppers and tampering.
> - Browsers now flag non-HTTPS sites as "Not Secure," hurting trust and search ranking.

## Example
A simplified HTTP request and response for loading a page:

```
Request:   GET /index.html HTTP/1.1
           Host: example.com

Response:  HTTP/1.1 200 OK
           Content-Type: text/html
           <html>...</html>
```

The browser asks for a file; the server replies with a [[Status code]] and the content.

## Diagram
```mermaid
sequenceDiagram
    participant Browser
    participant Server
    Browser->>Server: GET /index.html
    Note over Browser,Server: HTTPS wraps this in TLS encryption
    Server-->>Browser: 200 OK plus HTML
```

> [!warning] Common pitfalls
> - Thinking HTTP and HTTPS are different protocols — HTTPS is just HTTP wrapped in encryption.
> - Assuming HTTPS means a site is trustworthy; it only means the connection is encrypted, not that the site is honest.
> - Forgetting that HTTP is "stateless" — each request stands alone and the server doesn't remember you between requests unless you add things like cookies.
> - Confusing the URL prefix (`http://` vs `https://`) with security of the data once it reaches the server.

## Review
What is the relationship between HTTP and HTTPS?::HTTPS is not a different protocol — it is HTTP wrapped in TLS encryption so the conversation is scrambled to anyone snooping on the network. #flashcard
What does it mean that HTTP is "stateless"?::Each request stands alone and the server does not remember you between requests unless extra mechanisms like cookies are added. #flashcard
Does HTTPS guarantee a website is trustworthy?::No — it only means the connection is encrypted, not that the site itself is honest or safe. #flashcard

> [!info]- Learn more
> - [HTTP: Hypertext Transfer Protocol (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP)
> - [HTTPS (MDN Glossary)](https://developer.mozilla.org/en-US/docs/Glossary/HTTPS)

## Related concepts
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[Request]]
- [[TLS]]

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
