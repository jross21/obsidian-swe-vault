---
title: "UDP"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# UDP

> [!abstract] In a nutshell
> A fast, no-guarantees way to send data packets, used when speed matters more than perfect delivery.

## What it is
UDP (User Datagram Protocol) is a lightweight way to send data across a network. Unlike [[TCP/IP|TCP]], it does not set up a connection first, it does not confirm that packets arrived, and it does not put them back in order. It just fires the data off and hopes for the best. That makes it very fast, but some packets may get lost or arrive out of sequence.

Think of UDP like shouting a quick message across a noisy room. You don't wait for a "did you hear me?" reply, you just say it and move on. If a word gets drowned out, you don't repeat it. For a live conversation that is fine, because waiting to re-say each missed word would be worse than just pressing on.

UDP is the right tool when a little loss is acceptable but delay is not. Live video, voice calls, and online games use it because a slightly glitchy frame now beats a perfect frame that arrives too late to matter.

> [!tip] Why it matters
> - Powers latency-sensitive apps: video streaming, voice over IP, and real-time multiplayer games.
> - Avoids the overhead of handshakes and acknowledgments, so it is faster and lighter than TCP.
> - Used by [[DNS]] lookups, where one quick request and reply is all that's needed.

## Example
A tiny UDP sender in Python, note there is no connection setup:
```python
import socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # DGRAM = UDP
sock.sendto(b"hello", ("192.168.1.10", 9999))  # fire and forget
```
The message goes out immediately with no handshake and no confirmation that it arrived.

## Diagram
```mermaid
flowchart LR
    A[Sender] -->|Packet 1| B[Receiver]
    A -->|Packet 2 lost| X[Dropped]
    A -->|Packet 3| B
    B -. no acknowledgment sent .-> A
```

> [!warning] Common pitfalls
> - Using UDP for data that must arrive intact, like file transfers, where lost packets corrupt the result.
> - Assuming packets arrive in order; UDP makes no such promise.
> - Forgetting you must handle loss and ordering yourself in the application if you need them.
> - Confusing "fast" with "always better"; for reliability TCP is the right choice.

## Review
What guarantees does UDP give about delivery and order?::None; it does not confirm arrival or order packets. #flashcard
Why do video calls and games prefer UDP?::Speed matters more than perfect delivery, and a missed packet is better than a late one. #flashcard
What overhead does UDP skip that TCP has?::The connection handshake and acknowledgment/retransmission. #flashcard

## Connections
prerequisite:: [[IP address]], [[Port]], [[Latency]]
contrast:: [[TCP]]

## Related concepts
- [[TCP/IP]] — the reliable, connection-based counterpart to UDP
- [[IP address]] — the address UDP packets are sent to
- [[Port]] — UDP packets target a specific port on a host
- [[DNS]] — a common service that uses UDP for fast lookups
- [[Latency]] — the delay UDP is designed to minimize

> [!info]- Learn more
> - [What is UDP? | Cloudflare](https://www.cloudflare.com/learning/ddos/glossary/user-datagram-protocol-udp/)
> - [User Datagram Protocol - UDP - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/user-datagram-protocol-udp/)
> - [User Datagram Protocol - Wikipedia](https://en.wikipedia.org/wiki/User_Datagram_Protocol)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
