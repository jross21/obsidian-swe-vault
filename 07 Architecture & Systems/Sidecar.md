---
title: "Sidecar"
aliases: []
tags: ["architecture/patterns", "type/concept", "topic/devops", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Patterns"
status: new
level: intermediate
---

# Sidecar

> [!abstract] In a nutshell
> A helper container deployed alongside a main service to add features like logging or proxying.

## What it is
A sidecar is a small helper container that runs right next to your main application container, sharing the same local network and storage. Your main container focuses purely on its business logic; the sidecar handles the supporting chores: shipping logs, exporting metrics, proxying network traffic, or refreshing configuration. Because they sit together, they can talk over `localhost` and read each other's files.

The name comes from a motorcycle sidecar: the little passenger car bolted to the side of a motorbike. The bike (your app) does the driving; the sidecar comes along for the ride and carries extra cargo without changing how the bike works. You can attach or detach it without rebuilding the motorcycle.

The key idea is keeping "cross-cutting concerns" out of your application code. Instead of every service implementing its own logging or TLS, you bolt on a standard sidecar that does it. This is exactly how a [[Service mesh]] injects its proxies.

> [!tip] Why it matters
> - Keeps the main app focused on business logic, free of plumbing code.
> - Reuses one battle-tested helper (logging, proxy) across many different services.
> - Lets you upgrade the helper independently of the app it assists.
> - Works regardless of the app's language, since it runs as a separate process.

## Example
A Kubernetes pod with a main app and a log-shipping sidecar:

```yaml
spec:
  containers:
    - name: app
      image: my-web-app
      volumeMounts: [{name: logs, mountPath: /var/log}]
    - name: log-shipper          # the sidecar
      image: fluent-bit
      volumeMounts: [{name: logs, mountPath: /var/log}]
  volumes:
    - name: logs
      emptyDir: {}
```

Both share the `logs` volume, so the sidecar ships whatever the app writes.

## Diagram
```mermaid
flowchart LR
    subgraph Pod["Kubernetes Pod"]
        App["Main app container"]
        Side["Sidecar container - logging/proxy"]
        App -. shared volume and localhost .- Side
    end
    Side --> Out["Log store / metrics / network"]
```

> [!warning] Common pitfalls
> - Adding sidecars for trivial tasks, multiplying resource use across every pod.
> - Coupling lifecycles badly, so a crashing sidecar takes the main app down or vice versa.
> - Forgetting startup order; the app may start before the sidecar proxy is ready.
> - Resource bloat: one sidecar per pod means its CPU and memory cost is multiplied many times.

## Review
What is a sidecar container?::A helper container that runs alongside the main app in the same pod, handling supporting tasks. #flashcard
Where does the sidecar name come from?::A passenger car bolted onto the side of a motorcycle, carried along without changing the bike. #flashcard
Name a common job for a sidecar.::Log shipping, metrics export, or acting as a network proxy. #flashcard

## Related concepts
- [[Service mesh]] — uses sidecar proxies as its core mechanism.
- [[Microservices]] — the architecture where sidecars shine.
- Containerization — sidecars are deployed as containers.
- [[Separation of concerns]] — the principle a sidecar embodies.
- [[Observability]] — sidecars often handle logs and metrics for it.

> [!info]- Learn more
> - [Kubernetes Sidecar Containers: Practical Guide with Examples — Komodor](https://komodor.com/learn/kubernetes-sidecar-containers-practical-guide-with-examples/)
> - [Kubernetes Sidecar Container — Best Practices and Examples — Spacelift](https://spacelift.io/blog/kubernetes-sidecar-container)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
