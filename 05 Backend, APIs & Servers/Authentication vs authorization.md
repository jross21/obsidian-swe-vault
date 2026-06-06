---
title: "Authentication vs authorization"
aliases: ["Authentication", "Authorization"]
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Authentication vs authorization

> [!abstract] In a nutshell
> Authentication proves who you are; authorization decides what you're allowed to do.

## What it is
These two words sound almost identical and are constantly mixed up, but they answer two different questions. Authentication (often shortened to "authn") asks *"Who are you?"* — it's the act of proving your identity, usually by logging in with a username and password. Authorization (often shortened to "authz") asks *"What are you allowed to do?"* — it decides which actions and data you can reach once your identity is known.

The order matters: you authenticate first, then the system authorizes you. Being authenticated does not automatically mean you can do everything; a logged-in user might still be blocked from an admin-only page.

Think of arriving at a hotel. Showing your ID at the front desk to prove you're the person on the reservation is authentication. The key card they hand you, which opens your room and the gym but *not* other guests' rooms or the staff office, is authorization. One confirms who you are; the other limits where you can go.

> [!tip] Why it matters
> - It's the foundation of all access control — almost every app needs both.
> - Confusing them leads to security holes: for example, checking that someone is logged in but forgetting to check whether *that specific user* is allowed to delete a record.
> - Clear separation makes systems easier to reason about and audit.

## Example
A user logs in with their email and password — that's authentication. When they try to open the `/admin` dashboard, the server checks their role and sees they're a regular user, so it returns "403 Forbidden" — that's authorization in action. Login succeeded, but the action was not permitted.

## Diagram
```mermaid
flowchart TD
    User[User makes request] --> Authn{Authentication<br/>who are you}
    Authn -->|Login fails| Deny401[401 Unauthorized]
    Authn -->|Identity proven| Authz{Authorization<br/>what may you do}
    Authz -->|Permitted| Allow[Action allowed]
    Authz -->|Not permitted| Deny403[403 Forbidden]
```

> [!warning] Common pitfalls
> - Assuming "logged in" means "allowed to do anything" — you still need per-action permission checks.
> - Doing authorization only in the [[Frontend]] (hiding a button) without enforcing it on the server, where it actually matters.
> - Mixing up the terms in conversation, which causes confusing bug reports and design discussions.
> - Leaking *why* a request failed (e.g. "wrong password" vs "no permission") in ways that help attackers.

## Review
What question does authentication answer versus authorization?::Authentication asks "Who are you?" (proving identity); authorization asks "What are you allowed to do?" (deciding permitted actions). #flashcard
Why does being authenticated not automatically mean you can do anything?::You still need per-action permission checks, since a logged-in user can still be blocked from admin-only actions. #flashcard
What HTTP status code signals an authorization failure for a logged-in user trying a forbidden action?::403 Forbidden — the login succeeded but the action was not permitted. #flashcard

> [!info]- Learn more
> - [Authentication vs. Authorization - Auth0 Docs](https://auth0.com/docs/get-started/identity-fundamentals/authentication-and-authorization)
> - [Authentication vs Authorization - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/difference-between-authentication-and-authorization/)

## Related concepts
- [[JWT]] — A signed token carrying user identity/claims, used to keep someone logged in across requests.
- [[OAuth]] — A standard that lets you grant an app limited access without sharing your password.
- [[Session]] — A cookie is small data the browser stores; a session is server-side memory of a logged-in user.
- [[Security]]

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*