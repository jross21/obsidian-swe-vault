---
title: "TDD (Test-Driven Development)"
aliases: ["TDD (Test-Driven Development)", "Test-Driven Development"]
tags: ["sdlc/practice", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# TDD

> [!abstract] In a nutshell
> Writing tests before the code that makes them pass.

## What it is
Test-Driven Development (TDD) flips the usual order of work. Instead of writing code and then testing it, you write the test *first*, describing exactly what the code should do, watch it fail (because the code doesn't exist yet), and only then write just enough code to make that test pass. This rhythm is famously called "red-green-refactor": red means the failing test, green means you made it pass, and refactor means you clean up the code now that it's safely covered.

By writing the test first, you are forced to decide what "correct" actually means before you build anything. That tends to produce clearer requirements, simpler designs, and a reliable safety net of [[Testing]] that grows alongside the code.

Think of writing the answer key before the exam. By deciding in advance exactly what a right answer looks like, you keep yourself honest and focused, and you instantly know whether each new piece of work measures up.

> [!tip] Why it matters
> - Forces clear thinking about requirements before code is written, so you build the right behavior.
> - Produces thorough test coverage almost for free, because no code exists without a test that demanded it.
> - Encourages small, simple steps and gives instant feedback, making bugs cheap to catch.

## Example
The red-green-refactor loop for a `double` function:

```python
# 1. RED: write a failing test first
def test_double():
    assert double(4) == 8   # double doesn't exist yet -> fails

# 2. GREEN: write the simplest code to pass
def double(n):
    return n * 2

# 3. REFACTOR: clean up if needed, tests stay green
```

You never write `double` until the test that needs it exists.

> [!warning] Common pitfalls
> - Writing the code first and adding a test afterward, which is the opposite of TDD even if tests end up present.
> - Writing tests that are too large or vague, so you can't make them pass in a small step.
> - Skipping the refactor step, leaving messy code that the green tests would have let you safely clean.
> - Treating TDD as all-or-nothing instead of applying it where it adds the most value.

## Review
What do the three steps of "red-green-refactor" mean?::Red is the failing test written first, green is writing just enough code to make it pass, and refactor is cleaning up the code while tests stay passing. #flashcard
Why does writing the test first improve design and requirements?::It forces you to decide exactly what "correct" means before building anything, producing clearer requirements and simpler designs. #flashcard
Why is adding a test after writing the code not actually TDD?::TDD requires the test to exist and fail before the code that makes it pass, so a test added afterward reverses the core rhythm. #flashcard

> [!info]- Learn more
> - [Test Driven Development - Martin Fowler](https://www.martinfowler.com/bliki/TestDrivenDevelopment.html)
> - [Red, Green, Refactor - Codecademy](https://www.codecademy.com/article/tdd-red-green-refactor)

## Related concepts
- [[Unit test]] — An automated test checking one small piece of code in isolation.
- [[Testing]] — Verifying that software works as intended through automated or manual checks.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
