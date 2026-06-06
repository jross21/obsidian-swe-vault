---
title: "TCP/IP"
aliases: ["IP", "TCP/IP"]
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# TCP

> [!abstract] In a nutshell
> The core set of rules computers use to break data into packets and deliver them reliably across the internet.

## What it is
TCP/IP is the pair of rule sets that make the internet work. IP (Internet Protocol) handles addressing and routing: it figures out where each chunk of data should go and sends it on its way. TCP (Transmission Control Protocol) sits on top and makes the delivery reliable: it breaks your data into numbered packets, makes sure they all arrive, and reassembles them in the right order.

Imagine mailing a long book by tearing it into numbered pages and putting each in its own envelope. The postal system (IP) routes each envelope to the address. The recipient (TCP) checks the page numbers, asks you to resend any that got lost, and staples them back together in order. The reader ends up with a perfect copy even though the pages traveled separately.

To stay reliable, TCP first does a "handshake" to set up a connection, then uses acknowledgments: the receiver confirms what it got, and anything unconfirmed gets sent again. That is why a file download or web page arrives intact even over a flaky network.

> [!tip] Why it matters
> - It is the foundation under the web, email, file transfers, and most apps you use.
> - TCP's reliability means you rarely have to worry about lost or scrambled data.
> - Understanding it explains why some traffic is reliable but slower (TCP) and other traffic is fast but lossy ([[UDP]]).

## Example
You can watch TCP set up a connection (the handshake) with a tool like `curl`:
```bash
$ curl -v http://example.com
* Trying 93.184.216.34:80...
* Connected to example.com (93.184.216.34) port 80
```
"Trying" then "Connected" is IP routing to the address and TCP completing its handshake before any data flows.

## Diagram
```mermaid
sequenceDiagram
    participant A as Sender
    participant B as Receiver
    A->>B: SYN (let's connect)
    B-->>A: SYN-ACK (ok, ready)
    A->>B: ACK (connected)
    A->>B: Packet 1, Packet 2, Packet 3
    B-->>A: ACK got 1 and 2, resend 3
    A->>B: Packet 3 again
```

> [!warning] Common pitfalls
> - Confusing TCP and IP; IP routes and addresses, TCP makes delivery ordered and reliable.
> - Assuming TCP guarantees speed; its safety checks add overhead compared to UDP.
> - Forgetting the handshake has a cost, which matters for very short or very frequent connections.
> - Thinking reliable delivery means encrypted; TCP ensures arrival, not privacy (that is what TLS adds).

## Review
What is IP responsible for in TCP/IP?::Addressing and routing packets to the right destination. #flashcard
How does TCP make delivery reliable?::It numbers packets, uses acknowledgments, and retransmits anything lost. #flashcard
What three-step process starts a TCP connection?::The handshake: SYN, SYN-ACK, ACK. #flashcard

## Connections
prerequisite:: [[IP address]], [[Port]]
contrast:: [[UDP]]

## Related concepts
- [[UDP]] — the fast, no-guarantees alternative to TCP
- [[IP address]] — the numeric address IP uses to route packets
- [[DNS]] — turns names into the addresses TCP/IP connects to
- [[HTTP]] — a protocol that runs on top of TCP
- [[Port]] — combined with an IP address to identify a specific connection

> [!info]- Learn more
> - [What is TCP/IP and How Does it Work? | TechTarget](https://www.techtarget.com/searchnetworking/definition/TCP-IP)
> - [TCP/IP Model - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/tcp-ip-model/)
> - [Transmission Control Protocol - Wikipedia](https://en.wikipedia.org/wiki/Transmission_Control_Protocol)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
