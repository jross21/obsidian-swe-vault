---
title: "OAuth"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# OAuth

> [!abstract] In a nutshell
> A standard that lets you grant an app limited access to your account without sharing your password.

## What it is
OAuth is an agreed-upon set of rules that lets one app act on your behalf with another service — without you ever handing over your password. Instead of typing your Google password into some random app, OAuth lets Google ask you, "Do you want to let this app see your email address and name?" If you say yes, the app gets a limited-access token, not your credentials.

The key idea is *delegated, scoped access*. You decide exactly what the app may do (read your contacts, post on your behalf, see your profile), and you can revoke that permission later from the service's own settings. The app never sees your password, so even if the app gets hacked, your main account stays safe.

Think of it like a hotel valet key. You hand the valet a special key that can start the car and drive it short distances, but it can't open the trunk or glovebox. You keep your real key. OAuth is that valet key for your online accounts.

> [!tip] Why it matters
> - It powers the familiar "Log in with Google / GitHub / Apple" buttons you see everywhere.
> - It lets third-party apps connect to services (calendar, photos, payments) safely, with permissions you control.
> - Because passwords are never shared, a breach in one app doesn't expose your account elsewhere.

## Example
You click "Sign in with Google" on a new app. Google asks you to confirm sharing your name and email. You approve, Google sends the app a token, and you're logged in — the app never learned your Google password and can only see what you allowed.

## Diagram
```mermaid
sequenceDiagram
    participant U as User
    participant A as App
    participant G as Google
    U->>A: Click Sign in with Google
    A->>G: Redirect to consent screen
    G->>U: Ask to share name and email
    U->>G: Approve scopes
    G-->>A: Return access token
    A->>G: Call API with token
```

> [!warning] Common pitfalls
> - Confusing OAuth (which handles *delegated authorization*) with full [[Authentication vs authorization|authentication]] — on its own it doesn't verify identity; layers like OpenID Connect add that.
> - Requesting more permission "scopes" than the app actually needs, which users (rightly) distrust.
> - Forgetting that tokens can expire or be revoked, so the app must handle re-authorization gracefully.
> - Assuming "Sign in with Google" stores a password somewhere — it doesn't; that's the whole point.

## Review
What is the key idea behind OAuth?::Delegated, scoped access — you grant an app a limited-access token to act on your behalf without ever sharing your password. #flashcard
Why does an app being hacked not expose your main account when you used OAuth?::The app never received your password, only a limited token you can revoke, so your credentials stay safe. #flashcard
On its own, does OAuth verify identity, and what adds that?::No — OAuth handles delegated authorization; layers like OpenID Connect add identity verification. #flashcard

> [!info]- Learn more
> - [What is OAuth 2.0? - Auth0](https://auth0.com/intro-to-iam/what-is-oauth-2)
> - [What is OAuth 2.0? Delegated Authorization Explained - Duende](https://duendesoftware.com/learn/oauth-2-0-explained)

## Related concepts
- [[Authentication vs authorization]] — Authentication proves who you are; authorization decides what you're allowed to do.
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*