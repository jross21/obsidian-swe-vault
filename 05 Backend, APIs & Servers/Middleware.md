---
title: "Middleware"
aliases: []
tags: ["backend/concept", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Middleware

> [!abstract] In a nutshell
> Code that sits between a request and response to handle cross-cutting tasks.

## What it is
Middleware is code that runs in the middle of handling a web request — after the request arrives at your [[Server]] but before (and sometimes after) your main logic produces a response. Each piece of middleware can inspect the request, change it, stop it, or pass it along to the next step. They're usually arranged in a chain, so a request flows through one piece after another.

The reason middleware exists is that many tasks need to happen for almost every request: checking who the user is, logging what came in, parsing the data in the request body, or adding security headers. Rather than copy that logic into every single handler, you put it in middleware once and it applies everywhere.

Think of middleware like the security checkpoints and processing stations at an airport. Before you reach your gate (your actual destination), you pass through check-in, security screening, and a boarding-pass scan. Each station does one job and hands you off to the next — and any of them can stop you if something's wrong.

> [!tip] Why it matters
> - Keeps "cross-cutting" concerns (auth, logging, parsing) in one place instead of scattered everywhere.
> - Makes request handling composable — you add or remove behavior by adding or removing a middleware.
> - Centralizes things like authentication so every route is protected consistently.

## Example
A typical Express ([[Node.js]]) middleware that checks for a logged-in user:

```javascript
function requireAuth(req, res, next) {
  if (!req.user) {
    return res.status(401).send("Please log in");
  }
  next(); // pass control to the next step
}
```

If the user is missing, it stops the request; otherwise it calls `next()` to continue down the chain.

> [!warning] Common pitfalls
> - Forgetting to call `next()` (or its equivalent), which leaves the request hanging forever with no response.
> - Putting middleware in the wrong order — e.g. logging after auth blocks the request, so failed attempts never get logged.
> - Doing heavy work in middleware that runs on every request, slowing the whole app down.

## Review
Why does middleware exist instead of putting tasks like auth and logging in every handler?::So cross-cutting concerns are written once in one place and apply to every request, instead of being copied into each route. #flashcard
What happens if a middleware function never calls `next()`?::The request hangs forever with no response, because control is never passed to the next step in the chain. #flashcard
Why does the order of middleware matter?::Each piece runs in sequence, so misordering (e.g. logging after auth blocks the request) means some middleware never runs for certain requests. #flashcard

> [!info]- Learn more
> - [Using middleware (Express.js docs)](https://expressjs.com/en/guide/using-middleware/)
> - [Middleware in Express - GeeksforGeeks](https://www.geeksforgeeks.org/node-js/middleware-in-express-js/)

## Related concepts
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
