---
title: "Circuit breaker"
aliases: []
tags: ["architecture/resilience", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Resilience"
status: new
level: advanced
---

# Circuit breaker

> [!abstract] In a nutshell
> A pattern that stops calling a failing service for a while, letting it recover and failing fast meanwhile.

## What it is
A circuit breaker wraps calls to another service and watches for failures. When too many calls fail in a row, it "trips": for a while it stops sending requests and instead returns an error immediately. This protects both sides. The struggling service gets breathing room to recover, and your app stops wasting time waiting on calls that are doomed to fail.

It has three states. **Closed** is normal: requests flow through. When failures cross a threshold it flips to **Open**: requests are rejected instantly without even trying. After a cooldown it moves to **Half-Open**: it lets a few trial requests through; if they succeed it closes again, if they fail it re-opens.

It is named after the electrical circuit breaker in your home. When a circuit draws too much current, the breaker trips and cuts the power so the wiring doesn't overheat and start a fire. You flip it back on once things are safe. Software circuit breakers do the same for failing network calls.

> [!tip] Why it matters
> - Prevents "cascading failures," where one slow service drags down everything calling it.
> - "Fails fast," so users get a quick error instead of a long hang.
> - Gives a struggling downstream service room to recover instead of being hammered.
> - Lets you serve a fallback (cached data, a friendly message) while the circuit is open.

## Example
With a library like Resilience4j, you annotate or wrap the risky call:

```java
@CircuitBreaker(name = "inventory", fallbackMethod = "fromCache")
public Stock getStock(String sku) {
    return inventoryClient.fetch(sku); // remote call
}

public Stock fromCache(String sku, Throwable t) {
    return cache.get(sku); // used while the circuit is open
}
```

Once `inventoryClient` fails enough, calls jump straight to `fromCache`.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Closed
    Closed --> Open: failures exceed threshold
    Open --> HalfOpen: cooldown elapses
    HalfOpen --> Closed: trial call succeeds
    HalfOpen --> Open: trial call fails
```

> [!warning] Common pitfalls
> - Setting the failure threshold too low, so the breaker trips on normal blips.
> - No fallback, so users still see a hard error when the circuit opens.
> - Forgetting timeouts; slow calls can fill resources before the breaker even notices.
> - Sharing one breaker across unrelated calls, so one bad endpoint blocks healthy ones.

## Review
What are the three states of a circuit breaker?::Closed (normal), Open (rejecting calls), and Half-Open (trial calls). #flashcard
What problem does a circuit breaker mainly prevent?::Cascading failures, where one failing service overwhelms everything calling it. #flashcard
What happens in the Open state?::Requests are rejected immediately without calling the downstream service. #flashcard

## Related concepts
- [[Retry and backoff]] — often combined with a breaker to handle transient errors.
- [[Bulkhead]] — another resilience pattern that isolates resources.
- [[Microservices]] — where circuit breakers are most commonly used.
- [[Service mesh]] — can provide circuit breaking at the infrastructure level.
- Fault tolerance — the broader goal a circuit breaker serves.

> [!info]- Learn more
> - [Circuit Breaker Pattern in Microservices — GeeksforGeeks](https://www.geeksforgeeks.org/system-design/what-is-circuit-breaker-pattern-in-microservices/)
> - [Circuit Breaker Pattern in Microservices — Baeldung on Computer Science](https://www.baeldung.com/cs/microservices-circuit-breaker-pattern)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
