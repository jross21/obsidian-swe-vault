---
title: "Principle of least privilege"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Principle of least privilege

> [!abstract] In a nutshell
> Giving each user or system only the minimum access it needs, and nothing more.

## What it is
The principle of least privilege (often shortened to PoLP) is a security rule of thumb: every person, program, or account should be able to do exactly what its job requires, and absolutely nothing extra. A marketing intern doesn't need access to the payroll database, and a backup script doesn't need permission to install new software.

The point is to limit the blast radius when something goes wrong. If an attacker steals a low-privilege account or a service gets hacked, they can only reach the small set of things that account was allowed to touch. Over-granting access is like handing every employee a master key to the whole building "just to be safe" — convenient until one key gets lost.

A cleaner analogy: a hotel gives a guest a key card that opens their own room and the gym, but not other guests' rooms or the manager's office. The guest gets everything they need for their stay and nothing more. Least privilege applies that same logic to software systems.

> [!tip] Why it matters
> - Shrinks the damage from stolen credentials, phishing, or compromised services.
> - Reduces accidental mistakes, since people can't break or delete things they can't reach.
> - Makes audits and compliance easier because access maps cleanly to actual needs.
> - Slows attackers down: even after a breach, they have to fight for each new permission.

## Example
On a Linux web server, the website's files are owned by an admin, but the web server process runs as a limited user that can only *read* the site files:
```
# The web server runs as user "www-data", which can read pages but
# cannot install software, edit system files, or access other users' data.
chown -R www-data:www-data /var/www/html
chmod -R 555 /var/www/html   # read + execute only, no write
```
If the web server is ever exploited, the attacker is stuck inside that tiny, read-only sandbox.

## Diagram
```mermaid
flowchart TD
    User[User or Service] --> Need{What does it need?}
    Need -->|Read website files| GrantRead[Grant read access only]
    Need -->|Nothing else| DenyRest[Deny all other access]
    GrantRead --> Result[Limited blast radius if compromised]
    DenyRest --> Result
```

> [!warning] Common pitfalls
> - Granting broad "admin" or "root" access for convenience, then never scaling it back.
> - "Privilege creep": permissions pile up over time as people change roles but old access is never removed.
> - Forgetting that service accounts and API tokens need least privilege too, not just human users.
> - Confusing least privilege with no access; the goal is *minimum needed*, not zero.

## Review
What does the principle of least privilege say about access?::Each user or system should get only the minimum permissions needed to do its job, and nothing more. #flashcard
Why does least privilege reduce the impact of a breach?::A compromised account can only reach the small set of resources it was allowed, limiting the damage. #flashcard
What is "privilege creep"?::The gradual buildup of unnecessary permissions as people change roles but old access is never revoked. #flashcard

## Related concepts
- [[Firewall]] — applies the same "only what's needed" idea to network traffic.
- [[Authentication]] — confirms who someone is before privileges are checked.
- [[Authorization]] — decides what an authenticated user is allowed to do.
- Role-based access control — a common way to assign least-privilege permissions.
- [[Salting]] — another defense-in-depth practice for protecting accounts.

> [!info]- Learn more
> - [Principle of least privilege | Wikipedia](https://en.wikipedia.org/wiki/Principle_of_least_privilege)
> - [Principle of Least Privilege Explained | StrongDM](https://www.strongdm.com/blog/principle-of-least-privilege)
> - [Increase application security with least privilege | Microsoft Learn](https://learn.microsoft.com/en-us/entra/identity-platform/secure-least-privileged-access)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
