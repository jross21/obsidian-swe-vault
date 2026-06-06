---
title: "Endpoint"
aliases: []
tags: ["backend/concept", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Endpoint

> [!abstract] In a nutshell
> A specific URL or route in an API that performs an operation.

## What it is
An endpoint is one particular address in an [[API]] that does a specific job. It's usually a URL like `/api/login` or `/users/42`. When a [[Client]] sends a request to that address, the [[Server]] runs the matching piece of code and sends back a response. Each endpoint is a distinct "thing the API can do."

Think of a big office building with many doors, each labeled for a purpose: one door for deliveries, one for visitors, one for staff. You go to the right door for the task you have. Endpoints are those labeled doors into a backend service — each one leads to a specific operation, and you pick the one that matches what you want to do.

In a [[REST API]], an endpoint is the combination of a URL and an [[HTTP methods|HTTP method]]. So `GET /users/42` and `DELETE /users/42` share the same URL but are different operations — reading versus deleting. The endpoint is what the [[Route]] points to: the actual handler that does the work.

> [!tip] Why it matters
> - Endpoints are the addressable "doors" into a backend, so they define everything an API can do.
> - Clear, well-named endpoints make an API easy to understand and use.
> - When connecting to a service, knowing its endpoints tells you exactly what's available.

## Example
A login endpoint that a client posts credentials to:

```
POST /api/login
{ "email": "sam@example.com", "password": "..." }
->  200 OK  { "token": "abc123" }
```

The URL `/api/login` is the endpoint; the [[Server]] checks the credentials and returns a token.

> [!warning] Common pitfalls
> - Confusing an endpoint (a specific URL + method) with the whole [[API]] (the full collection of endpoints).
> - Forgetting that the same URL can be several endpoints depending on the [[HTTP methods|HTTP method]] used.
> - Exposing endpoints without proper access checks, letting anyone trigger sensitive operations.
> - Naming endpoints inconsistently, which makes the API confusing and hard to predict.

## Review
In a REST API, what makes up an endpoint?::The combination of a URL and an HTTP method — so GET /users/42 and DELETE /users/42 share a URL but are different endpoints (reading vs deleting). #flashcard
How does an endpoint differ from the whole API?::An endpoint is one specific URL + method (a single thing the API can do), while the API is the full collection of endpoints. #flashcard
Why can the same URL represent several endpoints?::Because the HTTP method also matters — the same URL with different methods triggers different operations. #flashcard

> [!info]- Learn more
> - [What is an API Endpoint? (Postman Blog)](https://blog.postman.com/what-is-an-api-endpoint/)
> - [Routes and Endpoints (WordPress REST API Handbook)](https://developer.wordpress.org/rest-api/extending-the-rest-api/routes-and-endpoints/)

## Related concepts
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Route]]

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
