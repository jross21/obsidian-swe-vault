---
title: "Packet"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# Packet

> [!abstract] In a nutshell
> A small chunk of data with addressing info that networks route from sender to receiver.

## What it is
When you send something over a network — a web page, an email, a video frame — it almost never travels as one big blob. Instead it's chopped into many small chunks called packets. Each packet carries a slice of the data plus a label saying where it came from and where it's going, so the network can shuttle it to the right place.

A packet has two main parts: a **header** and a **payload**. The header is the address label and metadata (source address, destination address, sequence info). The payload is the actual content — the slice of your file or message. Routers along the way read each header and forward the packet hop by hop. At the destination, all the packets are reassembled back into the original data.

Think of mailing a long book one page at a time in separate envelopes. Each envelope (packet) has an address (header) and one page inside (payload). The pages may take different routes and arrive out of order, but the recipient sorts them by page number and rebuilds the whole book.

> [!tip] Why it matters
> - Breaking data into packets lets many conversations share the same network efficiently.
> - If one packet is lost or corrupted, only that small piece is resent — not the whole file.
> - Packets can take different paths, making networks resilient when a route fails.
> - Understanding packets explains latency, dropped connections, and tools like Wireshark.

## Example
```text
+-----------------------------+
| HEADER                      |
|  source IP:      203.0.113.7|
|  destination IP: 198.51.100.9|
|  sequence #:     42         |
+-----------------------------+
| PAYLOAD                     |
|  ...a slice of your data... |
+-----------------------------+
```
The header tells the network where the packet goes and how it fits in the sequence; the payload carries the real content.

## Diagram
```mermaid
flowchart LR
    A[Big message] --> B[Split into packets]
    B --> P1[Packet 1]
    B --> P2[Packet 2]
    B --> P3[Packet 3]
    P1 --> N[Network routers]
    P2 --> N
    P3 --> N
    N --> R[Reassemble in order]
    R --> Z[Original message]
```

> [!warning] Common pitfalls
> - Assuming packets arrive in order or at all — reliable ordering is a job for protocols like [[TCP]], not packets themselves.
> - Confusing a packet's header with its payload; routers care about the header, apps care about the payload.
> - Thinking bigger packets are always better — oversized packets can be fragmented or dropped.
> - Forgetting that each packet adds header overhead, so tiny payloads can be inefficient.

## Review
What are the two main parts of a packet?::The header, which carries addressing and metadata, and the payload, which carries the actual data. #flashcard
Why is data split into packets instead of sent as one blob?::So networks can share bandwidth efficiently, reroute around failures, and resend only small lost pieces. #flashcard

## Related concepts
- [[IP address]] — the source and destination written in a packet's header.
- [[TCP]] — reorders and re-sends packets for reliable delivery.
- [[UDP]] — sends packets without ordering or delivery guarantees.
- [[OSI model]] — packets are the unit of the Network layer.
- [[Socket]] — the endpoint packets are ultimately delivered to.

> [!info]- Learn more
> - [Network packet - Wikipedia](https://en.wikipedia.org/wiki/Network_packet)
> - [What are Network Packets and How Do They Work? - TechTarget](https://www.techtarget.com/searchnetworking/definition/packet)
> - [Messages: Payload, Header, and Overhead - Baeldung](https://www.baeldung.com/cs/messages-payload-header-overhead)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
