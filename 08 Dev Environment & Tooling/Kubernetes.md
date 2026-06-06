---
title: "Kubernetes (K8s)"
aliases: ["K8s", "Kubernetes (K8s)"]
tags: ["dev-tooling/product", "type/tool", "topic/devops"]
category: "Dev Environment & Tooling"
sub-category: "Product"
status: new
level: advanced
---

# Kubernetes

> [!abstract] In a nutshell
> A system that automatically deploys, scales, and manages many containers running across a fleet of machines.

## What it is
Running one [[Container]] is easy. Running hundreds of them across many servers — keeping them healthy, restarting the ones that crash, and adding more when traffic spikes — is hard. **Kubernetes** (often shortened to "K8s") is the system that handles all of that for you automatically.

You tell Kubernetes what you want — for example, "always keep five copies of this service running" — and it makes that happen and keeps it true. If a container dies, it starts a replacement. If demand grows, it can launch more. If a whole machine fails, it shifts the work elsewhere. This kind of automatic management is called [[Orchestration]].

Think of Kubernetes as an air-traffic controller for containers. Individual planes (containers) can fly themselves, but someone needs to decide where each one lands, reroute around problems, and keep the whole airspace running smoothly. That coordinator is Kubernetes.

> [!tip] Why it matters
> - It runs containerized apps reliably at scale, far beyond what a person could manage by hand.
> - It's central to cloud-native work and to architectures built from [[Microservices]].
> - It heals itself: crashed containers restart and traffic reroutes without human babysitting.

## Example
Telling Kubernetes to run three copies of an app:
```bash
kubectl scale deployment my-app --replicas=3
```
Kubernetes will start (or stop) containers until exactly three are running, and keep it that way.

> [!warning] Common pitfalls
> - Reaching for Kubernetes on a tiny project — it's powerful but complex, and often overkill for a small app.
> - Thinking it replaces [[Docker]]: Kubernetes manages containers that tools like Docker build and run.
> - Underestimating the learning curve; its many moving parts (pods, services, deployments) take real time to grasp.

## Review
What core problem does Kubernetes solve that running a single container does not?::Running hundreds of containers across many servers — keeping them healthy, restarting crashed ones, and scaling with traffic — which Kubernetes automates for you. #flashcard
How does Kubernetes "self-heal" a deployment?::You declare a desired state (e.g. five copies running) and Kubernetes continuously reconciles to it: restarting crashed containers and shifting work off failed machines. #flashcard
Why is it wrong to say Kubernetes replaces Docker?::Kubernetes manages and orchestrates containers, while tools like Docker build and run them — they operate at different layers. #flashcard

> [!info]- Learn more
> - [Kubernetes Overview | Kubernetes Docs](https://kubernetes.io/docs/concepts/overview/)
> - [Learn Kubernetes Basics | Kubernetes Docs](https://kubernetes.io/docs/tutorials/kubernetes-basics/)

## Connections
prerequisite:: [[Container]], [[Docker]]

## Related concepts
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.
- [[Docker]] — The leading tool for building and running containers.
- [[Microservices]] — An app split into many small, independent services that talk over a network.
- [[Orchestration]]

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
