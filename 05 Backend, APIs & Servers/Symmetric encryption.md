---
title: "Symmetric encryption"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Symmetric encryption

> [!abstract] In a nutshell
> Encryption that uses the same secret key to both lock and unlock data; fast but key sharing is hard.

## What it is
Symmetric encryption is the simplest kind of encryption: one secret key both scrambles (encrypts) and unscrambles (decrypts) the data. If you have the key, you can lock and unlock; if you don't, the data looks like meaningless gibberish. The most famous symmetric algorithm is AES, the standard used by governments and apps worldwide.

It is extremely fast and efficient, which makes it ideal for encrypting large amounts of data like full disks, databases, or video streams. The catch is the key itself: both the sender and receiver must have the exact same secret, and getting that secret to the other person safely is the hard part.

Think of a physical lockbox with one key. You lock your message inside and ship the box to a friend. The problem is your friend needs an identical copy of that key to open it, and if you mail the key in a separate envelope, anyone who intercepts it can open the box too. That key-delivery problem is the central challenge of symmetric encryption.

> [!tip] Why it matters
> - Very fast, so it is used to encrypt the bulk of real-world data (files, disks, network traffic).
> - The workhorse inside [[HTTPS]], VPNs, and messaging apps once a secure key is established.
> - Simple to understand and implement compared to its counterpart.
> - Its weakness, safely sharing the key, is exactly the problem [[Asymmetric encryption]] solves.

## Example
```python
from cryptography.fernet import Fernet

key = Fernet.generate_key()       # the shared secret
cipher = Fernet(key)

secret = cipher.encrypt(b"meet at noon")   # lock with the key
print(cipher.decrypt(secret))              # unlock with the SAME key
# b'meet at noon'
```
The same `key` is used for both `encrypt` and `decrypt`; lose it or leak it and the security is gone.

## Diagram
```mermaid
flowchart LR
    P[Plaintext] -->|encrypt with key| C[Ciphertext]
    C -->|decrypt with same key| P2[Plaintext]
    K[Shared secret key] -.-> C
    K -.-> P2
```

> [!warning] Common pitfalls
> - The key-distribution problem: safely getting the shared key to the other party is genuinely hard.
> - Reusing the same key everywhere; if one copy leaks, every message protected by it is exposed.
> - Storing keys in plain text in code or config files, defeating the encryption entirely.
> - Assuming speed means weakness; AES is fast and very strong when keys are managed well.

## Review
- What defines symmetric encryption?::The same secret key is used for both encryption and decryption. #flashcard
- What is the main drawback of symmetric encryption?::Securely sharing the secret key with the other party. #flashcard
- Name a widely used symmetric algorithm.::AES (Advanced Encryption Standard). #flashcard

## Related concepts
- [[Asymmetric encryption]] — solves the key-sharing problem with key pairs
- [[Public key infrastructure]] — manages the trust around keys and certificates
- [[HTTPS]] — uses symmetric encryption for the bulk of its data
- [[Hashing]] — one-way scrambling, contrasted with reversible encryption
- [[VPN]] — encrypts tunnel traffic with symmetric ciphers

> [!info]- Learn more
> - [Symmetric-key algorithm - Wikipedia](https://en.wikipedia.org/wiki/Symmetric-key_algorithm)
> - [What Is Symmetric Encryption? - IBM](https://www.ibm.com/think/topics/symmetric-encryption)
> - [Advanced Encryption Standard - Wikipedia](https://en.wikipedia.org/wiki/Advanced_Encryption_Standard)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
