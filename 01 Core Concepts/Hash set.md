---
title: "Hash set"
aliases: []
tags: ["core-concepts/data-structures", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: intermediate
---

# Hash set

> [!abstract] In a nutshell
> A collection of unique items backed by a hash table, giving near-instant membership checks.

## What it is
A hash set is a collection that stores only unique values — add the same item twice and it just keeps one copy. Its superpower is answering "is this item in here?" almost instantly, no matter how many items it holds.

It gets that speed from a Hash table. When you add a value, a Hash function turns it into a number that points directly to a slot, so checking membership doesn't require scanning everything. The trade-off is that a hash set has no meaningful order — items come out in a scrambled arrangement.

Picture a guest list checked by a bouncer with a perfect memory. When a name arrives, the bouncer instantly knows whether it's already on the list, without reading top to bottom. Adding a name that's already there changes nothing.

> [!tip] Why it matters
> - De-duplication: drop a messy list into a hash set and duplicates vanish.
> - Fast membership tests in O(1) average time — far quicker than scanning an [[Array]].
> - Set operations like union, intersection, and difference become easy and cheap.
> - Common for tracking "seen" items in loops, crawlers, and graph traversals.

## Example
```python
seen = set()
for word in ["apple", "banana", "apple", "cherry"]:
    seen.add(word)

print(seen)            # {"apple", "banana", "cherry"} — no duplicates
print("banana" in seen)  # True, checked almost instantly
```
The repeated "apple" is stored once, and membership checks are near-instant.

## Diagram
```mermaid
flowchart LR
    V[Value: banana] --> H[Hash function]
    H --> S[Slot index]
    S --> T[Hash table bucket]
    T --> R[Present? yes or no in O of 1]
```

> [!warning] Common pitfalls
> - Expecting order: hash sets do not preserve insertion or sorted order.
> - Using mutable or unhashable items as members causes errors in most languages.
> - O(1) is an average — heavy hash collisions can degrade performance.
> - Relying on it for thread safety: a plain hash set is usually not thread-safe.

## Review
What does a hash set guarantee about its contents?::Every element is unique — duplicates are ignored. #flashcard
Why are membership checks fast in a hash set?::A hash function maps each item directly to a slot, giving O(1) average lookup. #flashcard
What does a hash set NOT preserve?::The order of its elements. #flashcard

## Related concepts
- Hash table — the structure a hash set is built on.
- Hash function — turns values into slot indices.
- [[Hash map]] — like a hash set but storing key-value pairs.
- [[Set]] — the abstract idea of a unique collection.
- [[Big O notation]] — describes the O(1) average lookup.

> [!info]- Learn more
> - [DSA Hash Sets — W3Schools](https://www.w3schools.com/dsa/dsa_data_hashsets.php)
> - [HashSet in Java — GeeksforGeeks](https://www.geeksforgeeks.org/java/hashset-in-java/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
