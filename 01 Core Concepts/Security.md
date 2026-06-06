---
title: "Security"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept", "topic/security"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Security

> [!abstract] In a nutshell
> Protecting software, data, and systems from unauthorized access, damage, or disruption.

## What it is
Security in software means designing and building systems so that the right people can do the right things — and everyone else cannot. It covers keeping data private, keeping it correct and untampered, and keeping systems running and reachable for the people who depend on them.

A classic way to frame it is the **CIA triad**: **Confidentiality** (only authorized people can see the data), **Integrity** (data stays accurate and unaltered), and **Availability** (systems stay up and accessible when needed). Good security balances all three with practical controls like encryption, access management, backups, and monitoring.

Think of a bank. Confidentiality is the locked vault that hides your money from strangers. Integrity is the careful ledger that ensures your balance is never secretly changed. Availability is the ATM working when you need cash. A bank that nails one but fails another is not really secure.

> [!tip] Why it matters
> - **Trust:** users hand over personal and financial data expecting it to be safe.
> - **Legal and financial risk:** breaches bring fines, lawsuits, and reputation damage.
> - **Continuity:** attacks can take systems offline, halting a business.
> - Security is cheaper and stronger when built in from the start rather than bolted on later.

## Example
```text
Confidentiality -> encrypt passwords and traffic (HTTPS)
Integrity       -> hash and sign files to detect tampering
Availability    -> redundant servers and backups to survive failures
```
A login form that encrypts the connection, hashes stored passwords, and stays online under load addresses all three pillars.

## Diagram
```mermaid
flowchart TD
  S[Security] --> C[Confidentiality]
  S --> I[Integrity]
  S --> A[Availability]
  C --> C1[Encryption and access control]
  I --> I1[Hashing and audit trails]
  A --> A1[Redundancy and backups]
```

> [!warning] Common pitfalls
> - **Treating security as an afterthought:** adding it late is harder and leaves gaps.
> - **Trusting user input:** unvalidated input leads to attacks like [[SQL injection]].
> - **Rolling your own crypto:** custom encryption is almost always weaker than vetted libraries.
> - Focusing only on outside attackers while ignoring insider mistakes and misconfiguration.

## Review
What are the three pillars of the CIA triad?::Confidentiality, Integrity, and Availability. #flashcard
What does "integrity" mean in the CIA triad?::Ensuring data stays accurate and unaltered by unauthorized changes. #flashcard
Why should security be built in from the start?::It is cheaper and more effective than bolting protections on after a system is built. #flashcard

## Related concepts
- [[Encryption]] — scrambling data so only authorized parties can read it.
- [[Authentication]] — verifying who a user is.
- [[Authorization]] — deciding what an authenticated user may do.
- [[SQL injection]] — a common attack from trusting unvalidated input.
- [[Hashing]] — verifying data integrity and protecting stored passwords.

> [!info]- Learn more
> - [What is the CIA triad? (TechTarget)](https://www.techtarget.com/whatis/definition/Confidentiality-integrity-and-availability-CIA)
> - [What's The CIA Triad? (Splunk)](https://www.splunk.com/en_us/blog/learn/cia-triad-confidentiality-integrity-availability.html)
> - [Understanding the CIA Triad (GeeksforGeeks)](https://www.geeksforgeeks.org/computer-networks/the-cia-triad-in-cryptography/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
