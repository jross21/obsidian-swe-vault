---
title: "Deployment"
aliases: []
tags: ["sdlc/process", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Process"
status: new
level: advanced
---

# Deployment

> [!abstract] In a nutshell
> Releasing software to an environment where it runs, especially the live one real users touch.

## What it is
Deployment is the act of taking the code you've written and tested and putting it somewhere it can actually run and be used. Up until that point, your work lives on your own machine or in a code repository — useful to you, but invisible to everyone else. Deploying is what flips the switch so the new version is the one people interact with.

Most of the time "deployment" specifically means shipping to [[Production]], the live system real customers depend on, though you can also deploy to other places like a testing [[Environment]] first. Modern teams usually automate this step with a [[Pipeline]] so that releasing is a button press (or fully hands-off) rather than a tense manual ritual.

Think of it like a restaurant kitchen plating a dish and sending it out to the dining room. The cooking (writing and testing code) happens behind the scenes; deployment is the moment the plate leaves the kitchen and lands in front of the customer. Once it's out there, people are eating it.

> [!tip] Why it matters
> - It's the moment your work finally reaches users — nothing you build delivers value until it's deployed.
> - Manual deployments are error-prone and stressful, so teams automate them to reduce Risk and ship more often.
> - Frequent, small deployments are safer than rare, giant ones: less changes at once means easier to find what broke.

## Example
A team merges a new feature, and their automated [[CI]]/CD [[Pipeline]] runs the Test suite, builds the app, and pushes it live:

```bash
git push origin main      # triggers the pipeline
# pipeline: run tests -> build -> deploy to production
```

A few minutes later the new feature is live and users see it — no manual file copying required.

## Diagram
```mermaid
flowchart LR
    Code[Code in repo] --> Pipeline[CI CD pipeline]
    Pipeline --> Test[Run tests]
    Test --> Build[Build app]
    Build --> Staging[Deploy to staging]
    Staging --> Prod[Deploy to production]
    Prod --> Users[Live for users]
    Prod -->|on failure| Rollback[Rollback]
```

> [!warning] Common pitfalls
> - Assuming "it works on my machine" means it'll work in production — environments differ, so a [[Bug]] can appear only after deploying.
> - Deploying huge batches of changes at once, which makes it hard to tell which change caused a problem.
> - Having no plan to undo a bad release — always pair deployment with a [[Rollback]] strategy.
> - Deploying straight to production without first checking it in a staging [[Environment]].

## Review
What does deployment do that writing and testing code does not?::It puts the code somewhere it can actually run and be used, making the new version the one people interact with rather than invisible work on a machine or repo. #flashcard
Why are frequent, small deployments safer than rare, giant ones?::Fewer changes at once make it far easier to find what broke, whereas large batches obscure which change caused a problem. #flashcard
Why should deployment always be paired with a rollback strategy?::A bug can appear only in production even when "it works on my machine," so you need a plan to undo a bad release. #flashcard

> [!info]- Learn more
> - [What is CI/CD? - Red Hat](https://www.redhat.com/en/topics/devops/what-is-ci-cd)
> - [Continuous integration vs. delivery vs. deployment - Atlassian](https://www.atlassian.com/continuous-delivery/principles/continuous-integration-vs-delivery-vs-deployment)

## Connections
prerequisite:: [[CI]], [[Production]], [[Environment]]

## Related concepts
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).
- [[Production]] — The live environment real users actually use.
- [[Environment]] — Separate copies of a system for development, testing, and live use.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
