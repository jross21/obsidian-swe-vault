---
title: "Bloom filter"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: advanced
---

# Bloom filter

> [!abstract] In a nutshell
> A space-efficient probabilistic structure that tells you if an item is "possibly present" or "definitely not".

## What it is
A Bloom filter is a compact way to remember "have I seen this thing before?" without storing the things themselves. Instead of keeping a list of every item, it keeps a tiny array of on/off switches (bits). When you add an item, it runs the item through a few hash functions, and each one flips a particular switch to "on". To check membership later, you run the item through the same hash functions and look at those same switches.

The clever twist is in the answer it gives. If any of the switches it checks are still "off", the item was definitely never added. But if all of them are "on", the item is *probably* there — though it could be a coincidence caused by other items flipping those same switches. So it never gives a false "no", but it can occasionally give a false "yes".

Think of a coat-check room with a wall of light bulbs instead of a ledger. Each coat lights up a handful of bulbs based on its pattern. If you come back and even one of your bulbs is dark, your coat was never checked in. If they're all lit, it's probably yours — but someone else's coats might have lit those same bulbs by chance.

> [!tip] Why it matters
> - **Huge memory savings**: it can track millions of items in kilobytes, far less than a real [[Set]] or Hash table.
> - **Skip expensive work**: databases use it to avoid hitting disk for keys that definitely don't exist.
> - **Common in the wild**: web browsers check it against lists of malicious URLs, and content apps use it to avoid re-recommending things you've already seen.
> - The trade-off is accepting a small, tunable false-positive rate in exchange for that tiny footprint.

## Example
```python
from hashlib import md5, sha1

bits = [0] * 16  # tiny 16-bit filter

def positions(item):
    return [int(md5(item.encode()).hexdigest(), 16) % 16,
            int(sha1(item.encode()).hexdigest(), 16) % 16]

def add(item):
    for p in positions(item):
        bits[p] = 1

def maybe_contains(item):
    return all(bits[p] for p in positions(item))

add("apple")
print(maybe_contains("apple"))   # True  (added)
print(maybe_contains("banana"))  # False (definitely not) — usually
```
Adding "apple" flips two bits on; checking "banana" finds at least one bit still off, so it answers "definitely not".

## Diagram
```mermaid
flowchart TD
    A["Item: apple"] --> H1["Hash 1"]
    A --> H2["Hash 2"]
    H1 --> B["Set bit 3"]
    H2 --> C["Set bit 11"]
    Q["Query: banana"] --> H3["Hash 1"]
    Q --> H4["Hash 2"]
    H3 --> D["Bit 7 is OFF"]
    D --> R["Definitely NOT present"]
```

> [!warning] Common pitfalls
> - **Expecting exact answers**: a "yes" only means *probably*; you still need the real store to confirm.
> - **You cannot delete items** from a standard Bloom filter — clearing a bit might break other items that share it.
> - **Sizing it wrong**: too small for too many items pushes the false-positive rate toward 100%.
> - **Listing contents**: you can't iterate the items a Bloom filter holds; it only answers membership questions.

## Review
What two answers can a Bloom filter give?::"Possibly present" or "definitely not present" — it never gives a false negative. #flashcard
Why can't you delete from a standard Bloom filter?::Bits are shared between items, so unsetting one could falsely remove others. #flashcard
What's the main thing a Bloom filter saves?::Memory — it tracks huge sets in a tiny bit array instead of storing the items. #flashcard

## Related concepts
- Hash function — the building block that maps items to bit positions
- Hash table — an exact membership structure that costs more memory
- [[Set]] — the abstract "is it a member?" idea a Bloom filter approximates
- Probabilistic data structures — the family Bloom filters belong to
- [[Time complexity]] — Bloom filter lookups are constant time regardless of size

> [!info]- Learn more
> - [Bloom filter — Wikipedia](https://en.wikipedia.org/wiki/Bloom_filter)
> - [Bloom Filter — Brilliant](https://brilliant.org/wiki/bloom-filter/)
> - [Bloom filter — Redis Docs](https://redis.io/docs/latest/develop/data-types/probabilistic/bloom-filter/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
