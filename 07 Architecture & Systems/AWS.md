---
title: "AWS / Azure / GCP"
aliases: ["AWS / Azure / GCP", "Azure", "GCP"]
tags: ["architecture/product", "type/concept"]
category: "Architecture & Systems"
sub-category: "Product"
status: new
level: intermediate
---

# AWS

> [!abstract] In a nutshell
> The three major cloud providers — Amazon Web Services, Microsoft Azure, and Google Cloud Platform.

## What it is
AWS, Azure, and GCP are the three biggest companies that rent out computers and software services over the internet. Instead of buying your own physical servers and keeping them in a room somewhere, you log into one of these providers and rent exactly the computing power, storage, and databases you need — turning them on in minutes and paying only for what you use. This is the practical face of [[Cloud computing]].

AWS (Amazon) is the oldest and largest, Azure (Microsoft) is popular with companies that already use Microsoft tools, and GCP (Google) is known for data and machine-learning services. They each offer hundreds of services, but at their core they all do the same thing: let you run your software on someone else's powerful, well-maintained machines.

Think of them like electric utility companies. You don't build a power plant in your backyard to run your toaster — you just plug into the grid and pay your bill. These providers are the "grid" for computing: you plug in your app and pay for the power you draw.

> [!tip] Why it matters
> - Where most modern apps are hosted, so knowing at least one is a valuable, employable skill.
> - They let small teams run global-scale infrastructure without owning any hardware.
> - Choosing a provider affects cost, available services, and which tools your team already knows.

## Example
A startup launches its new app on AWS: it rents a [[Server]] to run the code, a managed database to store user data, and storage for uploaded images — all configured in an afternoon, with no hardware to buy.

> [!warning] Common pitfalls
> - Assuming the cloud is always cheaper — costs can balloon quickly if you leave resources running or pick oversized machines.
> - Thinking the three providers are interchangeable; service names, pricing, and quirks differ a lot.
> - Getting "locked in" by building heavily on one provider's unique services, making it hard to switch later.
> - Forgetting that "the cloud" is just someone else's computer — security and configuration are still your responsibility.

## Review
What do AWS, Azure, and GCP fundamentally provide?::They rent out computing power, storage, and databases over the internet, letting you run software on their well-maintained machines instead of owning hardware. #flashcard
What is each of the big three cloud providers best known for?::AWS is the oldest and largest, Azure suits companies already using Microsoft tools, and GCP is known for data and machine-learning services. #flashcard
Why are the three providers not simply interchangeable?::Their service names, pricing, and quirks differ a lot, and building heavily on one provider's unique services can lock you in. #flashcard

> [!info]- Learn more
> - [AWS vs. Azure vs. Google Cloud: A Complete Comparison - DataCamp](https://www.datacamp.com/blog/aws-vs-azure-vs-gcp)
> - [Comparing AWS, Azure, and GCP - DigitalOcean](https://www.digitalocean.com/resources/articles/comparing-aws-azure-gcp)

## Related concepts
- [[Cloud computing]] — Renting computing resources (servers, storage, databases) over the internet on demand.
- [[Serverless]] — Running code in the cloud without managing servers; you pay per execution.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
