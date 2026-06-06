---
title: "Mocking"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Mocking

> [!abstract] In a nutshell
> Replacing a real dependency with a fake during a test so you can isolate the code under test.

## What it is
When you test a piece of code, it often depends on other things — a database, a payment service, an email sender. Using the *real* ones during a test is slow, unreliable, and sometimes dangerous (you don't want a test charging a real credit card). Mocking is the practice of swapping those real dependencies for fakes that you control, so the test can focus purely on the code you actually care about.

A mock is one kind of **test double** — a stand-in object, named after the stunt double in movies. You hand your code a fake that *looks* like the real dependency but returns predictable, pre-set answers. Now your test is fast, repeatable, and isolated: if it fails, you know the problem is in *your* code, not in some flaky network call.

Think of a flight simulator used to train pilots. The cockpit and controls feel real, but the "engine" and "weather" are fakes the instructor controls completely. The pilot's actions get tested without ever risking a real plane. Mocking gives your code the same safe, controlled environment.

> [!tip] Why it matters
> - **Isolation:** a failing test points at your code, not a misbehaving dependency.
> - **Speed:** fakes return instantly, so a unit test suite stays fast.
> - **Control:** you can simulate hard-to-trigger cases like "the server timed out" or "the card was declined."
> - **Safety:** no real emails sent, no real charges made, no real data changed.

## Example
Using a mock in Python so the test never hits the real payment service:

```python
from unittest.mock import Mock

# Fake payment gateway that always "succeeds"
gateway = Mock()
gateway.charge.return_value = {"status": "ok", "id": "tx_123"}

result = checkout(cart, gateway)   # code under test uses the fake

assert result.confirmed is True
gateway.charge.assert_called_once()   # verify our code called it
```

The real network is never touched, yet we still verify our checkout logic behaves correctly.

## Diagram
```mermaid
flowchart LR
    subgraph Test
      C[Code under test]
      M[Mock payment gateway]
    end
    C -->|calls charge| M
    M -->|returns canned ok| C
    R[(Real payment service)]:::off
    C -. not used in test .-> R
    classDef off stroke-dasharray: 5 5,color:#999
```

> [!warning] Common pitfalls
> - **Over-mocking:** if you fake everything, your tests may pass while the real wiring is broken.
> - **Mocking what you don't own:** fakes can drift from how the real service actually behaves.
> - **Testing the mock, not the code:** asserting the fake was called is fine, but don't forget to test real outcomes.
> - **Confusing mocks and stubs:** a stub just returns canned answers; a mock also *verifies* it was called as expected.

## Review
What is a test double?::A stand-in object that replaces a real dependency during a test, like a stunt double in movies. #flashcard
Why mock a payment service in a test?::To avoid real charges and to keep the test fast, controlled, and repeatable. #flashcard
What is the risk of over-mocking?::Tests can pass while the real integration between components is actually broken. #flashcard

## Related concepts
- Unit testing — the kind of test that relies most on mocking
- [[Dependency injection]] — the design that makes swapping in mocks easy
- [[Test-driven development]] — a workflow where mocking is common
- Integration testing — tests that use real dependencies instead of mocks
- [[Test coverage]] — measuring how much code your tests exercise

> [!info]- Learn more
> - [Mocks Aren't Stubs (Martin Fowler)](https://martinfowler.com/articles/mocksArentStubs.html)
> - [Stubs vs Mocks (GeeksforGeeks)](https://www.geeksforgeeks.org/software-testing/stubs-vs-mocks/)
> - [Mocking in Unit Tests (Microsoft Engineering Playbook)](https://microsoft.github.io/code-with-engineering-playbook/automated-testing/unit-testing/mocking/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
