---
title: "Service mesh"
aliases: []
tags: ["architecture/patterns", "type/concept", "topic/devops", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: advanced
---

# Service mesh

> [!abstract] In a nutshell
> An infrastructure layer that handles service-to-service networking, security, and observability.

## What it is
In a system made of many small services, those services constantly call each other over the network. Each call needs the same boring-but-critical things: retries, timeouts, encryption, load balancing, and metrics. A service mesh moves all of that *out* of your application code and into a shared infrastructure layer.

It usually works by placing a tiny **proxy** next to every service (a [[Sidecar]]). Your service just makes a normal call; the proxy intercepts it and quietly handles encryption, retries, routing, and recording metrics. A central **control plane** configures all those proxies from one place. Tools like Istio and Linkerd implement this pattern.

Picture a big office building where every department needs mail delivered securely, logged, and rerouted if someone is out. Instead of teaching every employee these rules, you hire a uniformed courier (the proxy) who sits at each desk and handles all deliveries by the same playbook. The employees just hand over their mail. A service mesh is that courier system for network traffic.

> [!tip] Why it matters
> - Adds retries, timeouts, and circuit breaking with no application code changes.
> - Encrypts service-to-service traffic automatically (mutual TLS).
> - Gives uniform metrics, logs, and traces across every service for observability.
> - Centralizes traffic rules: canary releases, A/B routing, and traffic shifting.

## Example
With Istio, you can shift traffic between two versions without touching the app:

```yaml
http:
  - route:
      - destination: {host: reviews, subset: v1}
        weight: 90
      - destination: {host: reviews, subset: v2}
        weight: 10   # 10% canary to the new version
```

The proxies enforce the 90/10 split; the calling service is unaware.

## Diagram
```mermaid
flowchart LR
    subgraph PodA["Service A pod"]
        A["Service A"] --> PA["Proxy A"]
    end
    subgraph PodB["Service B pod"]
        PB["Proxy B"] --> B["Service B"]
    end
    PA -->|mTLS, retries, metrics| PB
    CP["Control plane"] -.config.-> PA
    CP -.config.-> PB
```

> [!warning] Common pitfalls
> - Adopting one for a handful of services; the complexity rarely pays off until you have many.
> - Underestimating overhead; each proxy adds latency and uses CPU and memory.
> - Treating it as a silver bullet; it does not fix bad service boundaries.
> - Operational learning curve; debugging traffic now means understanding the mesh too.

## Review
What does a service mesh move out of application code?::Cross-cutting network concerns like retries, timeouts, encryption, load balancing, and metrics. #flashcard
How does a typical service mesh intercept traffic?::Via a sidecar proxy deployed next to each service that handles all its network calls. #flashcard
Name two popular service mesh tools.::Istio and Linkerd. #flashcard

## Related concepts
- [[Sidecar]] — the proxy mechanism a mesh relies on.
- [[Microservices]] — the architecture meshes are built for.
- [[Circuit breaker]] — a resilience feature meshes can provide.
- Load balancing — handled transparently by mesh proxies.
- [[Observability]] — a key benefit a mesh delivers.

> [!info]- Learn more
> - [Service Mesh Explained: When You Actually Need Istio or Linkerd — DEV Community](https://dev.to/instadevops/service-mesh-explained-when-you-actually-need-istio-or-linkerd-3o7h)
> - [Linkerd vs. Istio: 7 Key Differences — Solo.io](https://www.solo.io/topics/istio/linkerd-vs-istio)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
