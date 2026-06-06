---
title: "Request"
aliases: ["Request/response"]
tags: ["backend/more-concepts", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "More concepts"
status: new
level: intermediate
---

# Request

> [!abstract] In a nutshell
> A message a client sends to a server asking it to do something or hand back some data, usually answered by a matching response.

## What it is
A request is how one computer politely asks another computer for something. When you type a web address, click a link, or an app loads your messages, your device (the *client*) sends a request to a server. The request says what you want — for example, "give me this page" or "save this new comment" — and includes extra details like who you are and what format you'd like back.

The server reads the request, does the work, and sends a *response* back. This back-and-forth pairing is so common it's often called the request/response cycle, and it's the basic heartbeat of the web.

Think of a request like ordering at a restaurant. You (the client) tell the waiter (the request) what you want, with any special instructions. The kitchen (the server) prepares it and the waiter brings back your meal (the response). You don't go into the kitchen yourself — you just send a clear order and wait for what comes back.

> [!tip] Why it matters
> - It's the fundamental way clients and servers talk, from web pages to mobile apps to APIs.
> - Understanding requests helps you debug why a page won't load or an action fails.
> - Each request carries a *method* (like GET to fetch or POST to send) that signals intent.
> - Requests include headers and sometimes a body, which carry the real details.

## Example
```http
GET /users/42 HTTP/1.1
Host: api.example.com
Accept: application/json
Authorization: Bearer abc123
```
This request asks the server to fetch (GET) the user with id 42, expects JSON back, and proves who's asking with a token.

## Diagram
```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: Request: GET /users/42
  S->>S: Look up user 42
  S-->>C: Response: 200 OK + user data
```

> [!warning] Common pitfalls
> - Confusing the *request* (what you send) with the *response* (what comes back).
> - Using the wrong method, like sending data with GET instead of POST.
> - Forgetting required headers such as authentication, leading to rejected requests.
> - Assuming requests always succeed — networks fail and servers return errors.

## Review
What is a request in web terms?::A message a client sends to a server asking it to fetch data or perform an action. #flashcard
What usually answers a request?::A response, sent back by the server with a status and any requested data. #flashcard
What does the request method tell the server?::What kind of action is wanted, such as GET to fetch or POST to send data. #flashcard

## Related concepts
- Response — what the server sends back to answer a request
- [[HTTP]] — the rules requests and responses follow on the web
- Client-server — the setup where clients send requests to servers
- [[API]] — a defined set of requests a server agrees to handle
- [[Endpoint]] — the specific address a request is sent to

> [!info]- Learn more
> - [How the Web Works: HTTP Request/Response Cycle - Turing School](https://backend.turing.edu/module2/lessons/how_the_web_works_http)
> - [Understanding the HTTP Request-Response Cycle - DEV Community](https://dev.to/arkadiptakundu/understanding-the-http-request-response-cycle-g5b)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
