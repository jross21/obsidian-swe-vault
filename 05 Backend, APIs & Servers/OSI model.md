---
title: "OSI model"
aliases: []
tags: ["backend/networking", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: advanced
---

# OSI model

> [!abstract] In a nutshell
> A 7-layer reference model describing how network communication is organized, from cables to applications.

## What it is
The OSI (Open Systems Interconnection) model is a conceptual map, created by the ISO standards body, that splits "sending data over a network" into seven stacked layers. Each layer has one job and talks only to the layers directly above and below it. The bottom layer deals with raw signals on a wire; the top layer deals with the app you actually use, like a web browser.

The point isn't that real networks are built exactly this way — it's a *reference* model for understanding and discussing where things happen. When data is sent, it travels *down* the seven layers on the sender's side (each layer wrapping it with its own info) and then climbs back *up* the seven layers on the receiver's side, with each layer unwrapping its part.

Think of mailing a gift internationally. You wrap the gift (your data), put it in a box with an address (a layer), the post office bundles boxes into a shipping container (another layer), it crosses the ocean on a ship (the physical wire), and at the other end everything is unpacked in reverse until your friend holds the gift. Each step adds or removes one layer of packaging.

> [!tip] Why it matters
> - Gives everyone a shared vocabulary for *where* a network problem lives ("that's a Layer 3 routing issue").
> - Helps you reason about protocols: HTTP at the top, TCP in the middle, IP below it, Ethernet at the bottom.
> - Makes troubleshooting systematic — check each layer in turn instead of guessing.
> - Underlies how related ideas like the TCP/IP model are taught and compared.

## Example
A useful mnemonic for the seven layers, top to bottom: **A**ll **P**eople **S**eem **T**o **N**eed **D**ata **P**rocessing — Application, Presentation, Session, Transport, Network, Data Link, Physical.

```text
7 Application   <- your browser, HTTP/HTTPS, email
6 Presentation  <- formatting, encryption (TLS), JSON/HTML
5 Session       <- opening/closing/managing connections
4 Transport     <- TCP/UDP, breaks data into segments
3 Network       <- IP addresses, routing packets
2 Data Link     <- MAC addresses, frames on the local link
1 Physical      <- cables, radio, raw bits as signals
```

## Diagram
```mermaid
flowchart TD
    A7[7 Application] --> A6[6 Presentation]
    A6 --> A5[5 Session]
    A5 --> A4[4 Transport]
    A4 --> A3[3 Network]
    A3 --> A2[2 Data Link]
    A2 --> A1[1 Physical]
    A1 -->|wire / radio| B1[1 Physical receiver]
    B1 --> B7[climbs back up 7 layers]
```

> [!warning] Common pitfalls
> - Treating the OSI model as exactly how the internet is built; in practice the simpler TCP/IP model is what actually runs.
> - Mixing up layer numbers — remember Physical is Layer 1 (bottom), Application is Layer 7 (top).
> - Confusing the Network layer (IP routing) with the Transport layer (TCP/UDP delivery).
> - Assuming every protocol fits neatly into one layer; some span several.

## Review
How many layers does the OSI model have, and what are the extremes?::Seven layers, from Layer 1 Physical (cables and signals) up to Layer 7 Application. #flashcard
Which layer handles IP addresses and routing?::Layer 3, the Network layer. #flashcard
What is the OSI model mainly used for?::As a shared reference for understanding and pinpointing where network behavior or problems occur. #flashcard

## Related concepts
- TCP-IP model — the simpler, practical model the real internet uses.
- [[Packet]] — the unit handled at the Network layer.
- [[Socket]] — endpoint living around the Transport layer.
- [[IP address]] — addressing used at Layer 3.
- [[HTTP]] — an Application-layer protocol at the top of the stack.

> [!info]- Learn more
> - [OSI model - Wikipedia](https://en.wikipedia.org/wiki/OSI_model)
> - [What is OSI Model | 7 Layers Explained - GeeksforGeeks](https://www.geeksforgeeks.org/computer-networks/open-systems-interconnection-model-osi/)
> - [What Is The OSI Model? - Cloudflare](https://www.cloudflare.com/learning/ddos/glossary/open-systems-interconnection-model-osi/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
