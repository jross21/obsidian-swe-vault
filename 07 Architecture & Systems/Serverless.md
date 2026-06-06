---
title: "Serverless"
aliases: []
tags: ["architecture/pattern", "type/concept", "topic/devops"]
category: "Architecture & Systems"
sub-category: "Pattern"
status: new
level: intermediate
---

# Serverless

> [!abstract] In a nutshell
> Running your code in the cloud without managing any servers yourself, paying only for each time it actually runs.

## What it is
"Serverless" is a bit of a misleading name — there are still servers. The point is that you don't have to think about them. You just hand your code to a [[Cloud computing]] provider, and they run it for you whenever it's needed, automatically handling the machines, scaling, and maintenance behind the scenes.

You also only pay for what you use. Instead of renting a server that runs 24/7 whether or not anyone's using it, you pay per execution — often fractions of a cent per run. If nobody triggers your code, you pay nothing.

It's like taking a taxi instead of owning a car. With your own car you pay for it constantly — insurance, parking, maintenance — even when it sits idle in the driveway. With a taxi, you pay only for the rides you take, and you never worry about the engine. Serverless is the taxi: the provider owns and maintains the "vehicle," you just pay per trip.

> [!tip] Why it matters
> - Cheap for spiky or occasional workloads — you don't pay for idle time.
> - Auto-scaling is built in: if 10,000 requests arrive at once, the provider spins up capacity automatically.
> - Great fit for event-driven jobs (resize an image when uploaded, send an email when an order is placed) without running a constant server.

## Example
A classic serverless function on AWS Lambda — it runs only when triggered:

```python
def handler(event, context):
    name = event.get("name", "world")
    return {"statusCode": 200, "body": f"Hello, {name}!"}
```

You upload this function and forget about it. Each time something calls it, AWS runs it, charges you for those milliseconds, and shuts it back down. This is a form of [[FaaS]].

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Idle
    Idle --> ColdStart: request arrives
    ColdStart --> Running: container booted
    Idle --> Running: warm container
    Running --> Idle: finished, billed per ms
    Idle --> [*]: scaled to zero
```

> [!warning] Common pitfalls
> - "Cold starts": a function that hasn't run recently can be slow on its first call while the provider boots it up.
> - It can get expensive at very high, steady traffic — at that point a normal always-on server is often cheaper.
> - Hard limits on run time and memory mean it's a poor fit for long-running or heavy jobs.
> - Easy to end up with vendor lock-in, since each provider's serverless setup is a bit different.

## Review
Why is "serverless" a misleading name?::There are still servers — you just don't manage them; the cloud provider runs your code on demand and handles the machines, scaling, and maintenance behind the scenes. #flashcard
How does serverless billing differ from renting a normal server?::You pay per execution (often fractions of a cent per run) instead of paying 24/7 for an always-on machine, so idle code costs nothing. #flashcard
What is a "cold start" in serverless?::When a function hasn't run recently, its first call can be slow because the provider has to boot up a container before executing the code. #flashcard

> [!info]- Learn more
> - [What is Serverless Computing? (AWS)](https://aws.amazon.com/what-is/serverless-computing/)
> - [AWS Lambda (Wikipedia)](https://en.wikipedia.org/wiki/AWS_Lambda)
> - [Serverless Computing and FaaS Model (GeeksforGeeks)](https://www.geeksforgeeks.org/cloud-computing/serverless-computing-and-faas-model-the-next-stage-in-cloud-computing/)

## Related concepts
- [[Cloud computing]] — Renting computing resources (servers, storage, databases) over the internet on demand.
- [[FaaS]]
- [[Scalability]] — A system's ability to handle growth in load without breaking.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
