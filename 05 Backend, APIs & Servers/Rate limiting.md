---
title: "Rate limiting"
aliases: []
tags: ["backend/concept", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Concept"
status: new
level: intermediate
---

# Rate limiting

> [!abstract] In a nutshell
> Capping how many requests a client can make in a time window.

## What it is
Rate limiting is a rule that says "you can only make so many requests in a given period." If a client — a user, an app, or a script — goes over that limit, the [[Server]] temporarily refuses extra requests, usually responding with a "Too Many Requests" error until the window resets.

This protects a service from being overwhelmed, whether by accident (a buggy app stuck in a loop) or on purpose (an attacker hammering the system). It also keeps things fair, so one heavy user can't hog all the capacity and slow everyone else down.

Think of rate limiting like a theme-park ride that lets a fixed number of people on each cycle. No matter how big the crowd, the ride takes a set number per run — everyone else waits their turn. That keeps the ride safe and running smoothly instead of being mobbed all at once.

> [!tip] Why it matters
> - Protects a [[Server]] or [[API]] from overload, keeping it responsive for everyone.
> - Defends against abuse like brute-force login attempts or denial-of-service attacks — a core [[Security]] measure.
> - Controls cost, since each request often consumes real compute, bandwidth, or money.

## Example
A common policy: "Max 100 requests per minute per user." When exceeded, the [[API]] responds:

```
HTTP/1.1 429 Too Many Requests
Retry-After: 30
```

The `429` status tells the client it's been throttled, and `Retry-After: 30` suggests waiting 30 seconds before trying again.

> [!warning] Common pitfalls
> - Setting limits too low and blocking legitimate users, or too high and offering no real protection.
> - Limiting by IP address alone — many users can share one IP (e.g. an office), and attackers can rotate IPs.
> - Not telling clients they've been limited; a clear `429` and `Retry-After` header is far friendlier than silently dropping requests.

## Review
What does an HTTP 429 status code signal, and what does the `Retry-After` header add?::That the client has sent too many requests in a time window (it's been throttled); `Retry-After` suggests how many seconds to wait before retrying. #flashcard
Why is limiting purely by IP address a weak strategy?::Many users can share one IP (e.g. an office), and attackers can rotate IPs, so it both over-blocks and under-protects. #flashcard
Besides preventing overload, what does rate limiting defend against?::Abuse such as brute-force login attempts and denial-of-service attacks, and it controls cost since each request consumes real resources. #flashcard

> [!info]- Learn more
> - [429 Too Many Requests - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429)
> - [429 Errors Explained: Rate Limit or API Attack? - Indusface](https://www.indusface.com/learning/429-error-rate-limiting-or-under-attack/)

## Related concepts
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Security]]

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
