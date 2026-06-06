---
title: "Unit test"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Unit test

> [!abstract] In a nutshell
> An automated test checking one small piece of code in isolation.

## What it is
A unit test focuses on the smallest meaningful chunk of code, usually a single function or method, and checks that it behaves correctly all by itself. You feed the function some input, capture what it returns, and assert that it equals what you expected. Crucially, you test that one "unit" *in isolation*, ignoring the rest of the system, so that if the test fails you know exactly which piece is broken.

Because each unit test exercises only a tiny bit of code, these tests are fast (thousands can run in seconds) and precise. They are the foundation of most [[Testing]] strategies and the kind of test developers write most often.

Think of an electrician testing a single light switch on the workbench before installing it in a wall. They are not checking the whole house's wiring yet, just confirming this one switch flips on and off correctly. A unit test is that single-component bench check for code.

> [!tip] Why it matters
> - The fastest, cheapest safety net for code, so you can run them constantly while developing.
> - Pinpoints failures precisely: a failing unit test usually tells you the exact function at fault.
> - Makes refactoring safe, because you can rearrange code and instantly confirm the small pieces still behave.

## Example
Testing a single function in Python:

```python
def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5
```

The test calls `add` with known inputs and checks the result, with nothing else from the app involved.

> [!warning] Common pitfalls
> - Accidentally testing too much at once (databases, networks, other modules), which makes it an [[Integration test]] in disguise.
> - Writing tests so tied to internal details that any small refactor breaks them, even when behavior is unchanged.
> - Forgetting edge cases like zero, negative numbers, empty strings, or null inputs.
> - Believing lots of passing unit tests means the whole app works, when parts can still fail together.

## Review
Why is a unit tested "in isolation" rather than alongside the rest of the system?::So that a failure pinpoints the exact broken function, and the test stays fast and precise instead of depending on databases, networks, or other modules. #flashcard
What turns a unit test into an "integration test in disguise"?::Letting it exercise too much at once, such as real databases, networks, or other modules, instead of one small piece of code alone. #flashcard
Why doesn't a suite of passing unit tests guarantee the whole app works?::Each part can be correct in isolation yet still fail when combined, so unit tests can't catch problems that appear only where pieces meet. #flashcard

> [!info]- Learn more
> - [What is Unit Testing? - AWS](https://aws.amazon.com/what-is/unit-testing/)
> - [Best practices for writing unit tests - Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices)

## Connections
contrast:: [[Integration test]]

## Related concepts
- [[Testing]] — Verifying that software works as intended through automated or manual checks.
- [[Integration test]] — A test checking that multiple parts work correctly together.
- [[TDD]] — Writing tests before the code that makes them pass.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
