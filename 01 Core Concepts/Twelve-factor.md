---
title: "Twelve-factor"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Twelve-factor

> [!abstract] In a nutshell
> The twelve-factor app is a set of twelve guidelines for building cloud-friendly web apps that are portable, scalable, and easy to deploy.

## What it is
Twelve-factor (often written "12-factor") is a methodology — a checklist of best practices — for building software that runs well on modern cloud platforms. It was written around 2011 by developers at Heroku who had seen many apps and noticed which design choices made apps easy to deploy, scale, and maintain, and which made them painful.

The twelve factors cover things like: keep one codebase per app under version control; declare your dependencies explicitly; store config in the environment, not the code; treat backing services like databases as attachable resources; build, release, and run in separate stages; run the app as stateless processes; and write logs to a simple output stream. None of the factors are revolutionary on their own, but together they push you toward apps that are clean, disposable, and cloud-ready.

Think of it like a recipe's "mise en place" — the kitchen practice of prepping and organizing every ingredient before you cook. The twelve factors are a set of habits that keep your "kitchen" tidy so that scaling up to feed a crowd, or swapping cooks, never causes chaos.

> [!tip] Why it matters
> - Apps that follow the factors scale horizontally with little extra work.
> - Keeping config and secrets in the environment makes the same code safe to run anywhere.
> - Stateless, disposable processes recover from crashes and restarts cleanly.
> - It is a shared vocabulary teams use when reviewing cloud-native designs.

## Example
A quick taste of three of the twelve factors in practice:

- **Codebase**: one Git repo per app, deployed to dev, staging, and production.
- **Config**: database URL read from an environment variable, never hardcoded.
- **Logs**: the app just prints to standard output; the platform collects and stores it.

These small choices add up to an app that is easy to move between machines and environments.

## Diagram
```mermaid
flowchart TD
    A[Twelve-factor app] --> B[One codebase, version controlled]
    A --> C[Config in environment]
    A --> D[Stateless processes]
    A --> E[Logs to stdout]
    A --> F[Build, release, run separated]
```

> [!warning] Common pitfalls
> - Treating all twelve factors as mandatory law rather than guidelines to weigh against your context.
> - Applying it to software it was never aimed at, like desktop apps or batch data pipelines.
> - Following the letter (config in env vars) while missing the spirit (clean separation of code and config).

## Review
What is the twelve-factor app?::A set of twelve best-practice guidelines for building portable, scalable cloud apps. #flashcard
Where does twelve-factor say config should live?::In the environment, not hardcoded in the code. #flashcard
Who created the twelve-factor methodology?::Developers at Heroku, around 2011. #flashcard

## Related concepts
- [[Config]] — factor three says store config in the environment.
- Environment Variables — the recommended mechanism for config.
- [[Stateless]] — twelve-factor apps run as stateless processes.
- [[Microservices]] — an architecture style that pairs naturally with twelve-factor.

> [!info]- Learn more
> - [The Twelve-Factor App](https://12factor.net/)
> - [Twelve-Factor App methodology - Wikipedia](https://en.wikipedia.org/wiki/Twelve-Factor_App_methodology)
> - [What is Twelve-Factor App - GeeksforGeeks](https://www.geeksforgeeks.org/blogs/what-is-twelve-factor-app/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
