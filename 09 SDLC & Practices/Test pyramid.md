---
title: "Test pyramid"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Test pyramid

> [!abstract] In a nutshell
> A guideline to have many fast unit tests, fewer integration tests, and few slow end-to-end tests.

## What it is
The test pyramid is a simple rule of thumb for how to balance the different kinds of automated tests in a project. It says: write *lots* of small, fast tests at the bottom, *fewer* medium tests in the middle, and only a *handful* of big, slow tests at the top.

The three classic layers are unit tests (checking one small piece of code in isolation), integration tests (checking that a few pieces work together, like your code plus a database), and end-to-end tests (driving the whole app the way a real user would, through the UI). As you go up the pyramid, tests get slower, more brittle, and more expensive to write and maintain — so you want fewer of them.

Picture a pyramid of building blocks. The wide, sturdy base is your unit tests: cheap, plentiful, and quick to run. The narrow tip is your end-to-end tests: valuable but heavy. A shape that's wide at the bottom stays stable; an upside-down one (lots of slow UI tests, few unit tests) topples over with flaky, sluggish test runs.

> [!tip] Why it matters
> - Fast feedback: unit tests run in seconds, so developers catch mistakes immediately.
> - Cost control: end-to-end tests are slow and break easily, so keeping them few saves time and frustration.
> - A balanced suite gives broad confidence without a test run that takes hours.
> - A common target many teams aim for is roughly 70% unit, 20% integration, 10% end-to-end.

## Example
A login feature might be tested at each layer:

```text
Unit:        validate_password("abc") rejects too-short passwords      (milliseconds)
Integration: save a user to a real test database, then read it back     (seconds)
End-to-end:  open the browser, type credentials, click "Log in",
             confirm the dashboard appears                              (many seconds)
```

You'd have dozens of the first kind, a few of the second, and just one or two of the third.

## Diagram
```mermaid
flowchart TD
    E["End-to-end tests — few, slow, brittle"] --> I["Integration tests — some, medium speed"]
    I --> U["Unit tests — many, fast, cheap"]
```

> [!warning] Common pitfalls
> - The "ice cream cone" anti-pattern: too many slow UI tests and too few unit tests, leading to slow, flaky suites.
> - Obsessing over exact percentages instead of the real goal — fast, reliable feedback.
> - Writing integration or E2E tests for logic that a quick unit test could cover.
> - Skipping the top entirely; you still need a few end-to-end tests to confirm everything wires together.

## Review
What does the test pyramid recommend?::Many fast unit tests, fewer integration tests, and only a few slow end-to-end tests. #flashcard
Why keep end-to-end tests to a minimum?::They are slow, expensive to maintain, and brittle compared to unit tests. #flashcard
What is the "ice cream cone" anti-pattern?::An inverted pyramid with too many slow UI tests and too few unit tests. #flashcard

## Related concepts
- Unit testing — the wide, fast base of the pyramid.
- Integration testing — the middle layer checking components together.
- End-to-end testing — the slow, full-system tests at the top.
- Continuous integration — runs the pyramid automatically on every change.
- [[Property-based testing]] — a technique often used within the unit layer.

> [!info]- Learn more
> - [The Practical Test Pyramid (Martin Fowler)](https://martinfowler.com/articles/practical-test-pyramid.html)
> - [bliki: Test Pyramid (Martin Fowler)](https://martinfowler.com/bliki/TestPyramid.html)
> - [The Testing Pyramid: A Comprehensive Guide (TestRail)](https://www.testrail.com/blog/testing-pyramid/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
