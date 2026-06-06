---
title: "Node.js (Express)"
aliases: ["Express"]
tags: ["backend/framework", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Framework"
status: new
level: intermediate
---

# Node.js (Express)

> [!abstract] In a nutshell
> Express is a minimal web framework for building APIs and servers on Node.js.

## What it is
Express is a small, popular toolkit for writing the server side of web apps in JavaScript, running on top of [[Node.js]]. Node.js lets JavaScript run outside the browser; Express adds a friendly layer on top so you can answer web requests without wiring up a lot of low-level plumbing yourself.

The core job of Express is *routing*: matching incoming requests (like "GET /users") to the function that should handle them and send a response. It's deliberately "minimal" — it doesn't force a database, folder layout, or many built-in features on you. You add what you need, often through small plug-in functions called middleware that run on each request to do things like logging, parsing, or checking [[Authentication vs authorization|authentication]].

Think of Express as the skeleton and traffic controller of a restaurant kitchen. It takes each order (request), routes it to the right station, and makes sure a finished plate (response) goes back out — but it leaves the actual recipes and ingredients up to you.

> [!tip] Why it matters
> - It's the classic, lightweight way to build JavaScript [[Backend|backends]], so teams can use one language across [[Frontend]] and back end.
> - Its simplicity makes it great for learning how web servers work and for spinning up quick APIs.
> - A huge ecosystem of middleware and tutorials means most problems are already solved.

## Example
A tiny Express server that returns JSON:

```javascript
const express = require('express');
const app = express();

app.get('/hello', (req, res) => {
  res.json({ message: 'Hi there!' });
});

app.listen(3000); // server now answers requests on port 3000
```

Visiting `/hello` returns `{ "message": "Hi there!" }`.

> [!warning] Common pitfalls
> - Because Express is so unopinionated, beginners often end up with messy, inconsistent project structures — you have to impose order yourself.
> - Forgetting to handle errors leaves requests hanging or crashes the server.
> - Mixing up [[Node.js]] (the runtime) with Express (a framework that runs on it) — they're related but not the same thing.
> - Blocking the single-threaded event loop with heavy synchronous work, which freezes all other requests.

## Review
What is Express's core job and why is it called "minimal"?::Routing — matching incoming requests to handler functions that send responses; "minimal" because it doesn't impose a database, folder layout, or many built-in features, so you add what you need via middleware. #flashcard
What is middleware in Express?::Small plug-in functions that run on each request to do things like logging, parsing, or checking authentication. #flashcard
Why can blocking synchronous work be dangerous in Express?::It blocks the single-threaded event loop, which freezes all other requests until the work finishes. #flashcard

> [!info]- Learn more
> - [Using middleware (Express.js docs)](https://expressjs.com/en/guide/using-middleware/)
> - [Express/Node introduction (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Express_Nodejs/Introduction)

## Related concepts
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*