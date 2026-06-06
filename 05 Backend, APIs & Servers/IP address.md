---
title: "IP address"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# IP address

> [!abstract] In a nutshell
> A numeric label that identifies a device on a network, like a postal address for computers.

## What it is
An IP address is the unique number that identifies a device on a network so other devices know where to send data. Every phone, laptop, server, and smart fridge on the internet has one. When you load a website, your device and the website's server are exchanging data using each other's IP addresses.

Think of it like a postal address. To send a letter, you need to know exactly where it goes. An IP address plays that role for data: it tells the network which device should receive each packet, and it tells the receiver where to send the reply.

There are two formats in use. IPv4 looks like `192.168.1.1`, four numbers from 0 to 255. The world ran low on IPv4 addresses, so IPv6 was created. IPv6 looks like `2001:db8::42`, longer and made of hexadecimal groups, giving an almost unlimited supply of addresses.

> [!tip] Why it matters
> - Without IP addresses, devices would have no way to find or reach each other.
> - They make routing possible: the network uses them to forward data toward the right place.
> - Knowing the difference between IPv4 and IPv6 helps you understand why the internet needed an upgrade.
> - They underpin everything from [[DNS]] (which resolves names to IPs) to firewalls and server configuration.

## Example
You can see your machine's IP addresses from a terminal:
```bash
$ ipconfig getifaddr en0   # macOS
192.168.1.42
```
That `192.168.1.42` is this device's address on its local network; other devices use it to send data here.

## Diagram
```mermaid
flowchart LR
    A[Your laptop 192.168.1.42] -->|data| R[Router]
    R -->|routes by IP| S[Server 93.184.216.34]
    S -->|reply to 192.168.1.42| R
    R --> A
```

> [!warning] Common pitfalls
> - Confusing a private IP (like `192.168.x.x`, only valid on your local network) with a public IP visible to the internet.
> - Assuming an IP address never changes; many are dynamic and get reassigned over time.
> - Mixing up IPv4 and IPv6 formats and notation.
> - Thinking an IP alone identifies a service; you usually also need a [[Port]].

## Review
What is an IP address for?::Uniquely identifying a device on a network so data can be routed to it. #flashcard
What is the difference between IPv4 and IPv6?::IPv4 uses 32-bit addresses like 192.168.1.1; IPv6 uses much larger 128-bit addresses to avoid running out. #flashcard
What is the difference between a private and public IP?::Private IPs work only on a local network; public IPs are reachable across the internet. #flashcard

## Related concepts
- [[DNS]] — translates human-friendly names into IP addresses
- [[TCP/IP]] — the protocols that use IP addresses to route and deliver data
- [[Port]] — combined with an IP address to reach a specific service
- [[UDP]] — sends packets to an IP address without a connection
- [[HTTP]] — runs over connections made to an IP address

> [!info]- Learn more
> - [IP address - Wikipedia](https://en.wikipedia.org/wiki/IP_address)
> - [Difference Between IPv4 and IPv6 - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/differences-between-ipv4-and-ipv6/)
> - [IPv4 vs IPv6 - Difference Between Internet Protocol Versions - AWS](https://aws.amazon.com/compare/the-difference-between-ipv4-and-ipv6/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
