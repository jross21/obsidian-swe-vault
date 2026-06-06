---
title: "Test coverage"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Test coverage

> [!abstract] In a nutshell
> A measure of how much of your code is exercised by tests, usually as a percentage.

## What it is
Test coverage (also called code coverage) answers a simple question: when you run your tests, how much of your code actually gets run? It's reported as a percentage. If your program has 100 lines and your tests touch 80 of them, that's 80% line coverage — and the other 20 lines were never checked by any test.

High coverage suggests fewer hiding places for undetected bugs, because more of the code has at least been executed under test. There are different flavors: **statement coverage** (did each line run?), **branch coverage** (did each yes/no decision go both ways?), and others. Branch coverage is stricter — you can run every line yet still never test the "else" path.

Imagine inspecting a house before buying it. Coverage is the percentage of rooms you actually walked into. Visiting 80% of the rooms is far better than 50% — but it doesn't *guarantee* the house is fine, and the rooms you skipped are exactly where surprises hide.

> [!tip] Why it matters
> - **Spots untested code:** coverage reports highlight lines and branches no test ever reaches.
> - **Confidence to change:** well-covered code is safer to refactor or extend.
> - **A guardrail, not a goal:** teams often require new code to stay above a threshold (commonly 75–80%).
> - **Pairs with Continuous integration:** pipelines can fail a build if coverage drops.

## Example
A coverage tool output showing one untested branch:

```
File: discount.py        Statements: 95%   Branches: 75%

  def price(total, member):
      if member:
          return total * 0.9   ✓ tested
      else:
          return total         ✗ never tested
```

Every *line* may run, but the non-member path was never checked — branch coverage catches what statement coverage misses.

## Diagram
```mermaid
flowchart TD
    A[Run test suite] --> B[Tool records which lines ran]
    B --> C[Compare to total lines]
    C --> D[Report coverage percentage]
    D --> E{Below threshold?}
    E -- Yes --> F[Add tests for gaps]
    E -- No --> G[Build passes]
```

> [!warning] Common pitfalls
> - **Chasing 100%:** the last few percent often cost more than they're worth, and 100% doesn't mean bug-free.
> - **Coverage without assertions:** code can "run" in a test that never actually *checks* anything.
> - **Confusing line and branch coverage:** 100% statement coverage can still miss whole decision paths.
> - **Gaming the number:** writing shallow tests just to hit a target defeats the purpose.

## Review
What does test coverage measure?::The percentage of code that is actually executed when the test suite runs. #flashcard
Why is branch coverage stricter than statement coverage?::It checks that every decision goes both ways, not just that each line ran at least once. #flashcard
Does 100% coverage mean code is bug-free?::No — it only means the code was executed, not that every behavior was correctly verified. #flashcard

## Related concepts
- Unit testing — the tests coverage usually measures
- [[Regression testing]] — re-running tests that contribute to coverage
- Continuous integration — where coverage checks are often enforced
- [[Test-driven development]] — a workflow that tends to produce high coverage
- [[Mocking]] — a technique used to reach hard-to-test code paths

> [!info]- Learn more
> - [Code coverage (Wikipedia)](https://en.wikipedia.org/wiki/Code_coverage)
> - [What is Code Coverage? (Atlassian)](https://www.atlassian.com/continuous-delivery/software-testing/code-coverage)
> - [Four common types of code coverage (web.dev)](https://web.dev/articles/ta-code-coverage)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
