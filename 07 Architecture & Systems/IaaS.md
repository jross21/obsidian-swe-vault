---
title: "IaaS / PaaS / SaaS"
aliases: ["IaaS / PaaS / SaaS", "IaaS/PaaS/SaaS", "PaaS", "SaaS"]
tags: ["architecture/concept", "type/concept"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# IaaS

> [!abstract] In a nutshell
> Three tiers of cloud service — Infrastructure, Platform, and Software as a Service — that differ by how much the provider manages for you.

## What it is
These three "as a Service" tiers describe how much of the work the cloud provider handles versus how much you handle yourself. With IaaS (Infrastructure as a Service) you rent the raw building blocks — a bare [[Server]], storage, networking — and you install and manage everything on top. With PaaS (Platform as a Service) the provider also manages the operating system and runtime, so you just upload your code and it runs. With SaaS (Software as a Service) you get a finished application you simply log into and use. This is all part of [[Cloud computing]].

The pattern is a steady increase in "managed-ness": IaaS gives you the most control and the most responsibility, SaaS gives you the least of both, and PaaS sits in the middle.

A good analogy is pizza. IaaS is buying flour, sauce, and cheese and baking at home (you control everything). PaaS is a take-and-bake pizza — it's assembled, you just put it in your own oven. SaaS is ordering a delivered pizza — it shows up ready to eat and you do nothing but enjoy it.

> [!tip] Why it matters
> - Frames the core trade-off: how much you manage versus how much the provider manages.
> - Helps you pick the right level of control for your skills, time, and budget.
> - Most modern companies mix all three depending on the task.

## Example
EC2 (IaaS) gives you a blank virtual machine to configure. Heroku (PaaS) lets you push code and runs it for you. Gmail (SaaS) is a finished email app you just sign into.

> [!warning] Common pitfalls
> - Confusing the three — remember the ladder: IaaS = raw infrastructure, PaaS = platform for your code, SaaS = finished software.
> - Assuming "more managed" is always better; less control can mean less flexibility when you hit limits.
> - Forgetting that even with SaaS, your data and how you use the service are still your responsibility.

## Review
What distinguishes IaaS, PaaS, and SaaS from each other?::How much the provider manages — IaaS gives raw infrastructure (most control/responsibility), PaaS manages the OS and runtime, SaaS delivers a finished app (least of both). #flashcard
Give one example of each cloud service tier.::EC2 is IaaS (blank VM to configure), Heroku is PaaS (push code and it runs), and Gmail is SaaS (finished app you just sign into). #flashcard
Why isn't "more managed" always the better choice?::Less control can mean less flexibility, so a more managed tier may not let you adapt when you hit its limits. #flashcard

> [!info]- Learn more
> - [PaaS vs IaaS vs SaaS: What's the difference? - Google Cloud](https://cloud.google.com/learn/paas-vs-iaas-vs-saas)
> - [SaaS, PaaS and IaaS - GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/difference-between-iaas-paas-and-saas/)

## Related concepts
- [[Cloud computing]] — Renting computing resources (servers, storage, databases) over the internet on demand.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
