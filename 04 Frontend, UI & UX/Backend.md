---
title: "Backend"
aliases: []
tags: ["frontend/concept", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# Backend

> [!abstract] In a nutshell
> The server-side part of an app that users never see: logic, databases, and APIs.

## What it is
The backend is the hidden engine of an app. When you use a website or mobile app, the parts you tap and look at are the [[Frontend]]. But behind those buttons, something has to remember your account, check your password, store your messages, and decide what data to send back. That work happens on the backend, which runs on a [[Server]] somewhere far away rather than on your own device.

The backend usually does three big jobs: it runs the business logic (the rules, like "you can't withdraw more money than you have"), it talks to a [[Database]] to save and fetch information, and it exposes an [[API]] so the frontend can ask it for things in a structured way.

Think of a restaurant. The dining room, menu, and waiter are the frontend, the parts you experience. The kitchen is the backend: you never go in there, but it's where the food is actually made, ingredients are stored, and the real work happens. You just place an order and get a result.

> [!tip] Why it matters
> - It handles data, security, and the heavy lifting that shouldn't (or can't) happen on a user's device.
> - Sensitive logic, like verifying payments or passwords, must live on the backend where users can't tamper with it.
> - It's where data is stored permanently, so your information is still there next time you log in.

## Example
A photo-sharing app: when you upload a picture, the frontend sends it to the backend. The backend saves the image, records who posted it in the [[Database]], and later sends that photo to your followers' feeds when they open the app.

> [!warning] Common pitfalls
> - Assuming the backend and [[Frontend]] are one thing — they're separate programs that usually talk over an [[API]].
> - Putting secret logic (like price calculations or permission checks) only in the frontend, where a savvy user can bypass it.
> - Forgetting the backend can be slow or fail; the frontend needs to handle errors and waiting gracefully.

## Review
What three big jobs does the backend usually do?::It runs business logic (the rules), talks to a database to save and fetch data, and exposes an API the frontend can call. #flashcard
Why must logic like verifying payments or passwords live on the backend?::So users can't tamper with it; sensitive checks placed only in the frontend can be bypassed by a savvy user. #flashcard
Where does a backend run, and why does that matter?::It runs on a server somewhere remote rather than the user's device, letting it store data permanently and do heavy lifting securely. #flashcard

> [!info]- Learn more
> - [Backend Development - GeeksforGeeks](https://www.geeksforgeeks.org/blogs/backend-development/)
> - [What Is Back-End Development? (Definition, Features) - Built In](https://builtin.com/software-engineering-perspectives/back-end-development)
> - [Backend Development Basics: Servers, Databases, and APIs - DEV](https://dev.to/rowsanali/backend-development-basics-servers-databases-and-apis-1l7h)

## Connections
contrast:: [[Frontend]]

## Related concepts
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Database]] — An organized, persistent store of data that apps can query and update.
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
