---
title: "VPN"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# VPN

> [!abstract] In a nutshell
> A Virtual Private Network: an encrypted tunnel that makes your traffic appear to come from elsewhere.

## What it is
A VPN (Virtual Private Network) creates a secure, encrypted "tunnel" between your device and a remote VPN server. All your internet traffic travels through that tunnel, so anyone watching the network in between (your internet provider, the coffee-shop Wi-Fi, a snoop) sees only scrambled, unreadable data.

Because your traffic exits onto the wider internet from the VPN server, websites you visit see the server's [[IP address]] instead of yours. That makes your traffic appear to come from wherever the server is located, which is why people use VPNs to protect privacy or reach content tied to a region.

Imagine sending a letter through a private armored courier instead of regular mail. The courier seals your letter in a locked box (encryption), drives it to a distant post office (the VPN server), and mails it from there. Observers along the route see only a locked box, and the final recipient sees the courier's return address, not yours.

> [!tip] Why it matters
> - Protects data on untrusted networks like public Wi-Fi by encrypting everything end to end.
> - Hides your real IP address and location from the sites you visit.
> - Lets remote employees securely connect to a private company network as if they were in the office.
> - Note: a VPN shifts trust to the VPN provider; it does not make you fully anonymous.

## Example
```
Without VPN:
  You -> ISP (can see sites) -> Website (sees your IP)

With VPN:
  You == encrypted tunnel ==> VPN Server -> Website (sees server IP)
       (ISP sees only scrambled traffic to the VPN server)
```
The encryption happens before traffic leaves your device, so the tunnel stays private the whole way to the server.

## Diagram
```mermaid
flowchart LR
    U[Your device] -->|encrypted tunnel| V[VPN server]
    V -->|normal traffic| W[Website]
    I[ISP / Wi-Fi snoop] -.sees only scrambled data.-> U
    W -. sees VPN server IP .-> V
```

> [!warning] Common pitfalls
> - Believing a VPN makes you anonymous; the VPN provider can still see your traffic, so trust matters.
> - Assuming a VPN encrypts data after it leaves the VPN server; from there on it is normal internet traffic.
> - Forgetting that a free VPN may monetize your data, undermining the privacy you sought.
> - Confusing a VPN with a Proxy; a VPN encrypts all traffic, while a basic proxy usually does not.

## Review
- What does a VPN do?::It creates an encrypted tunnel that hides your traffic and makes it appear to come from the VPN server. #flashcard
- What does a website see when you use a VPN?::The VPN server's IP address, not your real one. #flashcard
- Does a VPN make you anonymous?::No; the VPN provider can still see your traffic, so you are trusting them instead of your ISP. #flashcard

## Related concepts
- [[IP address]] — what a VPN masks from the sites you visit
- [[Symmetric encryption]] — the fast cipher used to encrypt VPN tunnel traffic
- [[NAT]] — affects how your traffic appears alongside a VPN
- Proxy — a simpler way to relay traffic without full encryption
- [[Firewall]] — often paired with VPNs in corporate networks

> [!info]- Learn more
> - [Virtual private network - Wikipedia](https://en.wikipedia.org/wiki/Virtual_private_network)
> - [What is a VPN? - TechTarget](https://www.techtarget.com/searchnetworking/definition/virtual-private-network)
> - [What Is a VPN Tunnel and How Does It Work? - ExpressVPN](https://www.expressvpn.com/what-is-vpn/vpn-tunnel)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
