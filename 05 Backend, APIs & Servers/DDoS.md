---
title: "DDoS"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# DDoS

> [!abstract] In a nutshell
> A Distributed Denial of Service attack that floods a system with traffic from many machines to knock it offline.

## What it is
A DDoS, short for Distributed Denial of Service, is an attack that tries to make a website or service unavailable by overwhelming it with fake traffic. The "distributed" part is key: instead of one computer flooding the target, the attacker uses thousands or even millions of machines at once, so the volume is enormous and the source is hard to trace.

Those machines are usually ordinary computers, phones, or smart devices that have been secretly infected with malware. Together they form a *botnet*, a remote-controlled army the attacker commands to bombard a target all at the same time. The target, unable to handle the flood, slows to a crawl or crashes, locking out real users.

Picture a coffee shop that can serve ten customers at once. Now imagine ten thousand people crowd in, none of them actually buying coffee, just blocking the doorway and counter. Real customers can't get in. That deliberate, coordinated traffic jam is what a DDoS does to a server.

> [!tip] Why it matters
> - Downtime costs money, lost customers, and damaged reputation, sometimes within minutes.
> - It can be used as extortion ("pay us or we keep you offline") or as a distraction from another attack.
> - The distributed nature makes simple "block that one IP" defenses useless.
> - Even well-built systems need dedicated DDoS protection because the attack targets capacity, not bugs.

## Example
A simplified picture of the traffic difference:

```text
Normal traffic:   100 real users  -> server handles it fine
DDoS attack:    1,000,000 bots    -> server overwhelmed -> crashes
```

The requests may look legitimate one by one; it's the sheer coordinated volume that does the damage.

## Diagram
```mermaid
flowchart TD
    Attacker[Attacker] --> C1[Command]
    C1 --> B1[Infected device]
    C1 --> B2[Infected device]
    C1 --> B3[Infected device]
    B1 --> T[Target server]
    B2 --> T
    B3 --> T
    T --> Down[Overwhelmed and offline]
```

> [!warning] Common pitfalls
> - Confusing DoS and DDoS: a plain DoS uses one source; DDoS uses many, making it far harder to block.
> - Assuming a firewall alone stops it; volumetric DDoS needs upstream filtering or a scrubbing service.
> - Thinking only big sites are targets; small services are hit too, often as easy practice or for ransom.
> - Treating it as a code bug to patch; it exploits finite capacity, so mitigation is about absorbing or filtering traffic.

## Review
What does DDoS stand for?::Distributed Denial of Service. #flashcard
What is a botnet in a DDoS attack?::A network of infected devices the attacker controls to flood the target together. #flashcard
How does DDoS differ from a plain DoS attack?::DDoS floods the target from many distributed sources at once, while DoS uses a single source. #flashcard

## Related concepts
- Botnet — the army of infected machines that powers the flood
- [[Firewall]] — one defensive layer, though not enough alone for big DDoS
- [[Load balancer]] — distributes traffic and can help absorb spikes
- [[Rate limiting]] — caps requests per source to blunt some attacks
- [[CDN]] — content networks often provide DDoS scrubbing

> [!info]- Learn more
> - [What is a DDoS attack? — Cloudflare](https://www.cloudflare.com/learning/ddos/what-is-a-ddos-attack/)
> - [What is a Distributed Denial-of-Service (DDoS) attack? — IBM](https://www.ibm.com/think/topics/ddos)
> - [Denial-of-service attack — Wikipedia](https://en.wikipedia.org/wiki/Denial-of-service_attack)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
