---
title: "NAT"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# NAT

> [!abstract] In a nutshell
> Network Address Translation: lets many devices share one public IP address by rewriting addresses.

## What it is
NAT stands for Network Address Translation. Most homes and offices have lots of devices (phones, laptops, smart TVs) but only one public [[IP address]] handed out by the internet provider. NAT is the trick that lets all those devices share that single public address.

It works inside your Router. When a device sends a request to the internet, the router swaps the device's private address for the router's public address and remembers who asked. When the reply comes back, the router looks up its notes and forwards the response to the right device.

Think of an apartment building with one street address. Mail from any apartment goes out stamped with the building's address. The front-desk receptionist keeps a logbook of who sent what, so when a reply arrives, they know exactly which apartment to deliver it to. NAT is that receptionist.

> [!tip] Why it matters
> - Lets many devices share one scarce public IPv4 address, easing the global IP shortage.
> - Hides internal devices from the outside world, adding a layer of security.
> - Is why your laptop's address (like 192.168.x.x) is invisible to websites you visit.
> - Can complicate peer-to-peer connections, video calls, and hosting servers from home.

## Example
```
Device sends:   src 192.168.1.10:5000  ->  dst 93.184.216.34:443

Router rewrites to:
                src 203.0.113.5:61000  ->  dst 93.184.216.34:443
(and logs: 61000 belongs to 192.168.1.10:5000)

Reply comes back to 203.0.113.5:61000
Router looks up the log and forwards to 192.168.1.10:5000
```
The port number (61000) is the key that tells the router which device the reply belongs to.

## Diagram
```mermaid
sequenceDiagram
    participant D as Device 192.168.1.10
    participant R as Router NAT
    participant S as Website
    D->>R: Request from 192.168.1.10
    R->>S: Request rewritten as public IP
    Note over R: Logs the mapping
    S->>R: Reply to public IP
    R->>D: Forwarded back to 192.168.1.10
```

> [!warning] Common pitfalls
> - Assuming NAT is a firewall; it hides addresses but is not a full security solution.
> - Trying to host a server from behind NAT without setting up port forwarding.
> - Confusing private addresses (which repeat across networks) with public ones (which are globally unique).
> - Forgetting that NAT keeps a connection table, which can fill up under heavy load.

## Review
- What does NAT do?::It rewrites IP addresses so many private devices can share a single public IP. #flashcard
- How does a NAT router know which device a reply belongs to?::It keeps a mapping table, usually keyed by port number. #flashcard
- Why was NAT widely adopted?::To conserve scarce public IPv4 addresses and hide internal devices. #flashcard

## Related concepts
- [[IP address]] — what NAT translates between private and public
- Router — the device that performs NAT
- [[Subnet]] — the private address ranges NAT maps from
- [[Firewall]] — often works alongside NAT for security
- [[VPN]] — can change how your traffic appears alongside NAT

> [!info]- Learn more
> - [Network address translation - Wikipedia](https://en.wikipedia.org/wiki/Network_address_translation)
> - [What Is Network Address Translation (NAT)? - Cisco](https://www.cisco.com/site/us/en/learn/topics/networking/what-is-network-address-translation-nat.html)
> - [Network Address Translation (NAT) - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/network-address-translation-nat/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
