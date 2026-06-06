---
title: "Salting"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Salting

> [!abstract] In a nutshell
> Adding random data to a password before hashing it so identical passwords don't produce identical hashes.

## What it is
When an app stores your password, it doesn't keep the actual text — it keeps a *hash*, a scrambled fingerprint produced by a one-way function. The problem is that the same password always hashes to the same fingerprint. So if two users both pick "password123", their stored hashes look identical, and attackers can use giant precomputed lookup tables ("rainbow tables") to reverse common hashes in seconds.

Salting fixes this. Before hashing, the system tacks on a unique chunk of random data — the *salt* — to each password. Now "password123" plus one user's salt produces a totally different hash than "password123" plus another user's salt. The salt is stored alongside the hash (it doesn't need to be secret), but because every salt is different, attackers can't reuse precomputed tables and must crack each password one by one.

Think of two people baking the same cookie recipe, but each adds a different secret spice. The cookies come out looking and tasting unique even though the base recipe was identical. The spice is the salt.

> [!tip] Why it matters
> - Defeats rainbow-table attacks, since precomputed hash lists no longer match salted hashes.
> - Hides the fact that two users share the same password, even after a database leak.
> - Forces attackers to crack each account individually instead of all at once, massively slowing them down.
> - Pairs with slow [[Hashing]] algorithms (like bcrypt or Argon2) for strong, layered protection.

## Example
```python
import bcrypt

password = b"password123"
salt = bcrypt.gensalt()          # unique random salt per user
hashed = bcrypt.hashpw(password, salt)

# Two users with the SAME password get DIFFERENT stored hashes,
# because each got a different random salt.
print(hashed)  # e.g. $2b$12$Xq.../9k...  (salt is embedded in the result)
```
The salt is baked into the stored value, so login can re-apply it to verify the password later.

## Diagram
```mermaid
flowchart LR
    P1[password123 + Salt A] --> H[Hash function] --> R1[Hash A1b2c3]
    P2[password123 + Salt B] --> H --> R2[Hash Z9y8x7]
    note[Same password, different hashes]
```

> [!warning] Common pitfalls
> - Reusing the same salt for every user, which brings back the rainbow-table weakness.
> - Using a fast hash like plain SHA-256, which lets attackers try billions of guesses per second even with salting.
> - Confusing salting with encryption; hashing is one-way and not meant to be reversed.
> - Thinking the salt must be kept secret; it's fine to store it openly as long as it's unique and random.

## Review
What problem does salting solve?::It stops identical passwords from producing identical hashes, defeating precomputed rainbow-table attacks. #flashcard
Does the salt need to be kept secret?::No, the salt can be stored openly; its security value comes from being unique and random per user. #flashcard
Why pair salting with a slow hashing algorithm?::A slow hash makes each guess expensive, so even after a leak attackers can't brute-force passwords quickly. #flashcard

## Related concepts
- [[Hashing]] — the one-way fingerprinting that salting strengthens.
- [[Authentication]] — the login process that relies on salted hashes.
- [[Encryption]] — a reversible scrambling, unlike one-way hashing.
- [[Principle of least privilege]] — another defense-in-depth security practice.
- [[TLS]] — protects passwords while they travel, before they're salted and hashed.

> [!info]- Learn more
> - [What are Salted Passwords and Password Hashing? | Okta](https://www.okta.com/blog/identity-security/what-are-salted-passwords-and-password-hashing/)
> - [What does password salting do? | TechTarget](https://www.techtarget.com/searchsecurity/definition/salt)
> - [Salted passwords and password hashing explained | NordVPN](https://nordvpn.com/blog/what-are-salted-passwords-and-password-hashing/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
