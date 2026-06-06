---
title: "Retry and backoff"
aliases: []
tags: ["architecture/resilience", "type/concept", "topic/performance"]
category: "Architecture & Systems"
sub-category: "Resilience"
status: new
level: intermediate
---

# Retry and backoff

> [!abstract] In a nutshell
> Retrying a failed operation with growing delays to avoid hammering a struggling system.

## What it is
Networks hiccup. A request can fail not because anything is truly broken but because of a momentary glitch: a brief network drop, a server busy for a second. **Retrying** simply means trying the failed operation again. **Backoff** means waiting a bit before each retry, and waiting *longer* each time, so you don't flood a struggling system with rapid-fire attempts.

The most common form is **exponential backoff**: wait 1 second, then 2, then 4, then 8, doubling each time. Smart systems also add **jitter**, a little randomness to the wait, so that thousands of clients that all failed at once don't all retry at the exact same instant and create a new spike.

It is like knocking on a door. If no one answers, you don't bang on it nonstop. You knock, wait a moment, knock again after a longer pause, and so on, giving the person time to get up. Hammering the door constantly just makes things worse for everyone.

> [!tip] Why it matters
> - Recovers automatically from short-lived "transient" failures with no human involved.
> - Backoff prevents "retry storms" that pile load onto an already overloaded service.
> - Jitter spreads retries out so clients don't synchronize into a "thundering herd."
> - A retry cap stops infinite loops and bounds how long a user waits.

## Example
A simple exponential backoff with jitter:

```python
import random, time

def call_with_retry(fn, attempts=5, base=0.5, cap=8):
    for i in range(attempts):
        try:
            return fn()
        except TransientError:
            if i == attempts - 1:
                raise
            delay = min(cap, base * 2 ** i)
            time.sleep(delay * (0.5 + random.random() / 2))  # jitter
```

Waits roughly grow 0.5s, 1s, 2s, 4s, each nudged by randomness.

## Diagram
```mermaid
flowchart TD
    A["Call operation"] --> B{Success?}
    B -->|Yes| C["Return result"]
    B -->|No| D{Retries left?}
    D -->|No| E["Give up - raise error"]
    D -->|Yes| F["Wait base x 2^n plus jitter"]
    F --> A
```

> [!warning] Common pitfalls
> - Retrying non-transient errors like 404 or "bad password"; they will never succeed.
> - Retrying without backoff, which can DDoS your own service during an outage.
> - Omitting jitter, so all clients retry in lockstep and create new spikes.
> - Retrying non-idempotent actions (like "charge card") and double-billing the user.

## Review
What does exponential backoff do?::It increases the wait time between retries, typically doubling each attempt. #flashcard
Why add jitter to backoff?::To randomize delays so many clients don't all retry at the same instant and cause a thundering herd. #flashcard
Which kind of error is worth retrying?::A transient one, like a timeout or a 503, not a permanent error like a 404. #flashcard

## Related concepts
- [[Circuit breaker]] — pairs with retries to stop hammering a dead service.
- [[Idempotency]] — needed so retried writes don't duplicate effects.
- [[Bulkhead]] — another resilience pattern for isolating failure.
- [[Rate limiting]] — controls request volume, related to backoff goals.
- Fault tolerance — the broader aim retries support.

> [!info]- Learn more
> - [Timeouts, retries and backoff with jitter — AWS Builders' Library](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
> - [Better Retries with Exponential Backoff and Jitter — Baeldung](https://www.baeldung.com/resilience4j-backoff-jitter)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
