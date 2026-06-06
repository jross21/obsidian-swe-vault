---
title: "Set (data structure)"
aliases: ["Set (data structure)"]
tags: ["core-concepts/data-structures", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Data structures"
status: new
level: beginner
---

# Set

> [!abstract] In a nutshell
> A collection of unique items with no duplicates and no guaranteed order.

## What it is
A set is a container that holds a bunch of items, with one strict rule: each item can only appear once. If you try to add something that's already in there, the set simply ignores it. Unlike a list, a set usually doesn't promise to keep items in any particular order.

Because each item is unique, sets are great for answering "have I seen this before?" and for combining groups in clever ways, like finding what two groups share or how they differ.

Think of a set like the guest list at an exclusive party. Each name appears exactly once, no matter how many times someone tries to sneak their name on again. And nobody cares what order the names are written in, only whether you're on the list or not.

> [!tip] Why it matters
> - Removing duplicates from a list becomes trivial: just put everything into a set.
> - Checking whether an item exists is usually very fast (near-instant for hash-based sets).
> - Set operations like union, intersection, and difference let you compare two groups cleanly.
> - They model "membership" naturally, like the set of users who liked a post.

## Example
```python
seen = set()
visitors = ["ana", "ben", "ana", "cara", "ben"]

for name in visitors:
    seen.add(name)        # duplicates are silently ignored

print(seen)               # {'ana', 'ben', 'cara'}  -> 3 unique names
print("ana" in seen)      # True -> fast membership check
```
We added five names but the set kept only the three distinct ones.

## Diagram
```mermaid
flowchart LR
    A[Add ana] --> S{Set}
    B[Add ben] --> S
    C[Add ana again] --> S
    D[Add cara] --> S
    S --> R[Contains: ana, ben, cara]
```

> [!warning] Common pitfalls
> - Don't rely on sets to remember insertion order; most are unordered by design.
> - Items in a set must be hashable (immutable), so you can't put a plain list inside a Python set.
> - A set is not a key-value store; if you need lookups by key, reach for a [[Hash Map]].
> - Membership is fast for hash-based sets but slower for tree-based ones; know which you have.

## Review
What rule makes a set special compared to a list?::Every item must be unique, so duplicates are automatically dropped. #flashcard
Why is a set good for removing duplicates?::Adding items to a set silently ignores anything already present, leaving only distinct values. #flashcard
Can you store a list inside a Python set?::No, items must be hashable; use an immutable type like a tuple instead. #flashcard

## Related concepts
- [[Hash Map]] — a sibling structure that stores key-value pairs instead of bare items
- [[Array]] — an ordered collection that, unlike a set, allows duplicates
- [[Data structure]] — the broader family that sets belong to
- [[Hashing]] — the technique that makes set membership checks fast

> [!info]- Learn more
> - [Set in C++ STL - GeeksforGeeks](https://www.geeksforgeeks.org/cpp/set-in-cpp-stl/)
> - [The Best Data Structure For Storing Non-Duplicate Items In Python](https://www.freecodecamp.org/news/the-best-data-structure-for-storing-non-duplicate-items-in-python/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
