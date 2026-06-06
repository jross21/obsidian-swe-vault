---
title: "Postmortem"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Postmortem

> [!abstract] In a nutshell
> A blameless write-up after an incident that captures what happened and how to prevent it recurring.

## What it is
A postmortem is a document written after something goes wrong — an outage, a major bug, a data loss — that explains what happened, why it happened, and what the team will do so it doesn't happen again. The most important rule is that a good postmortem is blameless: it focuses on the systems and processes that failed, not on punishing the people involved.

Think of it like an aviation accident investigation. When a plane has trouble, investigators don't rush to fire the pilot. They reconstruct the timeline, find the contributing causes, and recommend changes — better checklists, clearer alarms, redundant systems — so every future flight is safer. A software postmortem does the same for an incident.

The blameless part is what makes it work. When people aren't afraid of being blamed, they tell the full, honest story. That honesty is exactly what lets the team find the real root causes and fix them. A typical postmortem includes a summary, a timeline, the impact, the root cause, and a list of action items with owners and due dates.

> [!tip] Why it matters
> - Turns a painful outage into organizational learning, so the same failure doesn't repeat.
> - Blameless culture encourages honesty, which surfaces the true root causes.
> - Produces concrete action items that actually improve the system.
> - Builds psychological safety, making teams more resilient over time.

## Example
A skeleton postmortem might look like:

```text
Title: Checkout outage, 2026-06-03
Summary: Payments failed for 42 minutes due to an expired TLS cert.
Impact: ~8,000 failed checkouts, 1.2% of monthly error budget spent.
Root cause: Cert auto-renewal job silently failed 3 weeks earlier.
Action items:
  - Add alert when any cert is within 14 days of expiry (owner: Sam, due 06-10)
  - Add renewal job to monitored dashboard (owner: Lee, due 06-12)
```

## Diagram
```mermaid
flowchart LR
    A[Incident occurs] --> B[Resolve and stabilize]
    B --> C[Write blameless postmortem]
    C --> D[Timeline, impact, root cause]
    D --> E[Action items with owners]
    E --> F[Fixes prevent recurrence]
```

> [!warning] Common pitfalls
> - Pointing fingers at individuals, which scares people into hiding what really happened.
> - Stopping at "human error" instead of asking what system allowed the mistake.
> - Writing action items with no owner or deadline, so nothing actually gets fixed.
> - Filing the document and never following up on the action items.

## Review
- What is a postmortem?::A blameless write-up after an incident covering what happened and how to prevent it recurring. #flashcard
- Why are postmortems blameless?::So people share the honest, full story, which reveals the true root causes. #flashcard
- What turns a postmortem into real improvement?::Concrete action items with assigned owners and deadlines that get followed up. #flashcard

## Related concepts
- [[Runbook]] — postmortem action items often produce or update runbooks.
- [[Error budget]] — incidents that trigger postmortems consume the error budget.
- Root cause analysis — the investigation technique at the heart of a postmortem.
- [[Chaos engineering]] — proactively finds weaknesses before they need a postmortem.

> [!info]- Learn more
> - [Postmortem Culture (Google SRE Book)](https://sre.google/sre-book/postmortem-culture/)
> - [How to run a blameless postmortem (Atlassian)](https://www.atlassian.com/incident-management/postmortem/blameless)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
