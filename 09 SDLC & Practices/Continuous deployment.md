---
title: "Continuous deployment"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Continuous deployment

> [!abstract] In a nutshell
> Automatically releasing every change that passes tests to production, with no manual gate.

## What it is
Continuous deployment takes automation one step further than [[Continuous delivery]]. With continuous delivery, software is always *ready* to ship but a human still clicks the button. With continuous deployment, that button is gone: every change that passes the full pipeline of tests goes straight to real users automatically. The only thing that stops a change from reaching production is a failing test.

This means a developer can merge a small fix in the morning and have it live for customers minutes later — no release meetings, no waiting for a deploy window. The pipeline itself is the gatekeeper, so the quality of your automated tests becomes critically important.

Picture an automatic car wash. You drive in, and a fixed sequence of brushes, soap, and rinse runs every single time with no attendant deciding whether to start it. If any stage detects a problem, the wash stops — otherwise your car comes out clean at the end, automatically. Continuous deployment runs your changes through that same hands-off conveyor.

> [!tip] Why it matters
> - **Fastest possible feedback:** changes reach users the moment they pass tests.
> - **Tiny, safe changes:** deploying constantly means each release is small and easy to roll back.
> - **No human bottleneck:** removes the manual approval step that slows teams down.
> - Best suited to web apps and services where frequent updates are normal — less so for mobile apps that need app-store review.

## Example
The same pipeline as continuous delivery, but the manual gate is removed:

```yaml
pipeline:
  - build
  - unit-tests
  - integration-tests
  - deploy-staging
  - smoke-tests
  - deploy-prod   # automatic — no human approval step
```

If every check passes, the change is live in production. If `smoke-tests` fails, the pipeline halts and nothing ships.

## Diagram
```mermaid
flowchart LR
    A[Commit code] --> B[Build]
    B --> C[Run all tests]
    C --> D{All pass?}
    D -- Yes --> E[Auto-deploy to production]
    D -- No --> F[Halt, alert team]
```

> [!warning] Common pitfalls
> - **Weak test suites:** without thorough automated tests, you're shipping bugs straight to users.
> - **No fast rollback:** if a bad change slips through, you need to revert it quickly and automatically.
> - **Confusing it with delivery:** continuous *delivery* keeps a human gate; continuous *deployment* does not.
> - **Using it where review is required:** unsuitable for releases that need app-store approval or regulatory sign-off.

## Review
What separates continuous deployment from continuous delivery?::Continuous deployment removes the manual approval step, so every passing change goes to production automatically. #flashcard
What is the only thing that prevents a change from reaching production under continuous deployment?::A failing test in the automated pipeline. #flashcard
Why are strong automated tests essential for continuous deployment?::Because the test suite is the only gatekeeper between a change and real users. #flashcard

## Related concepts
- [[Continuous delivery]] — the same idea but with a manual release gate
- Continuous integration — the foundation both practices rely on
- CI/CD pipeline — the automation that makes it possible
- [[Feature flag]] — a way to ship code safely without exposing it instantly
- [[Rollback]] — undoing a bad release quickly

> [!info]- Learn more
> - [Continuous integration vs. delivery vs. deployment (Atlassian)](https://www.atlassian.com/continuous-delivery/principles/continuous-integration-vs-delivery-vs-deployment)
> - [Continuous Delivery vs Continuous Deployment (CloudBees)](https://www.cloudbees.com/blog/whats-the-difference-between-continuous-delivery-vs-continuous-deployment)
> - [Continuous Integration vs. Delivery vs. Deployment (JetBrains TeamCity)](https://www.jetbrains.com/teamcity/ci-cd-guide/continuous-integration-vs-delivery-vs-deployment/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
