---
title: "YAGNI"
aliases: []
tags: ["architecture/principles", "type/concept"]
category: "Architecture & Systems"
sub-category: "Principles"
status: new
level: intermediate
---

# YAGNI

> [!abstract] In a nutshell
> You Aren't Gonna Need It: don't build a feature until it's actually required.

## What it is
YAGNI stands for "You Aren't Gonna Need It." It's a principle from Extreme Programming that says you should only build the functionality you need right now — not the things you think you might need later. As Ron Jeffries, one of XP's founders, put it: "Always implement things when you actually need them, never when you just foresee that you need them."

The idea fights a very natural temptation. While building something, developers often think "I bet we'll want to support X someday, so let me add a hook for it now." YAGNI says: don't. That guessed-at future may never arrive, and meanwhile the extra code adds complexity, bugs, and maintenance cost today.

Imagine building a house and installing wiring for a swimming pool, a wine cellar, and a home cinema "just in case" you ever add them. You pay for all that work up front, it clutters the walls, and you may never build any of those rooms. YAGNI says wire for the pool when you actually decide to build the pool.

> [!tip] Why it matters
> - Saves time and money you'd otherwise spend on features nobody uses.
> - Keeps the codebase smaller and simpler, so it's easier to change.
> - Gets working software into users' hands sooner.
> - Reduces bugs, because code that doesn't exist can't break.

## Example
A developer needs to send email notifications. The over-eager version:

```python
# Building for imagined futures: SMS, push, Slack... none requested yet
class NotificationService:
    def send(self, channel, message): ...  # email, sms, push, slack, fax?

# YAGNI: build only what's needed today
def send_email(to, message): ...
```

If SMS is genuinely needed later, you add it then — guided by real requirements instead of guesses.

## Diagram
```mermaid
flowchart TD
    A[Tempted to add a feature] --> B{Needed right now?}
    B -->|Yes| C[Build it]
    B -->|No, just might need it| D[Skip it for now]
    D --> E[Add later if a real need appears]
```

> [!warning] Common pitfalls
> - Using YAGNI as an excuse for sloppy code — it targets unneeded features, not quality.
> - Forgetting that YAGNI relies on [[Refactoring]]; without it, deferring work can pile up into [[Technical debt]].
> - Misapplying it to genuinely foreseeable, hard-to-change decisions (like database choice).

## Review
- What does YAGNI stand for?::You Aren't Gonna Need It — don't build features until they're actually required. #flashcard
- Which practice must accompany YAGNI to avoid messy code?::Continuous refactoring (plus automated testing). #flashcard

## Related concepts
- [[KISS]] — sibling principle: keep the design as simple as possible.
- Over-engineering — the trap YAGNI helps you avoid.
- [[Refactoring]] — what lets you safely add features later.
- [[Technical debt]] — what accumulates when shortcuts replace real refactoring.

> [!info]- Learn more
> - [You aren't gonna need it — Wikipedia](https://en.wikipedia.org/wiki/You_aren%27t_gonna_need_it)
> - [Yagni — Martin Fowler](https://martinfowler.com/bliki/Yagni.html)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
