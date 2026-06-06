---
title: "Content Security Policy"
aliases: []
tags: ["backend/security", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Content Security Policy

> [!abstract] In a nutshell
> A browser security header that limits which scripts and resources a page may load, blocking many XSS attacks.

## What it is
A Content Security Policy (CSP) is a set of rules a website hands to the browser saying, "only load scripts, images, and styles from these specific places, and refuse everything else." It's delivered as an HTTP response header, and the browser enforces it for you, automatically blocking anything not on the approved list.

Its main job is to defend against [[Cross-site scripting]] (XSS), where an attacker sneaks malicious JavaScript onto your page. Even if a bad script makes it into the HTML, a strict CSP can stop the browser from running it, because the script didn't come from an approved source. CSP works on a "default deny" basis: nothing runs unless your policy explicitly allows it.

Think of it like a strict guest list at an event. The venue (the browser) only lets in people named on the list the host (your website) provided. A gatecrasher (injected script) who somehow slips into the building still can't get into the party, because their name isn't on the list.

> [!tip] Why it matters
> - It's a strong second line of defense against XSS, the most common web attack class.
> - It limits damage even if other defenses fail: injected code simply won't execute.
> - It can lock down where data is sent, reducing the chance of leaking information to attacker servers.
> - A "report-only" mode lets you test a policy and see violations before enforcing it.

## Example
A simple policy sent as a header:

```http
Content-Security-Policy: default-src 'self'; script-src 'self' https://cdn.example.com
```

This says: by default only load resources from this same site, and only run scripts from this site or from `cdn.example.com`. A script injected from `evil.com` is blocked and the browser logs a violation.

## Diagram
```mermaid
flowchart TD
    Page[Page tries to load a script] --> Check{Source allowed by CSP?}
    Check -->|Yes, from self or cdn| Run[Browser runs the script]
    Check -->|No, from evil.com| Block[Browser blocks it and logs a violation]
```

> [!warning] Common pitfalls
> - Using `'unsafe-inline'` to make inline scripts work defeats much of CSP's protection; prefer nonces or hashes.
> - A policy that's too loose (allowing any source) provides little real security.
> - A policy that's too strict can break legitimate scripts and styles; test in report-only mode first.
> - CSP is one layer, not a complete fix; you still need input sanitization and output encoding.

## Review
What is the main attack a Content Security Policy defends against?::Cross-site scripting (XSS), by blocking scripts from unapproved sources. #flashcard
How is a CSP delivered to the browser?::As an HTTP response header named Content-Security-Policy. #flashcard
Why is using 'unsafe-inline' discouraged in a CSP?::It allows inline scripts to run, which removes much of the XSS protection CSP provides. #flashcard

## Related concepts
- [[Cross-site scripting]] — the primary attack CSP mitigates
- HTTP headers — CSP is delivered as one of these
- [[OWASP Top 10]] — XSS appears in its injection category
- [[CORS]] — another browser policy controlling cross-origin requests
- [[XSS]] — shorthand for cross-site scripting

> [!info]- Learn more
> - [Content Security Policy (CSP) — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP)
> - [Content-Security-Policy header — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Content-Security-Policy)
> - [Mitigate XSS with a strict CSP — web.dev](https://web.dev/articles/strict-csp)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
