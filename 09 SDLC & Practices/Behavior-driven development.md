---
title: "Behavior-driven development"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Behavior-driven development

> [!abstract] In a nutshell
> Writing tests as human-readable scenarios (given/when/then) shared with non-developers.

## What it is
Behavior-driven development (BDD) is a way of building software where you describe how a feature should behave *in plain language first*, before writing any code. Those descriptions are written in a structured format anyone can read — product managers, testers, and developers alike — and they double as automated tests that check the software actually behaves that way.

The signature format is **Given / When / Then**. *Given* sets the starting situation, *When* describes the action, and *Then* states the expected outcome. Because the scenarios read like ordinary English, the whole team can agree on what "done" means before a single line of code exists, which closes the gap between business folks and engineers.

It's like writing the rules of a board game in clear sentences everyone understands, *then* building the game to match those rules — instead of building first and arguing later about how it's supposed to work. BDD grew out of [[Test-driven development]] specifically to make that shared understanding the starting point.

> [!tip] Why it matters
> - **Shared language:** non-developers can read and even help write the specifications.
> - **Living documentation:** the scenarios are always checked against real behavior, so they never go stale.
> - **Fewer misunderstandings:** the team agrees on behavior up front, reducing "that's not what I meant" rework.
> - **Focus on outcomes:** tests describe what the user wants, not internal code details.

## Example
A scenario written in Gherkin, the plain-language format tools like Cucumber understand:

```gherkin
Feature: Withdraw cash from ATM

  Scenario: Account has enough money
    Given my account balance is 100 dollars
    When I withdraw 40 dollars
    Then I should receive 40 dollars
    And my balance should be 60 dollars
```

Each line maps to real code behind the scenes, so this readable scenario runs as an automated test.

## Diagram
```mermaid
flowchart TD
    A[Team discusses feature] --> B[Write Given/When/Then scenarios]
    B --> C[Scenarios reviewed by non-developers]
    C --> D[Developers write code to satisfy them]
    D --> E[Scenarios run as automated tests]
    E --> F[Living documentation kept in sync]
```

> [!warning] Common pitfalls
> - **Writing scenarios only developers understand:** if business people can't read them, you've lost the main benefit.
> - **Too many tiny technical steps:** keep scenarios about behavior, not button clicks and CSS selectors.
> - **Treating it as just a tool:** BDD is a collaboration practice; the Cucumber syntax is secondary.
> - **Letting scenarios drift:** if they aren't run automatically, they stop describing reality.

## Review
What are the three parts of a BDD scenario?::Given (the starting state), When (the action), and Then (the expected outcome). #flashcard
What is the main collaboration goal of BDD?::To create a shared understanding of behavior between technical and non-technical people before coding. #flashcard
What practice did BDD evolve from?::Test-driven development. #flashcard

## Related concepts
- [[Test-driven development]] — the practice BDD grew out of
- Unit testing — lower-level tests BDD scenarios often sit above
- Acceptance testing — checking software meets agreed requirements
- [[User story]] — the requirement format BDD scenarios often expand
- [[Test coverage]] — measuring how much behavior is exercised

> [!info]- Learn more
> - [Behaviour-Driven Development (Cucumber docs)](https://cucumber.io/docs/bdd/)
> - [Given When Then (Martin Fowler)](https://martinfowler.com/bliki/GivenWhenThen.html)
> - [History of BDD (Cucumber)](https://cucumber.io/docs/bdd/history/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
