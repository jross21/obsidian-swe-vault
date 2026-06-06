---
title: "Session / cookie"
aliases: ["cookie", "Session / cookie"]
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Session

> [!abstract] In a nutshell
> A cookie is small data the browser stores; a session is the server's memory of a logged-in user.

## What it is
The web has a quirk: each request to a server is independent and forgetful by default, so the server doesn't naturally remember that you logged in two clicks ago. Sessions and cookies are the classic way to fix that. When you log in, the server creates a *session* — a little record in its memory or database saying "this person is logged in as Alice." It gives that record an ID and hands the ID to your browser as a *cookie*.

A cookie is just a small piece of text the browser stores and automatically sends back with every future request to that site. So on each visit, the browser quietly includes "session ID = abc123," and the server looks up that ID to recognize you. The real information stays safely on the server; the cookie just holds the claim ticket.

Think of a coat check at a theater. You hand over your coat (your login state lives with them) and get a numbered ticket (the cookie). The number itself is meaningless to a stranger, but when you show it later, the attendant matches it to your coat.

> [!tip] Why it matters
> - It's the traditional, well-understood way to keep users logged in across pages and visits.
> - Because the sensitive data lives on the server, the browser only ever holds a hard-to-guess ID.
> - Sessions are easy to invalidate instantly (just delete the server record), which is handy for "log out everywhere."

## Example
You log into a shopping site and check "Remember me." The server stores your session and sets a cookie like `session_id=a8f3...`. As you browse, your browser sends that cookie automatically, so the site keeps showing "Hi, Alice" and your cart — no need to log in on each page.

> [!warning] Common pitfalls
> - Confusing the two terms: the cookie is the *ticket* in the browser; the session is the *record* on the server.
> - This approach is [[Stateful vs stateless|stateful]] — the server must store every active session, which can be harder to scale than token-based [[JWT|JWTs]].
> - Not protecting cookies (missing the "HttpOnly" and "Secure" flags) can let attackers steal them.
> - Assuming cookies are private — they travel with every request and can be read if not secured.

## Review
What is the difference between a cookie and a session?::The cookie is a small ID ticket stored in the browser; the session is the actual record of the logged-in user kept on the server. #flashcard
Why is it safe that the browser only holds a session ID rather than the user's data?::The sensitive information lives on the server, so the browser only carries a hard-to-guess ID that is meaningless on its own. #flashcard
Why are sessions easy to invalidate for "log out everywhere"?::The server can simply delete the session record, instantly making the cookie's ID worthless. #flashcard

> [!info]- Learn more
> - [Session Management - OWASP Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html)
> - [Cookies - Auth0 Docs](https://auth0.com/docs/manage-users/cookies)

## Related concepts
- [[Stateful vs stateless]] — Stateful remembers data between interactions; stateless treats each request fresh with no memory.
- [[Authentication vs authorization]] — Authentication proves who you are; authorization decides what you're allowed to do.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*