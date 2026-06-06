---
title: "CSRF"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# CSRF

> [!abstract] In a nutshell
> An attack that tricks a logged-in user's browser into making an unwanted request to a site they trust.

## What it is
CSRF stands for Cross-Site Request Forgery. It exploits a simple fact: once you're logged into a site, your browser automatically attaches your session cookie to every request it sends there. An attacker abuses this by tricking your browser into firing off a request you never intended, while you're still logged in. The site sees a valid request with your valid cookie and happily carries it out.

The attacker doesn't need to steal your password or read your data. They just need to get your already-authenticated browser to perform an action, like transferring money or changing your email, by luring you to a malicious page that quietly submits the request on your behalf. The main defense is a CSRF token: a secret, unpredictable value the real site embeds in its forms, which an attacker on another site cannot know or guess.

Think of it like someone slipping a pre-filled withdrawal slip into your hand while you're standing at the bank teller. The teller already knows you, so they process it without question, even though you didn't mean to make that withdrawal. The CSRF token is like a secret stamp on the genuine slip that forgeries can't reproduce.

> [!tip] Why it matters
> - **It rides on real sessions** — the attacker uses your own logged-in browser against you.
> - **No data theft needed** — it forces actions, like changing settings or moving money.
> - **It's preventable** — CSRF tokens and `SameSite` cookies close most of the gap.
> - **Common enough to matter** — long featured in web security guidance like OWASP.

## Example
A malicious page can hide a request that your browser sends with your cookies:

```html
<!-- On the attacker's site; auto-submits when you visit -->
<form action="https://bank.com/transfer" method="POST">
  <input type="hidden" name="to" value="attacker">
  <input type="hidden" name="amount" value="1000">
</form>
<script>document.forms[0].submit()</script>
```

Because your browser includes your `bank.com` session cookie, the bank may process the transfer unless it requires a secret CSRF token the attacker can't supply.

## Diagram
```mermaid
sequenceDiagram
    participant Victim
    participant Evil as Attacker page
    participant Bank
    Victim->>Evil: visits malicious page while logged into bank
    Evil->>Bank: hidden request submitted by victim browser
    Note over Bank: cookie attached automatically
    Bank-->>Victim: action performed unless CSRF token required
```

> [!warning] Common pitfalls
> - Assuming a login alone protects you; the session cookie is exactly what CSRF abuses.
> - Forgetting that GET requests with side effects (like a "delete" link) are vulnerable too.
> - Relying only on checking the referer header, which can be missing or spoofed in some cases.
> - Confusing CSRF with [[Cross-site scripting (XSS)]]; XSS runs scripts on your page, CSRF forges requests to it.

## Review
What does a CSRF attack abuse?::The browser automatically sending your session cookie with requests to a trusted site. #flashcard
What is the main defense against CSRF?::A secret, unpredictable CSRF token the attacker cannot know or guess. #flashcard
How does CSRF differ from XSS?::CSRF forges unwanted requests using your session; XSS injects malicious scripts into a page. #flashcard

## Related concepts
- [[Cross-site scripting (XSS)]] — a different attack that can also defeat CSRF defenses.
- [[SQL injection]] — another common web vulnerability, aimed at the database.
- [[Authentication]] — the logged-in session that CSRF rides on.
- [[HTTP]] — cookies and requests are the mechanism CSRF exploits.
- [[CORS]] — related browser rules, though it does not by itself stop CSRF.

> [!info]- Learn more
> - [Cross-Site Request Forgery Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)
> - [Cross-Site Request Forgery (CSRF) (OWASP Foundation)](https://owasp.org/www-community/attacks/csrf)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
