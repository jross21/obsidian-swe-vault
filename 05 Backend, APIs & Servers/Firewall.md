---
title: "Firewall"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# Firewall

> [!abstract] In a nutshell
> A filter that allows or blocks network traffic based on rules, guarding a system's perimeter.

## What it is
A firewall is a gatekeeper that sits between a trusted network (like your company's computers) and an untrusted one (like the open internet). Every piece of data trying to enter or leave has to pass through it first, and the firewall checks each one against a list of rules to decide: let it through, or block it.

The rules are usually based on things like *where the traffic is coming from*, *where it's going*, which *port* (channel) it's using, and which *protocol* it speaks. The firewall reads its rules top to bottom and applies the first one that matches. If nothing matches, a good firewall defaults to "deny" — better to block something unexpected than to wave it through.

Picture the bouncer at a club with a clipboard. They check each person against the guest list and the dress code. On the list and dressed right? Come in. Not on the list? Turned away. The firewall does the same for network packets instead of people.

> [!tip] Why it matters
> - Blocks unauthorized access and known-malicious traffic before it ever reaches your servers.
> - Lets you expose only the services you mean to (e.g., a website on port 443) while hiding everything else.
> - Limits the "attack surface," so even if one machine is vulnerable, attackers can't easily reach it.
> - Many firewalls log suspicious activity, giving you a record for investigating incidents.

## Example
A simple set of firewall rules for a web server might read:
```
ALLOW  inbound  tcp  port 443  (HTTPS web traffic)
ALLOW  inbound  tcp  port 22   from office IP only  (admin SSH)
DENY   inbound  all                      (block everything else)
```
This lets the public reach the website, lets only the office log in for maintenance, and quietly rejects all other connection attempts.

## Diagram
```mermaid
flowchart LR
    Internet[Incoming Traffic] --> FW{Firewall Rules}
    FW -->|Matches allow rule| Server[Internal Server]
    FW -->|No match or deny rule| Blocked[Blocked / Dropped]
```

> [!warning] Common pitfalls
> - Putting an overly broad ALLOW rule near the top, which can accidentally permit traffic you meant to block.
> - Forgetting that rule order matters: the first match wins, so specific rules belong above general ones.
> - Treating a firewall as your only defense; it's one layer, not a substitute for patching and the [[Principle of least privilege]].
> - Leaving ports open "just in case," widening the attack surface for no real benefit.

## Review
How does a firewall decide whether to allow or block traffic?::It checks each packet against an ordered list of rules and applies the first matching rule's action. #flashcard
Why does rule order matter in a firewall?::Firewalls process rules top to bottom and act on the first match, so a broad rule above a specific one can override it. #flashcard
What is a sensible default policy for traffic that matches no rule?::Deny it, so anything unexpected is blocked rather than allowed. #flashcard

## Connections
prerequisite:: [[Port]], [[IP address]]

## Related concepts
- [[Principle of least privilege]] — the same "only what's needed" idea applied to access.
- [[Port]] — the numbered channels firewall rules often target.
- [[TLS]] — encrypts traffic that the firewall decides to let through.
- [[IP address]] — the source and destination identifiers firewalls filter on.
- [[Reverse proxy]] — another gatekeeper that sits in front of servers.

> [!info]- Learn more
> - [What Is a Firewall? | Cisco](https://www.cisco.com/site/us/en/learn/topics/security/what-is-a-firewall.html)
> - [Introduction of Firewall in Computer Network | GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/introduction-of-firewall-in-computer-network/)
> - [Firewall (computing) | Wikipedia](https://en.wikipedia.org/wiki/Firewall_(computing))

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
