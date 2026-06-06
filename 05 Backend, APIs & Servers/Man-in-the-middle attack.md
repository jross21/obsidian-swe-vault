---
title: "Man-in-the-middle attack"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Man-in-the-middle attack

> [!abstract] In a nutshell
> An attack where someone secretly intercepts and possibly alters traffic between two parties.

## What it is
A man-in-the-middle (MITM) attack is when an attacker quietly positions themselves between two parties who think they're talking directly to each other. The attacker can read everything passing through, and sometimes change it, while both sides remain unaware anything is wrong.

It usually happens in two stages. First, *interception*: the attacker gets into the communication path, often on an untrusted network like public Wi-Fi, or by tricking devices into routing traffic through them. Second, *eavesdropping or tampering*: the attacker captures passwords, credit card numbers, or messages, and may even alter data before passing it along.

Imagine you mail a love letter, but the postman secretly opens every envelope, reads it, maybe edits a line, then reseals and delivers it. You and your sweetheart think you're having a private conversation, but the postman knows everything and can subtly change what each of you "said." That postman is the man in the middle.

> [!tip] Why it matters
> - It can steal credentials, session tokens, and financial data without either party noticing.
> - It thrives on unencrypted connections and untrusted networks, which are everywhere.
> - It can silently alter transactions, like changing a bank account number mid-transfer.
> - Understanding it explains *why* encryption and certificates exist in the first place.

## Example
A classic scenario on open Wi-Fi:

```text
You  ->  [ Attacker's fake hotspot ]  ->  Real website
         reads your password,
         then forwards your request
```

You believe you connected straight to the site, but every byte passed through the attacker's equipment first.

## Diagram
```mermaid
sequenceDiagram
    participant You
    participant Attacker
    participant Bank
    You->>Attacker: Login details (thinks it's the bank)
    Attacker->>Bank: Forwards login (pretends to be you)
    Bank->>Attacker: Account data
    Attacker->>You: Forwards data (you suspect nothing)
    Note over Attacker: Reads and can alter everything
```

> [!warning] Common pitfalls
> - Assuming a password alone protects you; if the channel is intercepted, the password is captured too.
> - Trusting any open Wi-Fi network, where "evil twin" hotspots are a common MITM trick.
> - Ignoring browser certificate warnings, which often signal an interception attempt.
> - Believing encryption alone is enough; identity must also be verified, which is why [[Digital certificate]]s matter.

## Review
What is a man-in-the-middle attack?::An attack where someone secretly intercepts, and possibly alters, traffic between two parties. #flashcard
What two stages does a MITM attack usually involve?::Interception (getting into the communication path) and eavesdropping or tampering with the data. #flashcard
What is the main defense against MITM attacks?::Strong encryption plus verified identity, as provided by TLS and digital certificates. #flashcard

## Related concepts
- [[TLS]] — encrypts traffic so it can't be read in transit
- [[Digital certificate]] — verifies you're talking to the real server
- [[mTLS]] — both sides prove identity, making MITM nearly impossible
- [[HTTPS]] — secure web traffic that defends against MITM
- [[Encryption]] — scrambles data so intercepted traffic is useless

> [!info]- Learn more
> - [What is a Man-in-the-Middle Attack? — Veracode](https://www.veracode.com/security/man-middle-attack/)
> - [What Is a Man-in-the-Middle (MITM) Attack? — Zscaler](https://www.zscaler.com/zpedia/what-is-a-man-in-the-middle-attack)
> - [What is a Man-in-the-Middle (MITM) Attack? — Wiz](https://www.wiz.io/academy/detection-and-response/man-in-the-middle-attack)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
