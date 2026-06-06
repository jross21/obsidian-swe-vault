---
title: "Node.js"
aliases: []
tags: ["runtimes-build/runtime", "type/tool", "topic/web"]
category: "Runtimes & Build Tools"
sub-category: "Runtime"
status: new
level: intermediate
---

# Node.js

> [!abstract] In a nutshell
> A [[Runtime]] that lets [[JavaScript]] run outside the browser, for example on servers.

## What it is
For a long time, [[JavaScript]] only ran inside web browsers. It was the language for making web pages interactive, and that was it. Node.js changed that. It is a [[Runtime]] — a program that can take JavaScript code and actually execute it — but it runs on your own computer or on a server, completely outside any browser.

A handy analogy: imagine a talented actor who could only ever perform in one specific theater. Node.js is like giving that actor the ability to perform anywhere — on TV, in films, on the radio. The actor (JavaScript) didn't change, but suddenly they could work in far more places.

Under the hood, Node.js uses the same fast JavaScript engine that powers Google Chrome (called V8) and adds extra abilities the browser never gave it, like reading files, talking to databases, and handling network requests.

> [!tip] Why it matters
> - It made JavaScript a "full-stack" language: you can write both the website front-end and the server back-end in the same language.
> - It powers a huge number of web servers, command-line tools, and build systems.
> - Many developer tools you'll meet (including [[npm]] and most bundlers) are built to run on Node.js.

## Example
A tiny web server in Node.js that replies "Hello" to anyone who visits:

```js
const http = require("http");
http.createServer((req, res) => {
  res.end("Hello from Node.js");
}).listen(3000);
```

Run this with `node server.js` and your computer is now serving a web page — no browser required.

> [!warning] Common pitfalls
> - Assuming browser-only features (like the `document` or `window` objects) exist in Node — they don't, because there's no web page.
> - Confusing Node.js (the runtime) with [[npm]] (the package manager that ships alongside it).
> - Forgetting that Node runs tasks on a single main thread via an [[Event loop]], so long, blocking work can freeze everything.

## Review
What did Node.js change about where JavaScript can run?::It lets JavaScript run outside the browser — on your computer or a server — by providing a runtime that executes the code. #flashcard
Which JavaScript engine does Node.js use under the hood?::V8, the same fast engine that powers Google Chrome. #flashcard
Why can long, blocking work freeze a Node.js program?::Node runs tasks on a single main thread via an event loop, so blocking work stalls everything. #flashcard

> [!info]- Learn more
> - [Node.js Documentation](https://nodejs.org/en/docs)
> - [The V8 JavaScript Engine | Node.js Learn](https://nodejs.org/learn/getting-started/the-v8-javascript-engine)

## Related concepts
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[npm]] — The default package manager and registry for JavaScript/Node.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.
- [[Event loop]]

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
