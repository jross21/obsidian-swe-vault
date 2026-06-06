---
title: "Status code"
aliases: []
tags: ["backend/protocol", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Protocol"
status: new
level: intermediate
---

# Status code

> [!abstract] In a nutshell
> A 3-digit number a server returns indicating the result of a request, such as 200 OK, 404 Not Found, or 500 error.

## What it is
A status code is a short, three-digit number the [[Server]] sends back with every [[HTTP]] response to tell the [[Client]] what happened. Did the request succeed? Was the thing not found? Did the server crash? The number answers that at a glance, before the client even looks at the rest of the response.

The codes are grouped by their first digit, like floors in a building. 2xx means success (200 OK), 3xx means redirection (go look elsewhere), 4xx means the client made a mistake (404 Not Found — you asked for something that isn't there), and 5xx means the server itself failed (500 Internal Server Error). Once you know the groups, you can guess a code's meaning even if you've never seen it.

These codes are essential for understanding and debugging web traffic. A 200 tells your app the request worked and it can use the data; a 404 or 500 tells it something went wrong and to handle the error instead of pretending all is well.

> [!tip] Why it matters
> - Status codes tell clients what happened, so apps can react correctly to success or failure.
> - They're essential for debugging — the code instantly narrows down whether a problem is yours or the server's.
> - They let automated tools (browsers, monitoring, retries) make smart decisions without reading the full response.

## Example
The same [[Endpoint]] returning different outcomes:

```
GET /users/42   ->  200 OK          (found and returned)
GET /users/999  ->  404 Not Found   (no such user)
GET /users/42   ->  500 Error       (server crashed handling it)
```

The number tells the client how to interpret the response before reading its body.

## Diagram
```mermaid
flowchart TD
    Req[Client request] --> Srv[Server handles it]
    Srv --> Code{Status code}
    Code -->|2xx| Ok[Success use data]
    Code -->|3xx| Redirect[Redirect look elsewhere]
    Code -->|4xx| ClientErr[Client error bad request]
    Code -->|5xx| ServerErr[Server error it crashed]
```

> [!warning] Common pitfalls
> - Returning 200 OK even when something failed, which hides errors from the client.
> - Mixing up 4xx and 5xx: 4xx means the [[Client]] sent a bad request, 5xx means the [[Server]] itself broke.
> - Treating any non-200 as a fatal error — many 3xx and some 4xx codes are normal and expected.
> - Relying only on the status code and ignoring the response body, which often explains *why* something failed.

## Review
What do the first digits 2xx, 4xx, and 5xx tell you about an HTTP response?::2xx means success, 4xx means the client made a mistake, and 5xx means the server itself failed. #flashcard
Why is returning 200 OK even when something failed a problem?::It hides errors from the client, so the app proceeds as if everything worked when it did not. #flashcard
Whose fault is a 404 versus a 500, and how should you treat the response body?::404 is a client error and 500 is a server error; you should still read the response body, which often explains why it failed. #flashcard

> [!info]- Learn more
> - [HTTP response status codes - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
> - [List of HTTP status codes - Wikipedia](https://en.wikipedia.org/wiki/List_of_HTTP_status_codes)

## Related concepts
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
