---
title: "Latency"
aliases: []
tags: ["backend/networking", "type/concept", "topic/performance"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# Latency

> [!abstract] In a nutshell
> The delay between asking for something over a network and starting to get a response.

## What it is
Latency is the waiting time. When your app asks a server for data, the request has to travel across the network, the server has to notice it, and the answer has to travel back. Latency is the gap between sending the request and the response beginning to arrive, usually measured in milliseconds (ms).

It is different from bandwidth, which is *how much* data you can move at once. Latency is about *how long* it takes to start. You can have a fat pipe (high bandwidth) that still feels slow because each request takes a long time to make the round trip (high latency).

Think of ordering food at a drive-through. Latency is the time from when you finish speaking into the speaker to when the worker starts replying. Bandwidth is how big the window is for handing food through. A tiny delay before every word would make even a fast window feel painful.

> [!tip] Why it matters
> - **User experience** — high latency makes apps, games, and video calls feel laggy and unresponsive.
> - **Distance counts** — data can't travel faster than physics allows, so far-away servers feel slower.
> - **It compounds** — a page that makes many sequential requests pays the latency cost each time.
> - **It's why we cache and use CDNs** — keeping data closer to users cuts the delay.

## Example
You can measure round-trip latency with the `ping` command:

```bash
$ ping google.com
64 bytes from 142.250.80.46: icmp_seq=1 ttl=117 time=12.4 ms
64 bytes from 142.250.80.46: icmp_seq=2 ttl=117 time=11.9 ms
```

The `time=12.4 ms` is the round-trip latency: how long a tiny packet took to go there and come back.

## Diagram
```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: request sent
    Note right of Client: latency clock starts
    Server-->>Client: response begins
    Note right of Client: latency clock stops
```

> [!warning] Common pitfalls
> - Confusing latency with bandwidth; a fast connection can still have high latency.
> - Making many small sequential requests when one batched request would pay the delay only once.
> - Ignoring geographic distance; users far from your server feel more latency no matter how powerful it is.
> - Measuring only average latency and missing the slow outliers (the "tail") that frustrate real users.

## Common confusions
- **Latency vs. Throughput** — latency is the delay per request; throughput is how many requests you can handle over time.

## Review
What does latency measure?::The delay between sending a network request and the response starting to arrive. #flashcard
How does latency differ from bandwidth?::Latency is how long it takes to start getting a response; bandwidth is how much data can flow at once. #flashcard
What command can measure round-trip latency?::ping (it reports the round-trip time in milliseconds). #flashcard

## Related concepts
- Throughput — how much work gets done over time, complementary to latency.
- [[CDN]] — places content closer to users to lower latency.
- [[Caching]] — stored responses skip the network delay entirely.
- [[Reverse proxy]] — can cache and route to reduce response delay.
- [[WebSocket]] — keeps a connection open to avoid per-request latency.

> [!info]- Learn more
> - [What is round-trip time? RTT definition (Cloudflare)](https://www.cloudflare.com/learning/cdn/glossary/round-trip-time-rtt/)
> - [What is RTT in Networking? (AWS)](https://aws.amazon.com/what-is/rtt-in-networking/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
