---
title: "End-to-end (E2E) test"
aliases: ["E2E", "End-to-end (E2E) test", "End-to-end test"]
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# End-to-end

> [!abstract] In a nutshell
> A test that simulates a real user flow through the whole app.

## What it is
An end-to-end (E2E) test pretends to be a real person using your software from start to finish. Instead of checking one function or one connection, it drives the entire system the way a user would: opening pages, clicking buttons, typing into forms, and confirming the right things happen all the way through, from the user interface down to the database and back.

It is the broadest kind of [[Testing]]. Because it exercises everything at once (the front end, the [[API]], the database, and any other services), an E2E test gives the strongest evidence that the actual user experience works. That breadth also makes these tests slower and more fragile than a [[Unit test]] or [[Integration test]], so teams write fewer of them and reserve them for the most important journeys.

Think of a test-drive of a finished car around the block. You are not inspecting individual bolts; you are confirming that turning the key, steering, braking, and parking all work together as a real driver would experience them. An E2E test is that full test-drive for your software.

> [!tip] Why it matters
> - Verifies the full experience works, not just isolated parts, so it catches "it all connects but the user still can't check out" failures.
> - Protects your most critical paths (signup, login, payment) that absolutely must not break.
> - Gives confidence that a release is genuinely usable before it reaches customers.

## Example
An automated browser test for a shopping flow:

> The test launches a real browser, signs up a new account, adds an item to the cart, enters payment details, completes checkout, and asserts the confirmation page shows the correct order.

If any step in that chain fails, the test catches a problem a real shopper would have hit.

> [!warning] Common pitfalls
> - Writing too many E2E tests, making the suite slow and painful, when most coverage is cheaper as unit or integration tests.
> - Flakiness: timing issues and shifting page layouts make E2E tests fail intermittently, eroding trust.
> - Hard-coding fragile selectors or test data that break with the smallest UI change.
> - Relying on them as your *only* tests, so failures are slow to run and hard to pinpoint.

## Review
What does an end-to-end test simulate that narrower tests do not?::A real user driving the whole system start to finish, from the UI through the API and database and back. #flashcard
Why do teams write fewer E2E tests than unit or integration tests?::Their breadth makes them slower and more fragile, so teams reserve them for the most important user journeys like signup, login, and payment. #flashcard
What causes E2E "flakiness" and why is it harmful?::Timing issues and shifting page layouts make tests fail intermittently, which erodes trust in the suite. #flashcard

> [!info]- Learn more
> - [What is End-to-End (E2E) Testing? - IBM](https://www.ibm.com/think/topics/end-to-end-testing)
> - [What is E2E? A guide to end-to-end testing - CircleCI](https://circleci.com/blog/what-is-end-to-end-testing/)

## Related concepts
- [[Testing]] — Verifying that software works as intended through automated or manual checks.
- [[Integration test]] — A test checking that multiple parts work correctly together.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
