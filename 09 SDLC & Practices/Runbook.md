---
title: "Runbook"
aliases: []
tags: ["sdlc/sre-and-operations", "type/practice", "topic/devops"]
category: "SDLC & Practices"
sub-category: "SRE & operations"
status: new
level: intermediate
---

# Runbook

> [!abstract] In a nutshell
> A documented set of steps for handling a specific operational task or incident.

## What it is
A runbook is a step-by-step guide that tells someone exactly how to handle a particular situation — like restarting a stuck service, rotating an expired certificate, or responding to a specific alert. Instead of relying on one expert's memory, the knowledge is written down so anyone on the team can follow it, even at 3 a.m. during an outage.

Think of it like the emergency instruction card in the seat pocket of an airplane. When something goes wrong, you don't want people improvising or trying to remember a half-forgotten procedure. You want a clear, scannable checklist: do this, then this, then check that. A runbook is that card for operating software systems.

Good runbooks are tactical and concrete. They favor short steps, exact commands, and decision points ("if the disk is full, do X; otherwise do Y") over long paragraphs. The goal is that a responder can scan it in seconds and act with confidence, reducing both downtime and mistakes made under pressure.

> [!tip] Why it matters
> - Lets anyone — not just the original expert — handle an incident or routine task.
> - Reduces downtime by giving responders a pre-tested plan instead of improvising.
> - Improves consistency, so the procedure is done the same correct way every time.
> - Speeds up on-call and onboarding by capturing tribal knowledge in writing.

## Example
A simple runbook entry for a disk-full alert:

```text
Alert: "Disk usage > 90% on db-host"

1. SSH to the host: ssh ops@db-host
2. Find large files: du -ah /var/log | sort -rh | head -20
3. If old logs > 7 days: run `logrotate --force /etc/logrotate.conf`
4. Re-check usage: df -h /
5. If still > 90%: page the database on-call lead.
```

## Diagram
```mermaid
flowchart TD
    A[Alert or task triggered] --> B[Open matching runbook]
    B --> C[Follow numbered steps]
    C --> D{Resolved?}
    D -->|Yes| E[Close and log outcome]
    D -->|No| F[Escalate per runbook]
```

> [!warning] Common pitfalls
> - Letting runbooks go stale — outdated steps are worse than none in an emergency.
> - Writing long prose instead of scannable, command-by-command steps.
> - Assuming knowledge the reader may not have (missing access details or context).
> - Confusing a runbook (specific, tactical steps) with broad strategy documentation.

## Review
- What is a runbook?::A documented, step-by-step guide for handling a specific operational task or incident. #flashcard
- Why are runbooks valuable during an outage?::They let anyone act quickly with a tested plan, reducing downtime and panic-driven mistakes. #flashcard
- What format works best for runbooks?::Short, scannable steps with exact commands and clear decision points. #flashcard

## Related concepts
- [[Postmortem]] — often produces or updates runbooks as action items.
- On-call — engineers on call rely on runbooks to respond fast.
- Incident management — runbooks are a core tool within incident response.
- [[Chaos engineering]] — testing failures reveals where runbooks are missing.

> [!info]- Learn more
> - [What are runbooks? (incident.io)](https://incident.io/blog/what-are-runbooks)
> - [Incident Response Runbooks: Templates, Examples and Guide (Rootly)](https://rootly.com/incident-response/runbooks)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
