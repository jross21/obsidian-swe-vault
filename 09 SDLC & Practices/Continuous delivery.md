---
title: "Continuous delivery"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Continuous delivery

> [!abstract] In a nutshell
> Keeping software always in a releasable state so it can be shipped at any time with one click.

## What it is
Continuous delivery (CD) is a practice where every change a team makes is automatically built, tested, and packaged so it is *ready* to go live at a moment's notice. The software is never left in a half-finished, "we can't ship right now" state. The final step — actually pushing to real users — stays a deliberate human decision, but everything leading up to it is automated.

The key idea is **always releasable**. Instead of a stressful, all-hands "release day" where months of work get bundled and shipped at once, releasing becomes a calm, routine, one-click action that anyone can do whenever the business wants.

Imagine a delivery van that's always loaded, fueled, and parked by the door. Whenever you decide to send it out, you just turn the key — no scrambling to pack boxes first. Continuous delivery keeps your software in that "engine running" state, so the only thing left is deciding *when* to press go.

> [!tip] Why it matters
> - **Low-risk releases:** small, frequent changes are easier to test and reason about than giant batches.
> - **Fast feedback:** you can get a feature in front of users quickly when you choose to.
> - **Less drama:** releasing is a routine button-press, not a fragile event.
> - It builds directly on Continuous integration and is the step just before [[Continuous deployment]].

## Example
A CD pipeline that automates everything up to — but not including — the production release:

```yaml
pipeline:
  - build        # compile and package
  - unit-tests   # fast checks
  - integration-tests
  - deploy-staging   # auto-deploy to a staging copy
  - smoke-tests      # verify staging works
  - manual-approve   # human clicks "Release" when ready
  - deploy-prod
```

Every commit flows automatically through staging; only the final `manual-approve` step waits for a person.

## Diagram
```mermaid
flowchart LR
    A[Commit code] --> B[Build]
    B --> C[Run tests]
    C --> D[Deploy to staging]
    D --> E{Human approves?}
    E -- Yes --> F[Release to production]
    E -- Not yet --> G[Stays releasable, waits]
```

> [!warning] Common pitfalls
> - **Confusing it with deployment:** continuous delivery keeps that final manual gate; [[Continuous deployment]] removes it.
> - **Skipping a real staging environment:** "ready to ship" only means something if you tested in a production-like setting.
> - **Letting the pipeline rot:** a slow or flaky pipeline quietly pushes teams back to big risky batches.
> - **Long-lived branches:** if changes pile up unmerged, you lose the "always releasable" benefit.

## Review
What does "always releasable" mean in continuous delivery?::Every change is automatically built and tested so the software can be shipped at any moment with minimal effort. #flashcard
What is the one manual step that distinguishes continuous delivery?::A human decision to actually release the ready-to-go build to production. #flashcard
What practice does continuous delivery build on top of?::Continuous integration, which automatically merges and tests changes. #flashcard

## Related concepts
- Continuous integration — the practice CD extends
- [[Continuous deployment]] — CD without the manual release gate
- CI/CD pipeline — the automation that powers continuous delivery
- [[DevOps]] — the culture this practice belongs to
- [[Deployment]] — the act of getting software to users

> [!info]- Learn more
> - [Continuous integration vs. delivery vs. deployment (Atlassian)](https://www.atlassian.com/continuous-delivery/principles/continuous-integration-vs-delivery-vs-deployment)
> - [What is Continuous Delivery? (AWS)](https://aws.amazon.com/devops/continuous-delivery/)
> - [Continuous Delivery vs Continuous Deployment (Jez Humble)](https://continuousdelivery.com/2010/08/continuous-delivery-vs-continuous-deployment/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
