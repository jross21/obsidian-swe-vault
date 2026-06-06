---
title: "Technical debt"
aliases: []
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Technical debt

> [!abstract] In a nutshell
> The future cost you take on when you choose a quick shortcut now instead of building something cleanly.

## What it is
Technical debt is the accumulated price of all the corners you cut while writing software. Every time you slap together a quick fix, skip writing tests, or copy-paste instead of doing it properly, you save time today but make the code a little harder to work with tomorrow. That accumulated difficulty is the "debt."

Like a real loan, technical debt charges interest. The longer you leave a messy shortcut in place, the more it costs you in slower changes, more bugs, and time spent working around it. Eventually you "pay it back" by cleaning the code up, usually through [[Refactoring]].

Think of it like maxing out a credit card to buy something now. You get what you want immediately, but you'll pay more over time, and if you let the balance grow unchecked, the payments can swallow your budget.

> [!tip] Why it matters
> - Too much technical debt slows a whole team down. Simple changes start taking days because the code fights back.
> - Some debt is a smart, deliberate trade-off. Shipping a rough version to hit a deadline can be worth it if you plan to clean up later.
> - The danger is invisible, unmanaged debt that nobody tracks or repays until the codebase becomes painful to touch.

## Example
You hard-code a tax rate to ship a feature on time:

```python
total = price * 1.08   # TODO: pull real tax rate per region
```

It works today, but the moment rates change or you expand to a new region, that shortcut becomes a problem you have to come back and fix.

> [!warning] Common pitfalls
> - Treating all technical debt as "bad." Some is a reasonable, conscious choice; the goal is to manage it, not eliminate it.
> - Taking on debt silently with no comment or ticket, so the team forgets it exists until it bites.
> - Never scheduling time to repay it, letting "we'll fix it later" quietly turn into "we never fix it."

## Review
In the credit-card analogy, what does the "interest" on technical debt represent?::The growing cost of leaving a shortcut in place — slower changes, more bugs, and time spent working around it. #flashcard
Is all technical debt bad?::No — some is a smart, deliberate trade-off (e.g., shipping rough to hit a deadline); the goal is to manage it, not eliminate it. #flashcard
What makes technical debt most dangerous?::Invisible, unmanaged debt that nobody tracks or repays until the codebase becomes painful to touch. #flashcard

> [!info]- Learn more
> - [Technical debt - Wikipedia](https://en.wikipedia.org/wiki/Technical_debt)
> - [Say 'bye' to tech debt (Atlassian)](https://www.atlassian.com/agile/software-development/technical-debt)

## Related concepts
- [[Refactoring]] — Restructuring existing code to make it cleaner without changing what it does.
- [[Code smell]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
