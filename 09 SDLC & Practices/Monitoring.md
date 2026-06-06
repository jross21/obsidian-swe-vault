---
title: "Monitoring / observability"
aliases: ["Monitoring / observability", "observability"]
tags: ["sdlc/practice", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Practice"
status: new
level: intermediate
---

# Monitoring

> [!abstract] In a nutshell
> Tracking a live system's health, performance, and errors.

## What it is
Monitoring is keeping a constant eye on software that's running in [[Production]] — measuring things like how fast it responds, how many requests it's handling, how much memory it's using, and how often it throws errors. Tools collect these numbers continuously and display them on dashboards or fire off alerts when something looks wrong.

A closely related idea is observability: not just knowing *that* something broke, but having enough data ([[Log]] entries, metrics, traces) to figure out *why*. Good monitoring tells you the patient has a fever; good observability helps you diagnose the cause.

Think of it like the dashboard in a car. The speedometer, fuel gauge, and warning lights don't drive the car for you, but they tell you at a glance whether everything's fine — and a blinking oil light warns you of trouble before the engine actually seizes.

> [!tip] Why it matters
> - Lets you catch and diagnose problems before users complain — or before a small issue becomes an outage.
> - Tells you whether a recent [[Deployment]] made things better or worse, so you know when to [[Rollback]].
> - Reveals trends over time (slowly rising response times, growing error rates) that you'd never notice by eye.
> - Alerts wake the right person at the right moment instead of relying on luck.

## Example
A dashboard tracks error rate, and an alert rule watches for trouble:

```
ALERT if error_rate > 5% for 2 minutes
  -> page the on-call engineer
```

When a bad release pushes errors past the threshold, the engineer gets notified within minutes instead of hearing about it from frustrated users hours later.

> [!warning] Common pitfalls
> - Setting up so many alerts that they become noise and people start ignoring them ("alert fatigue").
> - Monitoring servers but not the actual user experience — the machine looks fine while the app feels broken.
> - Collecting metrics but never looking at them until after something has already gone wrong.
> - Confusing logging with monitoring — a [[Log]] records events, but you still need something watching and summarizing them.

## Review
How does observability differ from basic monitoring?::Monitoring tells you *that* something broke; observability gives you enough data (logs, metrics, traces) to figure out *why*. #flashcard
What is "alert fatigue" and why is it a pitfall?::Setting up so many alerts that they become noise and people start ignoring them, so real problems get missed. #flashcard
How does monitoring relate to deciding whether to roll back?::It tells you whether a recent deployment made things better or worse, signaling when a rollback is needed. #flashcard

> [!info]- Learn more
> - [The Three Pillars of Observability (CrowdStrike)](https://www.crowdstrike.com/en-us/cybersecurity-101/observability/three-pillars-of-observability/)
> - [The 3 pillars of observability: logs, metrics, and traces (Elastic)](https://www.elastic.co/blog/3-pillars-of-observability)

## Related concepts
- [[Log]] — Recording events and messages as a program runs.
- [[Production]] — The live environment real users actually use.
- [[DevOps]] — A culture and toolset uniting development and operations to ship and run software smoothly.

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
