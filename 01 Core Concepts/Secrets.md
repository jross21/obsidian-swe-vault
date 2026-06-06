---
title: "Secrets"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept", "topic/security"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Secrets

> [!abstract] In a nutshell
> Secrets are the sensitive credentials a program needs to access protected resources — like passwords, API keys, and tokens — that must be stored and shared carefully.

## What it is
A secret is anything that unlocks access to something protected. The classic example is a password, but software has many kinds: API keys (passwords for machines talking to other machines), database credentials, encryption keys, TLS certificates, and authentication tokens. If someone gets your secret, they can act as you.

Because secrets are so powerful, where and how you store them matters enormously. Writing a secret in plain text in your source code or a public config file is dangerous: anyone who can read that file gains the access the secret grants. The practice of storing, sharing, rotating, and monitoring secrets safely is called secrets management, and there are dedicated tools for it like HashiCorp Vault, AWS Secrets Manager, and Azure Key Vault.

Think of secrets like the keys to your house and car. You do not tape them to your front door or hand copies to strangers — you keep them in your pocket, change the locks if a key is lost, and only lend one out when you must. Secrets management is the same discipline applied to software credentials.

> [!tip] Why it matters
> - A single leaked API key can let an attacker move through a whole cloud environment.
> - "Secret sprawl" — secrets scattered across code, configs, and chat logs — is a top cause of breaches.
> - Proper handling lets you rotate (replace) secrets quickly when one is exposed, shrinking the damage window.

## Example
```bash
# BAD: secret hardcoded in source — anyone reading the file sees it
api_key = "sk_live_8f3kd92ksjf02ksd"

# BETTER: read the secret from an environment variable at runtime
import os
api_key = os.environ["STRIPE_API_KEY"]
```
The second version keeps the actual key out of the codebase; it lives in the environment or a secrets manager instead.

## Diagram
```mermaid
flowchart LR
    A[App needs access] --> B[Request secret from vault]
    B --> C[Secrets manager returns secret]
    C --> D[App uses it to access resource]
    B -.->|never committed to code| E[Source code stays clean]
```

> [!warning] Common pitfalls
> - Committing secrets to a Git repository — once pushed, they live in history even after deletion.
> - Storing secrets in plaintext config files instead of a dedicated secrets manager.
> - Never rotating secrets, so an old leak stays exploitable for years.
> - Confusing [[Base64]] encoding with protection — Base64 hides nothing.

## Review
What is a secret in software?::A sensitive credential like a password, API key, or token that unlocks protected access. #flashcard
Why is committing secrets to Git dangerous?::They remain in the repository history even after you delete them. #flashcard
What does rotating a secret mean?::Replacing it with a new value, which limits the damage if the old one leaked. #flashcard

## Related concepts
- [[Config]] — secrets are sensitive config that needs extra protection.
- Environment Variables — a common way to pass secrets to a program.
- [[Encryption]] — used to protect secrets at rest and in transit.
- [[Authentication]] — the process secrets often unlock.

> [!info]- Learn more
> - [Secrets Management - OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
> - [What is secrets management? | Cloudflare](https://www.cloudflare.com/learning/security/glossary/secrets-management/)
> - [What is Secrets Management? Best Practices & Tools | Wiz](https://www.wiz.io/academy/application-security/secrets-management)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
