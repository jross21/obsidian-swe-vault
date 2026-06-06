---
title: "Regression testing"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing", "topic/ai"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Regression testing

> [!abstract] In a nutshell
> Re-running tests to make sure new changes didn't break previously working features.

## What it is
Software is interconnected: a small change in one place can quietly break something seemingly unrelated elsewhere. A "regression" is exactly that — when working functionality goes *backward* and stops working after a change. Regression testing is the practice of re-running your existing tests after every change to confirm that what used to work still works.

The point is to catch breakage early, before it reaches users. Every time you fix a bug, add a feature, or upgrade a library, you re-run the suite. If a previously passing test suddenly fails, you've introduced a regression and you know immediately — instead of finding out from an angry customer.

Think of it like a building inspector who re-checks the wiring, plumbing, and foundation after every renovation. The homeowner only asked for a new bathroom, but a careless plumber could have nicked an electrical cable. Re-running the full inspection each time is how you catch the accidental damage you didn't expect.

> [!tip] Why it matters
> - **Confidence to change:** you can refactor and add features without fear of silent breakage.
> - **Catches ripple effects:** changes in shared code, APIs, or data flows can break distant features.
> - **Powers fast release cycles:** essential for Continuous integration and [[Continuous delivery]] where teams ship often.
> - **Automation is key:** running these tests by hand every time is impractical, so they're usually automated.

## Example
A change to a discount function accidentally breaks an old, unrelated test:

```
Before change:  47 tests passed  ✓
After change:   46 passed, 1 FAILED

  FAILED test_loyalty_points
    expected 120 points, got 0
```

The developer only touched discounts, but the loyalty calculation shared that code — the regression test caught it instantly.

## Diagram
```mermaid
flowchart TD
    A[Developer makes a change] --> B[Re-run existing test suite]
    B --> C{All previously passing tests still pass?}
    C -- Yes --> D[Safe to merge or release]
    C -- No --> E[Regression found - fix before shipping]
```

> [!warning] Common pitfalls
> - **Running it manually:** without automation, teams skip it under deadline pressure.
> - **Stale tests:** if tests aren't updated alongside intended changes, they raise false alarms.
> - **Only testing the changed area:** regressions often appear far from where you edited.
> - **Slow suites:** if regression tests take hours, people stop running them often.

## Review
What is a software regression?::When functionality that used to work breaks after a change. #flashcard
When should you run regression tests?::After any change — bug fix, new feature, or dependency upgrade — to confirm old features still work. #flashcard
Why is automation important for regression testing?::Because re-running the full suite manually on every change is slow and error-prone, so teams skip it. #flashcard

## Related concepts
- Continuous integration — runs regression tests automatically on each change
- Unit testing — fast tests that make up much of a regression suite
- [[Test coverage]] — how much of the code your regression tests reach
- Test automation — making regression runs practical at scale
- [[Continuous delivery]] — relies on regression tests to stay releasable

> [!info]- Learn more
> - [What is Regression Testing? (IBM)](https://www.ibm.com/think/topics/regression-testing)
> - [Regression Testing (GeeksforGeeks)](https://www.geeksforgeeks.org/software-engineering/software-engineering-regression-testing/)
> - [Regression Testing: A Complete Guide (Katalon)](https://katalon.com/resources-center/blog/regression-testing)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
