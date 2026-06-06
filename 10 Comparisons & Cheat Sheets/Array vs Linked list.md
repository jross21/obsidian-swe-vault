---
title: "Array vs Linked list"
tags: ["comparison", "type/comparison", "topic/data"]
status: new
level: intermediate
---

# Array vs Linked list

> An [[Array]] stores elements in one contiguous block for instant index access, while a [[Linked list]] chains separate nodes by pointers for cheap insertion and removal.

## TL;DR
Reach for an [[Array]] when you read or random-access elements often and the size is stable; reach for a [[Linked list]] when you insert or delete frequently, especially at the ends, and rarely need random access.

## Side by side
| Aspect | [[Array]] | [[Linked list]] |
| --- | --- | --- |
| Memory layout | Contiguous block | Scattered nodes with pointers |
| Access by index | O(1), instant | O(n), must walk the chain |
| Insert or delete in middle | O(n), shift elements | O(1) once the node is found |
| Resizing | May reallocate and copy | Grows node by node |
| Memory overhead | Compact | Extra pointer per node |
| Cache friendliness | High, locality helps | Low, jumps around memory |
| Best fit | Lookups, fixed size | Frequent edits, unknown size |

## When to use which
- **Choose [[Array]] when** … you need fast indexed reads, predictable size, or tight cache-friendly memory for iteration.
- **Choose [[Linked list]] when** … you insert and remove often, especially at the head or tail, and can tolerate slower lookups.

## Related
- [[Array]]
- [[Linked list]]
- [[Data structure]]
- [[Big O notation]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
