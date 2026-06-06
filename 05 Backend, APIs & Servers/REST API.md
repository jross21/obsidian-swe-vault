---
title: "REST API"
aliases: ["REST"]
tags: ["backend/api-style", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "API style"
status: new
level: intermediate
---

# REST API

> [!abstract] In a nutshell
> A common style of web API using HTTP verbs and URLs to work with resources.

## What it is
A REST API is a popular way to design a web [[API]] so that other programs can read and change data over the internet. The core idea is that everything is a "resource" — a user, a photo, an order — and each resource has its own address (a URL). You act on those resources using [[HTTP methods]]: GET to read, POST to create, PUT or PATCH to update, DELETE to remove.

Think of it like a well-organized library with a clear address system. Every book has a fixed shelf location (a URL), and there's a small, standard set of actions you can do: check out, return, add a new book, remove one. You don't need a custom procedure for each book — the same simple verbs work everywhere. REST brings that same predictability to web data.

Because REST builds directly on [[HTTP]] and usually exchanges data as [[JSON]], it's simple, widely understood, and works with almost any programming language. That's why it became the most common way services expose their data.

> [!tip] Why it matters
> - It's the most widespread API style, so you'll meet it constantly when connecting apps and services.
> - The conventions are simple and standard, making APIs easy to learn and predict.
> - It builds on tools developers already know — URLs, HTTP verbs, and JSON — so there's little extra to learn.

## Example
Asking a REST API to fetch the user with ID 42:

```
GET /users/42
->  { "id": 42, "name": "Sam", "email": "sam@example.com" }
```

The URL names the resource (user 42), and `GET` says "read it." Each [[Endpoint]] follows the same pattern.

## Diagram
```mermaid
flowchart LR
    Client -->|GET /users/42| API[REST API]
    Client -->|POST /users| API
    Client -->|DELETE /users/42| API
    API -->|JSON plus status code| Client
```

> [!warning] Common pitfalls
> - Using the wrong verb — for example, a GET request that secretly changes data, which breaks expectations and caching.
> - Designing URLs around actions ("/getUser") instead of resources ("/users/42"), which goes against the REST style.
> - Forgetting to return a meaningful [[Status code]], leaving clients unsure whether a request succeeded.
> - Assuming REST is a strict standard; it's really a set of conventions, so real-world APIs vary in how closely they follow it.

## Review
In REST, how do you act on a resource and what maps to each action?::Each resource has its own URL, and you use HTTP verbs to act on it — GET to read, POST to create, PUT/PATCH to update, DELETE to remove. #flashcard
Why should URLs be designed around resources instead of actions?::REST treats everything as a resource (e.g. /users/42), so action-based URLs like /getUser go against the style and lose REST's predictability. #flashcard
Is REST a strict standard?::No — it is a set of conventions, so real-world APIs vary in how closely they follow it. #flashcard

> [!info]- Learn more
> - [REST (MDN Glossary)](https://developer.mozilla.org/en-US/docs/Glossary/REST)
> - [HTTP request methods (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods)

## Connections
contrast:: [[GraphQL]]

## Related concepts
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[JSON]] — A lightweight, human-readable text format for structured data.
- [[Endpoint]] — A specific URL/route in an API that performs an operation.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
