---
title: "Redis"
aliases: []
tags: ["databases/product", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Product"
status: new
level: intermediate
---

# Redis

> [!abstract] In a nutshell
> An in-memory key-value store used for caching, queues, and lightning-fast lookups.

## What it is
Redis is a database that keeps its data in the computer's memory (RAM) rather than on a disk. Memory is dramatically faster to read and write than disk, so Redis can answer requests in a fraction of a millisecond. That speed is its whole reason for existing.

It's a key-value store, which is the simplest possible shape for data: you save a value under a label (the "key") and later look it up by that exact label. Ask for the key, get the value back — no complex queries needed.

Think of it like a coat check at a theater. You hand over your coat and get a numbered ticket (the key). When you return, you give the number and instantly get your coat back. The attendant doesn't search rack by rack; the number points straight to the spot. That direct, no-searching lookup is why Redis is so fast.

> [!tip] Why it matters
> - Extremely fast, so it's commonly added in front of a slower database for [[Caching]].
> - Great for storing user sessions (who's logged in) so every page load doesn't hit the main database.
> - Doubles as a simple message queue, letting parts of a system hand work off to each other.
> - Useful for things that need speed and can tolerate being temporary, like rate limiting or live counters.

## Example
Caching the result of an expensive lookup so the next request is instant:

```
SET user:42:profile "{name: 'Ada', plan: 'pro'}"
GET user:42:profile
```

The first time, the app builds the profile and stores it under the key `user:42:profile`; after that, it just reads it back from Redis.

> [!warning] Common pitfalls
> - Because data lives in memory, it can be lost if Redis restarts and you haven't configured saving to disk — don't treat it as your only copy of important data.
> - Memory is limited and pricier than disk, so storing huge amounts in Redis gets expensive fast.
> - Stale cache is a classic trap: if the underlying data changes but the cached copy isn't updated or expired, users see old information.

## Review
Why is Redis so fast?::It keeps data in RAM rather than on disk, and as a key-value store it looks values up directly by key with no searching. #flashcard
Name a few common uses for Redis.::Caching in front of a slower database, storing user sessions, acting as a simple message queue, and rate limiting or live counters. #flashcard
What's the risk of treating Redis as your only copy of important data?::Data lives in memory and can be lost if Redis restarts without disk persistence configured. #flashcard

> [!info]- Learn more
> - [Redis as an in-memory data structure store quick start (official docs)](https://redis.io/docs/latest/develop/get-started/data-store/)
> - [Redis Cache - GeeksforGeeks](https://www.geeksforgeeks.org/system-design/redis-cache/)

## Related concepts
- [[NoSQL database]] — Non-table databases (documents, key-value, graph, wide-column) built for flexibility/scale.
- [[Caching]] — Storing the result of expensive work so it can be reused instead of recomputed.
- [[Key-value]]

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
