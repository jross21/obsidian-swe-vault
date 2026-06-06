---
title: "Orchestration"
aliases: []
tags: ["dev-tooling/more-concepts", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "More concepts"
status: new
level: advanced
---

# Orchestration

> [!abstract] In a nutshell
> Orchestration is software that automatically deploys, scales, connects, and heals many running pieces of an application so you don't have to manage each one by hand.

## What it is
When an application is made of many small parts, often packaged as [[Container|containers]], someone has to decide where each part runs, how many copies to keep alive, and what to do when one crashes. Orchestration is the tooling that makes all those decisions automatically.

You describe the end state you want, for example "run three copies of the web app and two copies of the worker," and the orchestrator figures out how to make it real. If a copy dies, it starts a new one. If traffic spikes, it adds more. If a whole machine fails, it reschedules the work elsewhere. The best-known tool for this is [[Kubernetes]].

Think of a conductor leading an orchestra. The conductor does not play the instruments; they tell each section when to come in, keep everyone in time, and adjust on the fly if a musician falters. Orchestration software is the conductor, and your containers are the musicians.

> [!tip] Why it matters
> - It removes the manual, error-prone work of placing and restarting services by hand.
> - Self-healing keeps apps running even when individual containers or machines fail.
> - Automatic scaling matches resources to demand, saving money and avoiding outages.
> - It is the backbone of running [[Microservices]] reliably at scale.

## Example
A declarative request telling Kubernetes to always keep three copies of a web app running.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: web-app
spec:
  replicas: 3          # keep 3 copies alive
  template:
    spec:
      containers:
        - name: web
          image: my-web-app:1.0
```

## Diagram
```mermaid
flowchart TD
    A[Desired state: 3 copies] --> B[Orchestrator]
    B --> C[Container 1]
    B --> D[Container 2]
    B --> E[Container 3]
    E -- crashes --> B
    B -- starts replacement --> F[Container 3 new]
```

> [!warning] Common pitfalls
> - Confusing orchestration with Containerization; containers package the app, orchestration runs many of them.
> - Treating Kubernetes as the only option when simpler tools may fit small projects better.
> - Underestimating the steep learning curve and operational overhead of full orchestration.
> - Forgetting that the orchestrator follows your declared state, so a wrong config is followed faithfully.

## Review
What does orchestration automate?::Deploying, scaling, connecting, and healing many running application pieces. #flashcard
What is the most popular container orchestration tool?::Kubernetes. #flashcard
What does self-healing mean in orchestration?::The orchestrator automatically restarts failed containers and reschedules work off dead machines. #flashcard

## Connections
prerequisite:: [[Container]], [[Docker]]

## Related concepts
- [[Kubernetes]] — the industry-standard orchestration platform.
- [[Container]] — the packaged units that orchestration manages.
- Containerization — packaging apps into containers, the step before orchestration.
- [[Microservices]] — the many-small-services style orchestration keeps running.
- [[Docker]] — a common tool for building the containers being orchestrated.

> [!info]- Learn more
> - [Learn Kubernetes Basics (kubernetes.io)](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
> - [Kubernetes 101: Beginner's Guide to Container Orchestration (KodeKloud)](https://kodekloud.com/blog/what-is-kubernetes/)
> - [What is Kubernetes Orchestration? (Mirantis)](https://www.mirantis.com/cloud-native-concepts/getting-started-with-kubernetes/what-is-kubernetes-orchestration/)

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
