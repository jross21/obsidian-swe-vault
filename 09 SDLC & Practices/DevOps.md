---
title: "DevOps"
aliases: []
tags: ["sdlc/discipline", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Discipline"
status: new
level: intermediate
---

# DevOps

> [!abstract] In a nutshell
> A culture and toolset uniting development and operations to ship and run software smoothly.

## What it is
DevOps is a way of working that brings together two groups that used to be separate: *developers* (who write the software) and *operations* (who run the servers and keep things online). The old model was "developers throw finished code over the wall, and operations figure out how to run it" — which caused finger-pointing whenever something broke. DevOps tears down that wall so the same people, with shared tools and shared responsibility, both build the software and keep it healthy in production.

It is part mindset and part tooling. The mindset is "we own this from idea to running service." The tooling is heavy automation: automated [[Testing]], automated builds, [[CI]] pipelines, monitoring, and [[Infrastructure as Code]] so that deploying and operating software is fast, repeatable, and low-drama.

Think of a restaurant where the chefs also own the dining room. Because the same team cares about both the cooking and the customer's experience, they fix problems quickly instead of blaming "the kitchen" or "the waiters." DevOps gives software teams that same end-to-end ownership.

> [!tip] Why it matters
> - Reduces friction and blame between the people who build software and the people who run it.
> - Speeds up releases, because deployment and recovery are automated rather than manual rituals.
> - Improves reliability: when the same team builds and operates, problems get designed out earlier.

## Example
A practical DevOps setup looks like this in plain terms:

> A developer merges code, an automated pipeline tests and deploys it to production within minutes, and dashboards immediately show whether response times and error rates stayed healthy, all monitored by the same team that wrote the code.

No handoff, no waiting weeks for a separate ops team to schedule a release.

## Diagram
```mermaid
flowchart LR
    Dev[Development] --> Build[Automated build]
    Build --> CI[CI pipeline and tests]
    CI --> Deploy[Automated deploy]
    Deploy --> Ops[Operations]
    Ops --> Monitor[Monitoring]
    Monitor --> Dev
    Dev -.shared ownership.- Ops
```

> [!warning] Common pitfalls
> - Thinking DevOps is just a job title or a single tool, rather than a culture of shared ownership.
> - Buying automation tools but keeping the old "us vs. them" split between dev and ops.
> - Automating deployment while neglecting monitoring, so you ship fast but stay blind to problems.
> - Expecting a full transformation overnight instead of improving collaboration and automation gradually.

## Review
What two formerly separate groups does DevOps unite, and how?::Developers (who write software) and operations (who run it), through shared tools, shared responsibility, and end-to-end ownership instead of "throwing code over the wall." #flashcard
What are the two halves of DevOps?::Part mindset ("we own this from idea to running service") and part tooling (heavy automation: testing, builds, CI pipelines, monitoring, infrastructure as code). #flashcard
Why is "DevOps is just a job title or a single tool" a pitfall?::DevOps is fundamentally a culture of shared ownership; buying tools while keeping the old us-vs-them split between dev and ops misses the point. #flashcard

> [!info]- Learn more
> - [What is DevOps? (AWS)](https://aws.amazon.com/devops/what-is-devops/)
> - [DevOps Culture (Atlassian)](https://www.atlassian.com/devops/what-is-devops/devops-culture)
> - [What is DevOps? (Microsoft Learn)](https://learn.microsoft.com/en-us/devops/what-is-devops)

## Related concepts
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.
- [[Infrastructure as Code]] — Defining servers and infrastructure in version-controlled files instead of clicking dashboards.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
