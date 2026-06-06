---
title: "CI/CD"
aliases: ["CD", "CI/CD"]
tags: ["sdlc/practice", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# CI

> [!abstract] In a nutshell
> Continuous Integration auto-tests merged code, and Continuous Delivery/Deployment auto-ships it.

## What it is
CI/CD is a pair of practices that automate the steps between "I wrote some code" and "it's running for real users." *Continuous Integration* (CI) means that whenever someone merges new code, an automated system immediately builds it and runs the [[Testing]] suite to confirm nothing broke. *Continuous Delivery / Deployment* (CD) takes the next step: once the code passes, it is automatically prepared for release, and in some setups shipped straight to users without anyone clicking a button.

The whole point is to replace slow, error-prone manual steps with a reliable robot that does the same checks every single time. Instead of a human remembering to run tests and copy files to a server, a pipeline does it consistently, in seconds or minutes.

Think of a dishwasher. You could wash every dish by hand and hope you didn't miss a spot, or you could load the machine and trust the same thorough cycle to run every time. CI/CD is that machine for shipping code: load it in, and the same wash-and-deliver cycle runs automatically.

> [!tip] Why it matters
> - Lets teams release reliably and often, sometimes many times a day, instead of risky once-a-quarter launches.
> - Catches breakage within minutes of a [[Merge]], while the change is still fresh in the author's mind.
> - Removes manual deployment steps, which are a common source of human error and downtime.

## Example
A simple GitHub Actions workflow that runs tests on every push:

```yaml
on: [push]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - run: npm install
      - run: npm test
```

If the tests fail, the pipeline goes red and the bad code is flagged before it can reach users.

## Diagram
```mermaid
flowchart LR
    Commit[Commit code] --> Merge[Merge]
    Merge --> Build[Build]
    Build --> Test[Run tests]
    Test -->|fail| Red[Pipeline red<br/>block and notify]
    Test -->|pass| Release[Prepare release]
    Release --> Gate{Manual gate}
    Gate -->|Delivery| Approve[Approve then ship]
    Gate -->|Deployment| Auto[Auto ship to users]
```

> [!warning] Common pitfalls
> - Confusing the two letters: CI is about testing merged code; CD is about shipping it.
> - Writing a pipeline but ignoring failures, so red builds pile up and the safety net stops meaning anything.
> - Having too few or too slow tests, so the pipeline gives false confidence or no one waits for it.
> - Treating "Continuous Delivery" (ready to ship on a button press) as the same as "Continuous Deployment" (auto-shipped) when they differ in that final manual gate.

## Review
What does Continuous Integration (CI) automate?::Whenever code is merged, it automatically builds the code and runs the test suite to confirm nothing broke. #flashcard
What is the difference between Continuous Delivery and Continuous Deployment?::Delivery prepares code so it is ready to ship on a button press (a manual gate remains); Deployment auto-ships passing code to users with no manual gate. #flashcard
Why does CI/CD let teams release reliably and often?::It replaces slow, error-prone manual steps with an automated pipeline that runs the same checks every time, catching breakage within minutes of a merge. #flashcard

> [!info]- Learn more
> - [Continuous integration vs. delivery vs. deployment (Atlassian)](https://www.atlassian.com/continuous-delivery/principles/continuous-integration-vs-delivery-vs-deployment)
> - [What is CI/CD? (Red Hat)](https://www.redhat.com/en/topics/devops/what-is-ci-cd)
> - [CI/CD (Wikipedia)](https://en.wikipedia.org/wiki/CI/CD)

## Related concepts
- [[Build process]] — The steps that turn source code into a runnable/deployable product (compile, bundle, test, package).
- [[Testing]] — Verifying that software works as intended through automated or manual checks.
- [[DevOps]] — A culture and toolset uniting development and operations to ship and run software smoothly.
- [[Data pipeline]] — An automated flow that moves and processes data from source to destination.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
