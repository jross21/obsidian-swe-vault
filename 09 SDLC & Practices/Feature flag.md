---
title: "Feature flag"
aliases: []
tags: ["sdlc/operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "Operations"
status: new
level: intermediate
---

# Feature flag

> [!abstract] In a nutshell
> A switch in code that turns a feature on or off without redeploying, used for safe, gradual rollouts.

## What it is
A feature flag (also called a feature toggle) is a setting in your code that decides whether a particular feature is active. In practice it is usually a simple `if` check: if the flag is on, run the new code; if it is off, fall back to the old behaviour. The key point is that you can change the flag's value at runtime, without shipping new code or redeploying.

This separates two things that normally happen together: deploying code and releasing a feature. You can merge unfinished work behind a turned-off flag, deploy it safely, and switch it on later — for everyone, or for just a few users.

It is like the master light switches in a house. The wiring (your code) is already installed in every room, but you decide which lights are actually on. You can light up one room for a guest, dim another, or kill the power to a faulty fixture instantly — all without rewiring anything.

> [!tip] Why it matters
> - **Decouple deploy from release:** ship code now, turn it on whenever you choose.
> - **Instant kill switch:** disable a broken feature in seconds instead of rolling back a deploy.
> - **Targeted rollouts:** enable a feature for internal testers, beta users, or a percentage of traffic.
> - **Enables Trunk-based development and A/B testing:** merge often and compare variations safely.

## Example
```javascript
if (featureFlags.isEnabled("new-checkout", user)) {
  showNewCheckout();   // new code path
} else {
  showOldCheckout();   // safe fallback
}
```
Flipping the `new-checkout` flag in a dashboard changes which checkout users see, with no redeploy.

## Diagram
```mermaid
flowchart TD
  Req[User request] --> Flag{Flag on?}
  Flag -->|yes| New[New feature code]
  Flag -->|no| Old[Existing behavior]
  Cfg[Flag config / dashboard] -.controls.-> Flag
```

> [!warning] Common pitfalls
> - **Flag debt:** old flags that are never removed pile up and clutter the code.
> - **Combinatorial complexity:** many flags interacting create paths nobody fully tested.
> - **Testing gaps:** both the on and off paths need testing, not just the new one.
> - Hard-coding sensitive logic in flags or leaving stale flags that hide dead code.

## Review
What problem does a feature flag solve that a normal deploy does not?::It lets you turn a feature on or off at runtime without redeploying, decoupling deployment from release. #flashcard
What is a "kill switch" in the context of feature flags?::A flag used to instantly disable a problematic feature in production without rolling back a deploy. #flashcard
What is "flag debt"?::The accumulation of old, unused feature flags that should have been removed but clutter the codebase. #flashcard

## Related concepts
- [[Canary release]] — feature flags often control which users get the canary.
- A/B testing — flags route users into different variants for comparison.
- Trunk-based development — merge unfinished work safely behind a flag.
- Continuous deployment — flags make frequent deploys safer.
- Configuration — flags are a form of runtime configuration.

> [!info]- Learn more
> - [Feature Toggles (aka Feature Flags) — Martin Fowler](https://martinfowler.com/articles/feature-toggles.html)
> - [Feature toggle (Wikipedia)](https://en.wikipedia.org/wiki/Feature_toggle)
> - [Feature Flags 101: Use Cases, Benefits, and Best Practices (LaunchDarkly)](https://launchdarkly.com/blog/what-are-feature-flags/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
