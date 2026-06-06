---
title: "Multi-factor authentication"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Multi-factor authentication

> [!abstract] In a nutshell
> Requiring two or more kinds of proof (password plus a phone code, say) to verify identity.

## What it is
Multi-factor authentication (MFA) means proving who you are with more than one *type* of evidence before you're allowed in. A password alone is a single factor; add a one-time code from your phone and you now have two factors. The idea is that even if a criminal steals your password, they still can't get in without the second piece.

The factors come from three different categories: something you *know* (a password or PIN), something you *have* (your phone, a hardware key), and something you *are* (a fingerprint or face scan). Real MFA combines factors from *different* categories, because two passwords are still just "something you know."

Think of withdrawing cash from an ATM. You need the physical card (something you have) *and* the PIN (something you know). Neither alone works. A thief who finds your card can't use it without the PIN, and someone who learns your PIN can't use it without the card. That's MFA in everyday life.

> [!tip] Why it matters
> - It massively reduces account takeover: a stolen password alone is no longer enough.
> - It defends against phishing, leaked password databases, and brute-force guessing.
> - It's now a baseline expectation for banking, email, and workplace systems.
> - It protects users who reuse passwords across sites, a very common habit.

## Example
A typical login flow with MFA:

```text
Step 1: Enter username + password        (something you know)
Step 2: Enter 6-digit code from your app  (something you have)
        e.g. 482915, valid for 30 seconds
-> Both correct -> access granted
```

The codes change every 30 seconds, so an old or guessed code is useless.

## Diagram
```mermaid
flowchart TD
    Login[Enter password] --> Pass{Password correct?}
    Pass -->|No| Deny[Access denied]
    Pass -->|Yes| Second[Ask for phone code]
    Second --> Code{Code correct?}
    Code -->|No| Deny
    Code -->|Yes| Grant[Access granted]
```

> [!warning] Common pitfalls
> - Using two factors from the *same* category (two passwords) isn't true MFA.
> - SMS codes can be intercepted via SIM-swapping; app-based or hardware keys are stronger.
> - Treating MFA as optional for high-value accounts leaves an easy door open.
> - Losing your second factor with no backup codes can lock you out; always set up recovery options.

## Review
What is multi-factor authentication?::Verifying identity with two or more different kinds of proof, like a password plus a phone code. #flashcard
What are the three categories of authentication factors?::Something you know, something you have, and something you are. #flashcard
Why is MFA effective even if your password is stolen?::An attacker still needs the second factor, which they don't have. #flashcard

## Related concepts
- [[Authentication]] — the broader process of proving identity
- [[OAuth]] — often works alongside MFA in login flows
- Single sign-on — one login for many apps, frequently paired with MFA
- [[Man-in-the-middle attack]] — a threat MFA helps blunt
- [[RBAC]] — decides permissions once MFA has confirmed who you are

> [!info]- Learn more
> - [What is MFA? — AWS](https://aws.amazon.com/what-is/mfa/)
> - [Multi-factor authentication — Wikipedia](https://en.wikipedia.org/wiki/Multi-factor_authentication)
> - [What is Multi-Factor Authentication (MFA)? — OneLogin](https://www.onelogin.com/learn/what-is-mfa)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
