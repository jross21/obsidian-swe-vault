---
title: "CORS"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# CORS

> [!abstract] In a nutshell
> Browser rules that decide whether a web page can call an API on a different domain.

## What it is
CORS stands for Cross-Origin Resource Sharing. By default, browsers enforce a safety rule called the same-origin policy: a web page loaded from one site can't freely make requests to a different site. CORS is the controlled way to relax that rule. The server being called sends back special HTTP headers that say, in effect, "yes, pages from this other origin are allowed to read my response."

An "origin" is the combination of the protocol, domain, and port (for example `https://app.example.com`). If your page is served from one origin and tries to fetch data from another, the browser checks for the server's permission headers. If they're missing, the browser blocks the page from reading the response, even though the server may have technically replied.

Think of it like a bouncer at a private club checking a guest list. Your web page shows up from a different "address," and the bouncer (the browser) only lets it in to read the data if the club's owner (the server) has explicitly put that address on the approved list.

> [!tip] Why it matters
> - **It's a browser security feature** — it protects users from sneaky cross-site data theft.
> - **It's a frequent developer headache** — "blocked by CORS policy" is one of the most common errors when building front-ends that call APIs.
> - **The fix lives on the server** — the API you're calling must send the right headers; you can't fix it from the browser alone.

## Example
A server allowing a specific origin to call it, via response headers:

```http
Access-Control-Allow-Origin: https://app.example.com
Access-Control-Allow-Methods: GET, POST
```

For "non-simple" requests (like a `DELETE` or one with custom headers), the browser first sends a preflight `OPTIONS` request to ask permission before sending the real one.

## Diagram
```mermaid
sequenceDiagram
    participant Browser
    participant Server
    Browser->>Server: OPTIONS preflight, may I POST?
    Server-->>Browser: Allow-Origin and Allow-Methods headers
    Note over Browser: Permission granted
    Browser->>Server: actual POST request
    Server-->>Browser: response data
```

> [!warning] Common pitfalls
> - Thinking CORS is a server-to-server restriction; it is enforced by the *browser*, so tools like curl ignore it.
> - Setting `Access-Control-Allow-Origin: *` (allow everyone) on sensitive APIs, weakening security.
> - Forgetting to handle the preflight `OPTIONS` request, so the real request never gets sent.
> - Trying to "fix" CORS in the front-end code when the headers must come from the server you're calling.

## Review
What does CORS decide?::Whether a browser will let a web page read a response from a different origin. #flashcard
Who enforces CORS rules?::The browser, not the server (servers just declare what they allow). #flashcard
What is a preflight request?::An automatic OPTIONS request the browser sends first to check if the real cross-origin request is allowed. #flashcard

## Related concepts
- [[HTTP]] — CORS works through special HTTP headers.
- [[API]] — CORS most often comes up when a front-end calls a back-end API.
- Same-origin policy — the default browser rule that CORS selectively relaxes.
- [[REST API]] — the kind of endpoint that commonly triggers CORS errors.
- [[Reverse proxy]] — sometimes used to route requests through the same origin and sidestep CORS.

> [!info]- Learn more
> - [Cross-Origin Resource Sharing (CORS) (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)
> - [What is CORS? (AWS)](https://aws.amazon.com/what-is/cross-origin-resource-sharing/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
