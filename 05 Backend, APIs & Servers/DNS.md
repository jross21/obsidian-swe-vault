---
title: "DNS"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# DNS

> [!abstract] In a nutshell
> The internet's phone book: it translates human-friendly domain names into numeric IP addresses.

## What it is
DNS (Domain Name System) is the service that turns a name you can remember, like `example.com`, into the numeric [[IP address]] that computers actually use to find each other, like `93.184.216.34`. People are good at remembering words; machines need numbers. DNS bridges that gap.

Think of it like the contacts app on your phone. You tap "Mum," not her 11-digit phone number, your phone looks up the number behind the scenes and dials it. DNS does the same thing for websites: you type a name, and it quietly finds the matching address so your browser can connect.

The lookup hops through a small chain of servers: a resolver (usually run by your internet provider) asks a root server, which points to the right top-level server (like the one for `.com`), which points to the domain's authoritative server, which finally hands back the real address. All of this usually finishes in milliseconds, and results are cached so repeat visits are even faster.

> [!tip] Why it matters
> - Without DNS you would have to memorize raw IP addresses for every site you visit.
> - It lets a website change servers (and IP addresses) without changing its name.
> - It is a frequent cause of "the site is down" issues, so understanding it helps debugging.
> - DNS settings control email routing, subdomains, and which server a name points to.

## Example
A simple lookup from a terminal:
```bash
$ nslookup example.com
Name:   example.com
Address: 93.184.216.34
```
You asked for the name; DNS replied with the numeric address your computer needs to connect.

## Diagram
```mermaid
sequenceDiagram
    participant You as Your browser
    participant R as DNS resolver
    participant Root as Root server
    participant TLD as .com server
    participant Auth as Authoritative server
    You->>R: What is the IP for example.com?
    R->>Root: Where is .com?
    Root-->>R: Ask the .com server
    R->>TLD: Where is example.com?
    TLD-->>R: Ask its authoritative server
    R->>Auth: What is example.com?
    Auth-->>R: 93.184.216.34
    R-->>You: 93.184.216.34
```

> [!warning] Common pitfalls
> - Expecting DNS changes to take effect instantly; caching and TTL mean updates can take time to spread.
> - Confusing a DNS problem (name won't resolve) with a server being down (address resolves but won't respond).
> - Forgetting that DNS itself is usually unencrypted, so lookups can be seen unless you use DNS over HTTPS/TLS.
> - Assuming one name maps to one address; a name can point to many addresses for load balancing.

## Review
What does DNS translate?::Human-friendly domain names into numeric IP addresses. #flashcard
Why can a DNS change take a while to appear everywhere?::Results are cached with a time-to-live (TTL) before they refresh. #flashcard
Which server holds the definitive records for a domain?::The authoritative nameserver. #flashcard

## Connections
prerequisite:: [[IP address]], [[Port]]

## Related concepts
- [[IP address]] — the numeric address DNS resolves names into
- [[TCP/IP]] — the protocols that carry the connection DNS sets up
- [[HTTP]] — the protocol your browser uses after DNS finds the address
- [[Port]] — DNS typically runs on port 53
- [[Caching]] — how DNS speeds up repeat lookups

> [!info]- Learn more
> - [What is DNS? | Cloudflare Learning Center](https://www.cloudflare.com/learning/dns/what-is-dns/)
> - [Domain Name System (DNS) - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/domain-name-system-dns-in-application-layer/)
> - [Domain Name System - Wikipedia](https://en.wikipedia.org/wiki/Domain_Name_System)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
