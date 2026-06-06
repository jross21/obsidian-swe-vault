---
title: "Asymmetric encryption"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: advanced
---

# Asymmetric encryption

> [!abstract] In a nutshell
> Encryption with a public key to lock and a private key to unlock, solving the key-sharing problem.

## What it is
Asymmetric encryption (also called public-key cryptography) uses a pair of mathematically linked keys instead of one shared secret. The public key can lock data and is safe to give to anyone; the private key unlocks it and is kept secret. What one key locks, only the other can unlock.

This neatly solves the biggest headache of [[Symmetric encryption]]: you no longer have to find a safe way to share a secret key. Anyone can grab your public key, encrypt a message for you, and only you, holding the matching private key, can read it. The same math also works in reverse to create digital signatures that prove who sent something. The best-known algorithm is RSA.

Imagine a mailbox with a slot. Anyone walking by can drop a letter in through the slot (the public key lets anyone lock something in), but only you have the key to open the mailbox and take letters out (the private key). You never had to hand anyone a secret in advance.

> [!tip] Why it matters
> - Removes the need to securely pre-share a secret key, the core weakness of symmetric encryption.
> - Powers the handshake in [[HTTPS]] that securely establishes a connection with a website.
> - Enables digital signatures, proving a message really came from a specific sender and was not altered.
> - It is slower than symmetric encryption, so it is usually used to exchange a fast symmetric key, then symmetric takes over.

## Example
```
Bob wants to receive secret messages:
  - Bob shares his PUBLIC key with the world.
  - Alice encrypts her message with Bob's PUBLIC key.
  - Only Bob's PRIVATE key can decrypt it.

Digital signature (reverse direction):
  - Bob signs with his PRIVATE key.
  - Anyone verifies with Bob's PUBLIC key, proving it came from Bob.
```
The two keys are a matched pair: one always undoes what the other does.

## Diagram
```mermaid
flowchart LR
    A[Alice's message] -->|encrypt with Bob's public key| C[Ciphertext]
    C -->|decrypt with Bob's private key| B[Bob reads message]
    PUB[Bob public key] -.shared openly.-> A
    PRIV[Bob private key] -.kept secret.-> B
```

> [!warning] Common pitfalls
> - Mixing up the keys; you encrypt with the recipient's public key, not your own.
> - Leaking the private key, which compromises everything; it must never be shared.
> - Using asymmetric encryption for large data; it is slow, so it is paired with symmetric encryption in practice.
> - Assuming a public key proves identity by itself; that trust comes from [[Public key infrastructure]] and certificates.

## Review
- How many keys does asymmetric encryption use and what are they?::Two: a public key to encrypt and a private key to decrypt. #flashcard
- What problem does asymmetric encryption solve?::The need to securely share a secret key beforehand. #flashcard
- Why is asymmetric encryption often combined with symmetric encryption?::Asymmetric is slow, so it securely exchanges a fast symmetric key for the bulk data. #flashcard

## Related concepts
- [[Symmetric encryption]] — the faster counterpart it complements
- [[Public key infrastructure]] — ties public keys to verified identities
- [[HTTPS]] — uses asymmetric encryption in its handshake
- [[Hashing]] — used together with keys to build digital signatures
- [[VPN]] — relies on key exchange to set up secure tunnels

> [!info]- Learn more
> - [Public-key cryptography - Wikipedia](https://en.wikipedia.org/wiki/Public-key_cryptography)
> - [What is Asymmetric Encryption? - IBM](https://www.ibm.com/think/topics/asymmetric-encryption)
> - [RSA Algorithm in Cryptography - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/rsa-algorithm-cryptography/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
