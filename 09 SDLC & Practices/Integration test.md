---
title: "Integration test"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Integration test

> [!abstract] In a nutshell
> A test checking that multiple parts work correctly together.

## What it is
An integration test checks that two or more pieces of a system cooperate the way they should. Where a [[Unit test]] examines one function alone, an integration test deliberately connects several pieces (say, your code plus a real database, or one service talking to another) and verifies the handoffs between them work.

This catches a whole class of problems that unit tests miss: the parts might each be perfect on their own, but they disagree about a data format, a setting, or who is responsible for what. Those mismatches only show up when the pieces actually meet.

Think of building a custom desk from parts you bought separately. Each leg is fine, the tabletop is fine, but do the screw holes actually line up when you try to assemble them? An integration test is the trial assembly that confirms the parts genuinely fit, not just that each part looks good in the box.

> [!tip] Why it matters
> - Catches problems that only appear at the seams, where two components connect.
> - Verifies assumptions about shared things like databases, [[API]]s, and message formats are actually correct.
> - Sits between fast unit tests and slow [[End-to-end]] tests, giving broader confidence than units without the full cost of testing everything.

## Example
Testing that an API endpoint and a real database work together:

> A test sends a "create user" request to the [[API]], then queries the database directly to confirm the new user row was actually saved with the right values.

If the API and database disagree about a column name, this test fails even though each was written correctly on its own.

> [!warning] Common pitfalls
> - Mocking (faking) so many of the connected parts that you are no longer testing real integration at all.
> - Forgetting to reset shared state like the database between tests, so tests pollute each other and fail randomly.
> - Making them so broad and slow that they sprawl into [[End-to-end]] tests, blurring the purpose.
> - Skipping them and assuming that passing unit tests guarantee the pieces will work together.

## Review
What class of bugs does an integration test catch that unit tests miss?::Mismatches at the seams where components meet, such as disagreeing on a data format, setting, or responsibility, even when each part is individually correct. #flashcard
Where does an integration test sit between unit and end-to-end tests?::In the middle: broader confidence than fast unit tests, but without the full cost and slowness of testing the entire system end to end. #flashcard
How can over-mocking defeat the purpose of an integration test?::If you fake too many of the connected parts, you are no longer testing real integration, only your stubs. #flashcard

> [!info]- Learn more
> - [Integration Testing - GeeksforGeeks](https://www.geeksforgeeks.org/software-testing/software-engineering-integration-testing/)
> - [Integration testing - Wikipedia](https://en.wikipedia.org/wiki/Integration_testing)

## Connections
contrast:: [[Unit test]]

## Related concepts
- [[Unit test]] — An automated test checking one small piece of code in isolation.
- [[Testing]] — Verifying that software works as intended through automated or manual checks.
- [[End-to-end]] — A test that simulates a real user flow through the whole app.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
