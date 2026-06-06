---
title: "Cloud computing"
aliases: ["Cloud"]
tags: ["architecture/concept", "type/concept", "topic/devops"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Cloud computing

> [!abstract] In a nutshell
> Renting computing resources — servers, storage, databases — over the internet on demand instead of owning them.

## What it is
Cloud computing means that instead of buying and maintaining your own physical machines, you rent them from a provider and use them over the internet. You can spin up a server in minutes, store mountains of data, or run a database, and pay only for what you use, when you use it.

The big shift is from owning to renting. Before the cloud, launching an app meant buying servers, racking them in a room, cooling them, and praying nothing broke at 2 a.m. Now you click a few buttons and the provider handles all the physical hardware, power, and maintenance for you.

It's like electricity from the grid. You don't run a generator in your basement; you just plug in and pay for the power you consume. The utility company handles producing it and keeping the lines up. Cloud computing is computing delivered the same way — as a metered utility you tap into on demand.

> [!tip] Why it matters
> - Lets you scale without buying hardware — grow from one server to a thousand and back down as needed.
> - Turns big upfront costs into pay-as-you-go expenses, which is huge for startups.
> - It's the modern default that powers [[Scalability]], [[Serverless]] computing, and most [[Microservices]] systems.

## Example
The three major cloud providers and what you might rent from them:

```
AWS (Amazon)     ┐
Azure (Microsoft)├─→  servers, databases, storage, AI tools... rented by the hour
GCP (Google)     ┘
```

You can launch a web server on [[AWS]] in a few minutes and shut it down when you're done, paying only for the time it ran.

## Diagram
```mermaid
flowchart LR
    You[Your app] -->|rent on demand| Provider[Cloud provider]
    Provider --> Servers[Servers]
    Provider --> Storage[Storage]
    Provider --> Databases[Databases]
    Provider -->|pay as you go| Bill[Metered bill]
```

> [!warning] Common pitfalls
> - Surprise bills — pay-as-you-go is great until you leave expensive resources running and forget about them.
> - Vendor lock-in: leaning on one provider's special features can make moving away painful and costly.
> - Assuming "the cloud" is automatically more secure — you still have to configure access and permissions correctly.
> - Treating the cloud as someone else's problem; it's still your job to design for failure, since servers in the cloud crash too.

## Review
What is the fundamental shift that cloud computing represents?::Moving from owning and maintaining physical machines to renting computing resources over the internet on demand, paying only for what you use. #flashcard
Why is pay-as-you-go pricing especially valuable for startups?::It turns large upfront hardware costs into metered operating expenses, so you can grow capacity without buying servers in advance. #flashcard
What is a common pitfall of relying heavily on one cloud provider?::Vendor lock-in — leaning on a provider's special features can make migrating away painful and costly. #flashcard

> [!info]- Learn more
> - [What is Cloud Computing? - AWS](https://aws.amazon.com/what-is-cloud-computing/)
> - [Cloud computing - Wikipedia](https://en.wikipedia.org/wiki/Cloud_computing)

## Related concepts
- [[AWS]] — The three major cloud providers (Amazon, Microsoft, Google).
- [[Serverless]] — Running code in the cloud without managing servers; you pay per execution.
- [[IaaS]] — Cloud service tiers: Infrastructure, Platform, or Software as a Service (increasing managed-ness).

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
