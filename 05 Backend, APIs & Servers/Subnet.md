---
title: "Subnet"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# Subnet

> [!abstract] In a nutshell
> A logical subdivision of an IP network that groups related devices together.

## What it is
A subnet (short for "subnetwork") is a smaller slice carved out of a larger network. Every device on a network has an [[IP address]], and a subnet is a rule that says "all these addresses belong to the same neighborhood." Devices in the same subnet can talk to each other directly; to reach a device in a different subnet, traffic has to pass through a Router.

The address itself is split into two parts: one part identifies the network (the neighborhood), and the other identifies the specific device (the house number). A Subnet mask is the rule that decides where that split happens.

Think of a city's postal system. The zip code tells the mail sorter which neighborhood a letter belongs to, and the street address pinpoints the exact house. A subnet is like a zip code: it groups nearby addresses so mail (data) can be routed efficiently without checking every single house in the country.

> [!tip] Why it matters
> - Keeps networks organized and easier to manage as they grow.
> - Improves performance by limiting how far "broadcast" chatter travels.
> - Boosts security by isolating groups of devices, so a problem in one subnet does not automatically spread to others.
> - Conserves address space by allocating only as many addresses as a group actually needs.

## Example
```
Network:      192.168.1.0/24
Subnet mask:  255.255.255.0

Network part: 192.168.1   (the neighborhood)
Host part:    .0 to .255  (individual devices)

192.168.1.10  and  192.168.1.20  -> same subnet, talk directly
192.168.2.10                     -> different subnet, needs a router
```
The `/24` means the first 24 bits are the network part, leaving the last 8 bits (256 addresses) for devices.

## Diagram
```mermaid
flowchart TB
    R[Router]
    subgraph SubnetA["Subnet 192.168.1.0/24"]
        A1[PC 192.168.1.10]
        A2[Printer 192.168.1.20]
    end
    subgraph SubnetB["Subnet 192.168.2.0/24"]
        B1[Server 192.168.2.10]
        B2[Laptop 192.168.2.30]
    end
    A1 --- A2
    B1 --- B2
    SubnetA --- R --- SubnetB
```

> [!warning] Common pitfalls
> - Confusing the subnet mask with the IP address; the mask defines the split, it is not an address itself.
> - Assuming two devices can talk directly just because their addresses look similar; they must share the same network part.
> - Making subnets too small and running out of available addresses for new devices.
> - Forgetting that crossing subnets always requires a router or gateway.

## Review
- What is a subnet?::A logical subdivision of an IP network that groups related addresses so they can communicate efficiently. #flashcard
- What decides where an IP address splits into network and host parts?::The subnet mask. #flashcard
- How do devices in different subnets communicate?::Through a router, which forwards traffic between subnets. #flashcard

## Related concepts
- [[IP address]] — the unique number a subnet groups together
- Subnet mask — the rule that defines a subnet's boundaries
- Router — forwards traffic between different subnets
- [[NAT]] — often translates private subnet addresses to a public one
- [[DNS]] — resolves names to the IP addresses that live in subnets

> [!info]- Learn more
> - [Subnet - Wikipedia](https://en.wikipedia.org/wiki/Subnet)
> - [Introduction To Subnetting - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/introduction-to-subnetting/)
> - [TCP/IP addressing and subnetting - Microsoft Learn](https://learn.microsoft.com/en-us/troubleshoot/windows-client/networking/tcpip-addressing-and-subnetting)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
