---
title: "Testing"
aliases: []
tags: ["sdlc/practice", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Testing

> [!abstract] In a nutshell
> Verifying that software works as intended through automated or manual checks.

## What it is
Testing is the practice of deliberately checking whether software does what it is supposed to do. You give the program some input, see what it produces, and compare that to what you expected. If they match, the test passes; if they don't, you've likely found a [[Bug]] before a real user does.

Tests come in different sizes. A [[Unit test]] checks one tiny piece of code in isolation. An [[Integration test]] checks that several pieces work together. An [[End-to-end]] test walks through a whole user journey. Some tests run automatically (the most common and reliable kind), and some are done manually by a person clicking through the app.

Think of a car coming off the assembly line. Before it ships, someone checks the brakes, the lights, and the steering. They don't just assume it works because each part looked fine on its own. Testing is that pre-shipping inspection for software, repeated every time you change something.

> [!tip] Why it matters
> - Catches bugs before users do, which protects both your reputation and your users.
> - Underpins safe changes: with good tests, you can refactor or add features confidently, knowing the tests will scream if you break something.
> - Acts as living documentation of how the code is *supposed* to behave.

## Example
A tiny automated test in JavaScript:

```javascript
test("adds two numbers", () => {
  expect(add(2, 3)).toBe(5);
});
```

This says "I expect `add(2, 3)` to give 5." If a future change makes it return 6, the test fails and alerts you instantly.

> [!warning] Common pitfalls
> - Assuming code works just because it ran once by hand, instead of writing repeatable tests.
> - Chasing a high test count or coverage percentage while writing tests that don't actually check meaningful behavior.
> - Only testing the "happy path" and forgetting edge cases like empty input, huge input, or errors.
> - Letting tests become flaky (passing and failing randomly), which trains the team to ignore failures.

## Review
At its core, what does a test do?::It gives the program input, observes the output, and compares it to the expected result — a match passes, a mismatch likely reveals a bug. #flashcard
How do unit, integration, and end-to-end tests differ in scope?::A unit test checks one tiny piece in isolation, an integration test checks several pieces working together, and an end-to-end test walks through a whole user journey. #flashcard
Beyond catching bugs, what other value does testing provide?::It enables safe changes (refactor confidently) and acts as living documentation of how the code is supposed to behave. #flashcard

> [!info]- Learn more
> - [The different types of testing in software (Atlassian)](https://www.atlassian.com/continuous-delivery/software-testing/types-of-software-testing)
> - [Unit, Integration, and End-to-End Testing: What's the Difference? (Twilio)](https://www.twilio.com/en-us/blog/unit-integration-end-to-end-testing-difference)

## Related concepts
- [[Unit test]] — An automated test checking one small piece of code in isolation.
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
