---
title: "Blue-green deployment"
aliases: []
tags: ["sdlc/operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Operations"
status: new
level: intermediate
---

# Blue-green deployment

> [!abstract] In a nutshell
> Releasing by switching traffic from the old version to an identical new environment, enabling instant rollback.

## What it is
Blue-green deployment is a way of releasing new software with no downtime. You keep two near-identical production environments: one called "blue" (the version users are currently using) and one called "green" (where you install the new version). Only one of them serves real users at a time.

When the new version is ready and tested on green, you flip a switch — usually a load balancer or DNS change — so all incoming traffic now goes to green instead of blue. If something breaks, you flip the switch back to blue almost instantly.

Think of it like a theatre with two identical stages. The audience watches stage A while the crew quietly sets up the next act on stage B behind a curtain. When stage B is ready, you simply turn the lights to it. If the new act flops, you turn the lights back to stage A in seconds.

> [!tip] Why it matters
> - **Zero-downtime releases:** users never see an outage during the switch.
> - **Instant rollback:** the old environment is still running, so reverting is a flip, not a redeploy.
> - **Safer testing:** you can smoke-test the new environment with real production config before sending traffic to it.
> - Great fit for systems that need [[High availability]] and frequent, reliable releases.

## Example
```text
Load balancer points to BLUE (v1.0)  ← users here
Deploy v1.1 to GREEN, run health checks
Switch load balancer to GREEN (v1.1)  ← users now here
BLUE stays idle as instant rollback target
```
The only "release" action is repointing the load balancer; the new code was already running and warmed up.

## Diagram
```mermaid
flowchart LR
  U[Users] --> LB[Load balancer]
  LB -->|active| G[Green v1.1]
  LB -.->|standby for rollback| B[Blue v1.0]
```

> [!warning] Common pitfalls
> - **Database sync is the hard part:** two app environments often share one database, so schema changes must be backward-compatible during the switch.
> - **Double the resources:** you pay to run two full environments, at least during releases.
> - **Forgetting in-flight sessions:** long-running requests or sticky sessions can break mid-switch if not handled.
> - Assuming the green environment is truly identical when config or secrets quietly differ.

## Review
What is the main advantage of blue-green deployment over a normal in-place upgrade?::Instant rollback and zero downtime, because the old environment keeps running and you only switch traffic. #flashcard
In blue-green deployment, what does flipping the load balancer actually do?::Redirects all user traffic from the old (blue) environment to the new (green) one. #flashcard
What is the trickiest part of blue-green deployment?::Keeping the database in sync, since both environments often share one and schema changes must stay backward-compatible. #flashcard

## Related concepts
- [[Canary release]] — gradual traffic shift instead of an all-at-once switch.
- [[Feature flag]] — toggle features on or off without redeploying.
- Continuous deployment — automating releases all the way to production.
- [[Load balancer]] — the component that actually routes traffic between environments.
- [[Rollback]] — reverting to a previous working version.

> [!info]- Learn more
> - [What is blue green deployment? (Red Hat)](https://www.redhat.com/en/topics/devops/what-is-blue-green-deployment)
> - [Blue/green Deployments: How They Work, Pros and Cons (Octopus Deploy)](https://octopus.com/devops/software-deployments/blue-green-deployment/)
> - [What Is Blue-Green Deployment? (IBM)](https://www.ibm.com/think/topics/blue-green-deployment)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
