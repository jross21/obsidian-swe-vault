---
title: "Hash map (dictionary)"
aliases: ["dictionary", "Hash map (dictionary)"]
tags: ["core-concepts/fundamentals", "type/concept", "topic/security"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Hash map

> [!abstract] In a nutshell
> A collection that stores values by a unique key for near-instant lookup.

## What it is
A hash map (also called a dictionary or map) stores data as pairs: each value has a unique label, called a key, that you use to find it again. Instead of asking "what is in position 5?" like an [[Array]] does, you ask "what is stored under the name 'email'?" and get the answer immediately.

Think of a coat check at a theater. You hand over your coat and get a numbered ticket. Later you give back the ticket and the attendant goes straight to your coat — they do not search through every coat on the rack. The ticket is the key, the coat is the value, and the lookup is nearly instant no matter how many coats there are.

That speed comes from a trick called [[Hashing]], which turns each key into a position behind the scenes so the program can jump right to the matching value.

> [!tip] Why it matters
> - It lets you find data fast without scanning everything, even when there is a lot of it.
> - It is perfect when data is naturally labeled — usernames, settings, counts by category.
> - It is one of the most-used building blocks in real software, second only to the [[Array]].

## Example
```python
user = {"name": "Ana", "age": 30}
print(user["name"])   # "Ana"  -- fetched by key, not by position
```
You look things up by their key ("name") rather than counting through positions.

> [!warning] Common pitfalls
> - Assuming keys stay in the order you added them — many hash maps make no order guarantee.
> - Looking up a key that does not exist, which can crash the program or return nothing unexpectedly.
> - Trying to use a duplicate key: each key is unique, so storing a new value under an existing key overwrites the old one.

## Review
What is a hash map?::A collection that stores data as key-value pairs, where each value has a unique key used to look it up near-instantly. #flashcard
How does a hash map look up values so quickly?::It uses hashing to turn each key into a position behind the scenes, so the program can jump straight to the matching value. #flashcard
What happens if you store a new value under an existing key?::It overwrites the old value, because each key in a hash map must be unique. #flashcard

> [!info]- Learn more
> - [Hash table - Wikipedia](https://en.wikipedia.org/wiki/Hash_table)
> - [Hash Map in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/hash-map-in-python/)

## Related concepts
- [[Data structure]] — A way of organizing data in memory so it can be used efficiently.
- [[Hashing]] — Turning data into a fixed-size fingerprint via a one-way function.
- [[Array]] — An ordered collection of items stored under one name and accessed by position (index).

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
