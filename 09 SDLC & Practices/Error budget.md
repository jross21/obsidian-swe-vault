---
title: "Error budget"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Error budget

> [!abstract] In a nutshell
> The allowed amount of unreliability before you must stop shipping features and focus on stability.

## What it is
An error budget is the small amount of failure a service is permitted to have. If your reliability target ([[SLO]]) is 99.9% success, then the remaining 0.1% is your error budget — the "allowance" of errors you're allowed to spend over a given period. As long as you stay within that allowance, you're fine. Once you blow through it, you've broken your promise to users.

Think of it like a monthly spending budget. If you earn a fixed amount, you can spend freely until you hit your limit. An error budget works the same way: every outage, bug, or slow response "spends" a bit of the budget. When the budget is healthy, the team can take risks and ship new features fast. When it's running low, they tighten up and prioritize stability.

The clever part is that an error budget turns reliability into a shared, objective decision. Instead of product teams pushing for speed and operations teams pushing for safety, both sides look at the same number. Budget left over? Ship boldly. Budget exhausted? Freeze risky changes until things stabilize.

> [!tip] Why it matters
> - Balances the constant tension between shipping new features and keeping things stable.
> - Gives an objective rule for when to slow down, removing emotional arguments after outages.
> - Aligns product and engineering teams around one shared metric.
> - Encourages 100% is not the goal — a little failure is acceptable, which lets teams move faster.

## Example
For a service with a 99.9% availability [[SLO]] handling 1,000,000 requests in 28 days:

```text
Error budget = (1 - 0.999) x 1,000,000 = 1,000 errors allowed

If 1,000 requests have already failed this period,
the budget is gone -> halt risky releases, focus on reliability.
```

## Diagram
```mermaid
flowchart TD
    A[SLO target, e.g. 99.9%] --> B[Error budget = 100% minus SLO]
    B --> C{Budget remaining?}
    C -->|Yes| D[Ship features freely]
    C -->|No| E[Freeze risky changes, fix stability]
```

> [!warning] Common pitfalls
> - Treating any error as unacceptable — the whole point is that some failure is allowed.
> - Not actually enforcing the policy, so the budget becomes a number nobody acts on.
> - Setting the [[SLO]] too strict, leaving almost no budget and constant freezes.
> - Forgetting that the budget resets each period; it's a rolling allowance, not a lifetime limit.

## Review
- What is an error budget?::The amount of unreliability allowed before you must stop shipping and focus on stability. #flashcard
- How is an error budget calculated?::As 100% minus the SLO target (for example, a 99.9% SLO gives a 0.1% budget). #flashcard
- What happens when the error budget runs out?::The team halts risky releases and prioritizes reliability work until it recovers. #flashcard

## Related concepts
- [[SLO]] — the target that directly determines the size of the error budget.
- [[SLI]] — the measurement used to track how much budget has been spent.
- [[SLA]] — the external promise the budget helps keep you above.
- [[Postmortem]] — often follows a budget-burning incident to learn from it.

> [!info]- Learn more
> - [Embracing Risk (Google SRE Book)](https://sre.google/sre-book/embracing-risk/)
> - [Error Budget Policy (Google SRE Workbook)](https://sre.google/workbook/error-budget-policy/)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
