---
title: "TCP vs UDP"
tags: ["comparison", "type/comparison", "topic/performance"]
status: new
level: intermediate
---

# TCP vs UDP

> [[TCP]] is a connection-based protocol that guarantees ordered, reliable delivery, while [[UDP]] is a connectionless protocol that sends datagrams fast with no delivery guarantees.

## TL;DR
Reach for [[TCP]] when every byte must arrive correctly and in order; reach for [[UDP]] when low latency matters more than perfect reliability, such as live media or gaming.

## Side by side
| Aspect | [[TCP]] | [[UDP]] |
| --- | --- | --- |
| Connection | Handshake first | Connectionless |
| Reliability | Guaranteed delivery | Best effort, may drop |
| Ordering | In-order delivery | No ordering guarantee |
| Speed | Higher overhead, slower | Lightweight, faster |
| Error handling | Retransmits lost data | App handles loss if needed |
| Flow control | Built-in congestion control | None built in |
| Best fit | Web, email, file transfer | Streaming, VoIP, gaming, DNS |

## When to use which
- **Choose [[TCP]] when** … data integrity is critical; order matters; you can tolerate a bit more latency for reliability.
- **Choose [[UDP]] when** … speed and low latency are key; occasional loss is acceptable; you handle reliability yourself or don't need it.

## Related
- [[TCP]]
- [[UDP]]
- [[HTTP]]
- [[Latency]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
