---
title: "Public key infrastructure"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: advanced
---

# Public key infrastructure

> [!abstract] In a nutshell
> The system of certificate authorities and keys that lets us trust who we're talking to online.

## What it is
Public key infrastructure (PKI) is the whole supporting system that makes [[Asymmetric encryption]] trustworthy in the real world. Anyone can generate a public key, but how do you know a public key really belongs to your bank and not an impostor? PKI answers that with digital certificates and trusted issuers called Certificate Authorities (CAs).

A CA is a trusted third party that verifies an organization's identity and then issues a signed digital certificate binding that identity to its public key. Your browser comes preloaded with a list of CAs it trusts. When you visit a secure site, the site presents its certificate, your browser checks the CA's signature, and if it all lines up, you can trust the connection. PKI also covers creating, distributing, renewing, and revoking these certificates.

Think of a passport system. You could claim to be anyone, but a passport issued by a trusted government, with its official stamp, vouches for your identity. Border control trusts the passport because they trust the government that issued it. A CA is that government, a certificate is the passport, and your browser is the border agent checking the stamp.

> [!tip] Why it matters
> - It is what makes the padlock in your browser and [[HTTPS]] actually meaningful.
> - Prevents impostors from posing as legitimate websites or services.
> - Provides a scalable way to establish trust between parties who have never met.
> - Underpins secure email, code signing, and document signatures, not just web traffic.

## Example
```
1. A website generates a key pair and asks a CA for a certificate.
2. The CA verifies the website owns its domain.
3. The CA issues a certificate signed with the CA's private key.
4. Your browser visits the site and receives the certificate.
5. Browser checks the CA's signature against its trusted CA list.
   -> Signature valid + CA trusted = secure connection (padlock shown)
```
If the signature fails or the CA is unknown, your browser warns you not to trust the site.

## Diagram
```mermaid
flowchart TD
    W[Website] -->|requests certificate| CA[Certificate Authority]
    CA -->|verifies identity, issues signed cert| W
    W -->|presents certificate| B[Browser]
    B -->|checks signature against trusted CA list| T{Trusted?}
    T -->|yes| S[Secure connection]
    T -->|no| E[Warning shown]
```

> [!warning] Common pitfalls
> - Treating a valid certificate as proof a site is safe; it proves identity and encryption, not good intentions.
> - Letting certificates expire, which breaks HTTPS and shows scary browser warnings.
> - Trusting self-signed certificates in production, since no recognized CA vouches for them.
> - Forgetting about revocation; a stolen or misissued certificate must be revoked, not just left to expire.

## Review
- What does PKI provide?::A trusted system of certificate authorities and certificates that binds public keys to verified identities. #flashcard
- What is a Certificate Authority (CA)?::A trusted third party that verifies identities and issues signed digital certificates. #flashcard
- How does your browser decide to trust a website's certificate?::It checks the certificate's signature against its built-in list of trusted CAs. #flashcard

## Related concepts
- [[Asymmetric encryption]] — the key-pair math PKI builds trust around
- [[Symmetric encryption]] — used for bulk data once PKI establishes trust
- [[HTTPS]] — the everyday use of PKI in web browsing
- [[Hashing]] — used inside certificates and digital signatures
- [[Authentication]] — proving identity, which PKI enables at scale

> [!info]- Learn more
> - [Public key infrastructure - Wikipedia](https://en.wikipedia.org/wiki/Public_key_infrastructure)
> - [What Is Public Key Infrastructure (PKI)? - Okta](https://www.okta.com/identity-101/public-key-infrastructure/)
> - [What is PKI - DigiCert](https://www.digicert.com/what-is-pki)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
