---
title: "API (Application Programming Interface)"
aliases: ["API (Application Programming Interface)", "Application Programming Interface"]
tags: ["core-concepts/interfaces", "type/concept", "topic/web"]
category: "Core Concepts & Terms"
sub-category: "Interfaces"
status: new
level: intermediate
---

# API

> [!abstract] In a nutshell
> A defined set of requests one piece of software can make to another, and the responses it gets back.

## What it is
An API is an agreed-upon way for two programs to talk. It spells out exactly what you can ask for, how to ask, and what you'll get back. You don't need to know how the other program works inside; you just need to follow its rules for requests and responses.

This is a form of [[Abstraction]]: the messy internal details stay hidden, and you only deal with a clean, documented set of operations. One program publishes its API ("here's what you can ask me to do"), and other programs call it to get things done.

Think of a restaurant menu. The menu lists exactly what you can order and what you'll receive. You don't walk into the kitchen or learn the recipes; you just place an order in the agreed format and food comes back. An API is the menu between two pieces of software.

> [!tip] Why it matters
> - It lets programs cooperate without knowing each other's internal details.
> - It lets companies expose their data or features safely (you get only what the API allows).
> - It powers almost everything connected: maps, payments, weather, logins, and more.

## Example
```http
GET https://api.weather.com/v1/forecast?city=Portland

Response:
{ "city": "Portland", "high": 72, "low": 55, "condition": "cloudy" }
```
You send a request following the weather API's rules, and it sends back today's forecast as structured data your program can read.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant API
    participant Server
    Client->>API: Request with key
    API->>Server: Forward allowed operation
    Server-->>API: Result data
    API-->>Client: Structured response
```

> [!warning] Common pitfalls
> - Confusing the API (the contract) with the server that implements it; the API is the agreed interface, not the code behind it.
> - Ignoring authentication: many APIs require a key or token, and calls fail without one.
> - Assuming an API never changes; providers update or deprecate them, which can break your app. A versioned [[REST API]] helps here.

## Review
Why is an API considered a form of abstraction?::It hides the messy internal details of how a system works and exposes only a clean, documented set of operations you can request. #flashcard
What is the difference between an API and the server that implements it?::The API is the agreed contract describing requests and responses, while the server is the actual code behind it that fulfills those requests. #flashcard
Why might an existing API call suddenly fail even with no change to your code?::Providers can update or deprecate APIs, or require authentication via a key or token, so missing/expired credentials or version changes can break calls. #flashcard

> [!info]- Learn more
> - [API - Wikipedia](https://en.wikipedia.org/wiki/API)
> - [What is an API? - AWS](https://aws.amazon.com/what-is/api/)
> - [What Is an API (Application Programming Interface)? - IBM](https://www.ibm.com/think/topics/api)

## Related concepts
- [[SDK]] — A bundle of tools, libraries, docs, and code samples for building on a specific platform.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[Endpoint]] — A specific URL/route in an API that performs an operation.
- [[Abstraction]] — Hiding complex details behind a simple interface so you only deal with what matters.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
