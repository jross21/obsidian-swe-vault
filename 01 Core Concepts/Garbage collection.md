---
title: "Garbage collection"
aliases: []
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Garbage collection

> [!abstract] In a nutshell
> Automatic cleanup of memory no longer in use, done by the [[Runtime]].

## What it is
Garbage collection is when the language's [[Runtime]] automatically finds memory that your program is no longer using and frees it up for reuse — without you having to ask. As your program runs, it constantly creates data; once that data is no longer reachable by any part of the code, the garbage collector reclaims its space.

The key idea is "reachability." If nothing in your program can still get to a piece of data, that data is considered garbage and can safely be cleaned up. This spares you from the manual, error-prone job of tracking and freeing memory yourself, which is part of [[Memory management]].

Imagine a hotel housekeeping crew. When guests check out and leave a room, you don't personally clean it — housekeeping notices the room is empty and tidies it for the next guest automatically. The garbage collector is that housekeeping crew for your program's memory: it spots what's abandoned and clears it without you lifting a finger.

> [!tip] Why it matters
> - It frees you from manual memory work, eliminating a whole class of bugs like leaks and use-after-free errors.
> - It makes languages much safer and faster to write code in, which is why Java, Python, and Go all rely on it.
> - The trade-off is some loss of control and occasional pauses while collection runs — worth knowing for performance-sensitive work.

## Example
Languages like Java, Python, and Go do this for you. In Python, you simply stop referencing data and it gets cleaned up:

```python
data = [1, 2, 3]   # memory allocated
data = None        # old list is now unreachable -> eligible for collection
```

You never call a "free" function; the runtime reclaims that list on its own.

> [!warning] Common pitfalls
> - Believing garbage collection means leaks are impossible — keeping unnecessary references (like in a long-lived list or cache) still holds memory.
> - Assuming collection happens instantly; it runs on its own schedule, so memory may not be freed the moment you expect.
> - Ignoring its performance impact in latency-sensitive apps, where collection pauses can cause noticeable hiccups.

## Review
What makes a piece of data eligible for garbage collection?::When it becomes unreachable — nothing in the program can still get to it. #flashcard
Why doesn't garbage collection make memory leaks impossible?::Keeping unnecessary references (e.g. in a long-lived list or cache) still holds memory, so it is never freed. #flashcard
What is the main trade-off of garbage collection?::Some loss of control and occasional collection pauses that can hurt performance in latency-sensitive apps. #flashcard

> [!info]- Learn more
> - [Garbage collection (computer science) — Wikipedia](https://en.wikipedia.org/wiki/Garbage_collection_(computer_science))
> - [Memory management — MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Memory_management)
> - [Garbage Collection in Java — GeeksforGeeks](https://www.geeksforgeeks.org/java/garbage-collection-in-java/)

## Connections
prerequisite:: [[Runtime]]

## Related concepts
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
