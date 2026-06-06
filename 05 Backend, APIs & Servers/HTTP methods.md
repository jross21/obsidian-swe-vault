---
title: "HTTP methods (verbs)"
aliases: ["HTTP methods (verbs)", "verbs"]
tags: ["backend/protocol", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Protocol"
status: new
level: intermediate
---

# HTTP methods

> [!abstract] In a nutshell
> Actions in HTTP: GET (read), POST (create), PUT/PATCH (update), DELETE (remove).

## What it is
HTTP methods, also called verbs, are the small set of action words that say what an [[HTTP]] request is trying to do. Every request includes one. The main ones are GET (read something), POST (create something new), PUT and PATCH (update something), and DELETE (remove something). The URL says *what* you're acting on; the method says *how* you want to act on it.

Think of a librarian and a stack of index cards. The card (the URL) names a specific book, and you tell the librarian which action you want: look it up, add a new card, change the details on a card, or throw a card away. Same card, different actions — the verb is what makes your intention clear.

These verbs are the core of how a [[REST API]] works. By combining a method with an [[Endpoint]], you get a precise operation: `GET /users/42` reads user 42, while `DELETE /users/42` removes them. Some methods, like GET and DELETE, are [[Idempotent]] — repeating them has the same effect as doing them once.

> [!tip] Why it matters
> - They define what an API request is trying to do, which is the foundation of REST.
> - Using the right verb makes APIs predictable and lets tools cache or retry safely.
> - They clearly separate safe reads (GET) from changes (POST, PUT, DELETE), which matters for safety and design.

## Example
The same resource, two different intentions:

```
GET  /users/42     ->  read user 42 (no changes)
POST /users        ->  create a new user
```

GET just fetches data; POST sends new data to be stored.

## Diagram
```mermaid
flowchart LR
    GET[GET reads] --> R[Resource at URL]
    POST[POST creates] --> R
    PUT[PUT or PATCH updates] --> R
    DELETE[DELETE removes] --> R
```

> [!warning] Common pitfalls
> - Using GET to change data — GET should be safe and read-only, so this breaks expectations and caching.
> - Mixing up PUT and PATCH: PUT usually replaces the whole resource, while PATCH updates only some fields.
> - Assuming POST is [[Idempotent]] — sending it twice often creates two records, unlike GET or DELETE.
> - Forgetting that the method is separate from the URL; the same [[Endpoint]] behaves differently per verb.

## Review
In an HTTP request, what does the URL specify versus what the method specifies?::The URL says what resource you are acting on; the method says how you want to act on it (read, create, update, delete). #flashcard
What is the difference between PUT and PATCH?::PUT usually replaces the whole resource, while PATCH updates only some fields. #flashcard
Why is GET considered idempotent and safe but POST is not?::Repeating GET has no side effects and returns the same result, while sending POST twice often creates two records. #flashcard

> [!info]- Learn more
> - [HTTP request methods - MDN](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)
> - [Idempotent - MDN Glossary](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent)

## Related concepts
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[Idempotent]] — An operation that gives the same result no matter how many times you repeat it.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
