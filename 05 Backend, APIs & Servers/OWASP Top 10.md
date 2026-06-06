---
title: "OWASP Top 10"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# OWASP Top 10

> [!abstract] In a nutshell
> A widely used list of the ten most critical web application security risks.

## What it is
The OWASP Top 10 is a regularly updated list of the ten most serious security risks facing web applications. OWASP stands for the Open Worldwide Application Security Project, a nonprofit community that studies real-world breaches and vulnerabilities, then ranks the most common and damaging ones. It's published roughly every few years and is one of the most cited security references in the industry.

It isn't a checklist of specific bugs so much as a list of *categories* of weakness, like "Broken Access Control" or "Injection." Each category groups together many related mistakes that developers keep making, along with guidance on how to spot and prevent them.

Think of it like a "most common causes of house break-ins" list that a neighborhood watch publishes: unlocked back doors, open windows, spare keys under the mat. It doesn't describe every possible burglary, but if you fix the top ten, you've closed the doors attackers walk through most often.

> [!tip] Why it matters
> - It gives teams a prioritized starting point: fix these first for the biggest security wins.
> - It's a common language: saying "we found an A03 Injection issue" is instantly understood.
> - It guides code reviews, training, and security testing across the whole industry.
> - Many compliance standards and security tools map directly to the Top 10.

## Example
A condensed look at the 2021 edition (the categories most people still reference):

```text
A01  Broken Access Control          (users reaching data they shouldn't)
A02  Cryptographic Failures         (weak or missing encryption)
A03  Injection                      (e.g. SQL injection, XSS)
A04  Insecure Design                (flaws baked into the design)
A05  Security Misconfiguration      (default passwords, open settings)
A06  Vulnerable & Outdated Components
A07  Identification & Authentication Failures
A08  Software & Data Integrity Failures
A09  Security Logging & Monitoring Failures
A10  Server-Side Request Forgery (SSRF)
```

The number prefix (A01...A10) is the rank, with A01 the most critical.

## Diagram
```mermaid
flowchart TD
    Start[Building a web app] --> Check{Reviewed against OWASP Top 10?}
    Check -->|No| Risk[Likely exposed to common attacks]
    Check -->|Yes| Fix[Fix broken access control, injection, misconfig...]
    Fix --> Safer[Most common attack paths closed]
```

> [!warning] Common pitfalls
> - Treating it as a complete security guarantee; it covers the *most common* risks, not every risk.
> - Memorizing the list without understanding the underlying mistakes, so the same bugs reappear in new forms.
> - Ignoring that the list changes between editions; check whether you're citing 2021 or a newer version.
> - Assuming a security scanner that "checks the Top 10" replaces secure design and code review.

## Review
What does the OWASP Top 10 list?::The ten most critical categories of web application security risks. #flashcard
What kind of risk usually ranks number one in recent editions?::Broken Access Control, where users reach data or actions they shouldn't. #flashcard
Is fixing the OWASP Top 10 enough to be fully secure?::No, it covers the most common risks but not every possible vulnerability. #flashcard

## Related concepts
- [[SQL injection]] — a classic example under the Injection category
- [[Cross-site scripting]] — another Injection-related web attack
- [[Content Security Policy]] — a defense against several Top 10 risks
- [[Authentication]] — weak auth is its own Top 10 category
- [[RBAC]] — a control that helps prevent Broken Access Control

> [!info]- Learn more
> - [OWASP Top Ten — OWASP Foundation](https://owasp.org/www-project-top-ten/)
> - [OWASP Top 10:2021](https://owasp.org/Top10/2021/)
> - [What is OWASP? What Are The OWASP Top 10? — Cloudflare](https://www.cloudflare.com/learning/security/threats/owasp-top-10/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
