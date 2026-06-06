---
title: "Digital certificate"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Digital certificate

> [!abstract] In a nutshell
> A signed document that binds a public key to an identity, proving a website is who it claims to be.

## What it is
A digital certificate is a small electronic file that says, in effect, "this public key belongs to this owner, and a trusted authority vouches for it." When your browser connects to a bank's website over HTTPS, the bank sends its certificate. The browser reads who issued it, who it's for, when it expires, and the public key inside, then checks the issuer's signature to make sure nothing was tampered with.

The most common format is called X.509. A certificate contains an identity (like a hostname or organization name), a public key, the name of the issuer, a validity period, and a digital signature. That signature comes from a Certificate authority (CA), an organization browsers already trust. If the signature checks out, your browser trusts the certificate too.

Think of it like a passport. You can't easily prove who you are to a stranger, but a government issues you a passport with your photo and details, and it stamps it so it can't be forged. Border agents trust the passport because they trust the government that issued it, not because they personally know you. A certificate is the website's passport, and the CA is the government.

> [!tip] Why it matters
> - It's the foundation of [[HTTPS]] and [[TLS]], the padlock in your browser address bar.
> - It stops imposters: without certificate checks, an attacker could pretend to be your bank.
> - It enables encryption: the public key inside lets the browser set up a private, encrypted channel.
> - Certificates expire and can be revoked, so trust can be withdrawn if a key is stolen.

## Example
A certificate, viewed in plain terms, looks like this:

```text
Subject:      CN = www.example.com
Issuer:       CN = DigiCert Global G2 TLS CA
Valid From:   2026-01-01
Valid To:     2027-01-01
Public Key:   30:82:01:0a:02:82:01:01:00:c4:... (RSA 2048-bit)
Signature:    a7:3f:9b:... (signed by the issuer)
```

The browser confirms the `Issuer` is a trusted CA, checks today's date falls inside the validity window, and verifies the signature before trusting the `Public Key`.

## Diagram
```mermaid
sequenceDiagram
    participant Browser
    participant Server
    participant CA as Certificate Authority
    Server->>Browser: Sends digital certificate
    Browser->>Browser: Read identity and public key
    Browser->>CA: Is this signature valid and trusted?
    CA-->>Browser: Yes, I signed it
    Browser->>Server: Trusted, begin encrypted session
```

> [!warning] Common pitfalls
> - An expired certificate triggers scary browser warnings even if the site is otherwise fine; renew before the validity date passes.
> - A self-signed certificate proves nothing to outsiders because no trusted CA vouches for it; browsers reject it by default.
> - A certificate proves identity, not safety; a phishing site can still get a valid certificate for its own domain.
> - Mismatched hostnames (certificate says `example.com` but you visited `www.example.com`) cause errors if not covered.

## Review
What does a digital certificate bind together?::A public key and an identity, vouched for by a trusted authority's signature. #flashcard
Why does your browser trust a website's certificate?::Because it was signed by a Certificate Authority the browser already trusts. #flashcard
What happens when a certificate expires?::The browser stops trusting it and shows a security warning until it's renewed. #flashcard

## Related concepts
- Certificate authority — the trusted organization that signs and issues certificates
- Public-key cryptography — the public/private key system certificates rely on
- [[TLS]] — the protocol that uses certificates to secure connections
- [[HTTPS]] — secure web traffic built on TLS and certificates
- [[mTLS]] — when both client and server present certificates to each other

> [!info]- Learn more
> - [X.509 — Wikipedia](https://en.wikipedia.org/wiki/X.509)
> - [What Is an X.509 Certificate? — SSL.com](https://www.ssl.com/faqs/what-is-an-x-509-certificate/)
> - [What is an X.509 certificate? — TechTarget](https://www.techtarget.com/searchsecurity/definition/X509-certificate)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
