---
title: "Auto-scaling"
aliases: []
tags: ["architecture/cloud", "type/concept", "topic/performance", "topic/devops"]
category: "Architecture & Systems"
sub-category: "Cloud"
status: new
level: advanced
---

# Auto-scaling

> [!abstract] In a nutshell
> Automatically adding or removing servers based on current demand to balance cost and performance.

## What it is
Auto-scaling lets a system grow and shrink its computing power on its own, without a human watching the dials. When traffic spikes, it spins up extra servers to handle the load. When traffic drops, it shuts them down so you stop paying for capacity you don't need.

It works by watching metrics, like CPU usage, memory, or number of requests, and comparing them against rules you set. If a metric crosses a threshold (say, CPU above 70%), the system launches more instances. If it falls well below, it removes some. This keeps performance steady during busy periods and keeps bills low during quiet ones.

Think of a coffee shop that magically adds baristas the moment a queue forms and sends them home when it clears. During the morning rush, ten baristas appear; by mid-afternoon, just two remain. You always get served quickly, and the shop never pays ten salaries during a lull.

> [!tip] Why it matters
> - **Performance:** handles traffic spikes so users don't hit a slow or crashed app.
> - **Cost:** you only pay for the capacity you're actually using right now.
> - **Reliability:** can detect and replace unhealthy servers automatically.
> - A core benefit of [[Cloud computing]] and a pillar of Elasticity.

## Example
```yaml
# Simplified auto-scaling rule
metric: cpu_utilization
target: 70%
min_servers: 2
max_servers: 10
# CPU climbs above 70% -> add servers (up to 10)
# CPU drops well below 70% -> remove servers (down to 2)
```
The system keeps CPU near 70% by adding or removing servers within the 2-to-10 range.

## Diagram
```mermaid
flowchart TD
    Monitor["Monitor metrics like CPU"] --> Check{"Above target?"}
    Check -->|Yes, high load| ScaleUp["Add servers"]
    Check -->|No, low load| ScaleDown["Remove servers"]
    ScaleUp --> Monitor
    ScaleDown --> Monitor
```

> [!warning] Common pitfalls
> - Scaling rules that react too fast cause "flapping": constantly adding and removing servers.
> - New servers take time to start, so very sudden spikes can still overwhelm you briefly.
> - Setting `max_servers` too high can lead to a surprise bill during a traffic surge or attack.
> - Auto-scaling compute doesn't help if the real bottleneck is a single shared [[Database]].

## Review
What does auto-scaling adjust, and based on what?::The number of servers, based on current demand and metrics like CPU. #flashcard
What two things does auto-scaling try to balance?::Performance under load and cost during quiet periods. #flashcard
What is server flapping in auto-scaling?::Rapidly adding and removing servers because rules react too aggressively. #flashcard

## Connections
prerequisite:: [[Cloud computing]]

## Related concepts
- Elasticity — the broader ability to grow and shrink with demand
- [[Cloud computing]] — the environment that makes auto-scaling practical
- Load balancing — spreads traffic across the servers auto-scaling provides
- Horizontal scaling — adding more machines, which auto-scaling automates
- Fault tolerance — auto-scaling can replace unhealthy instances

> [!info]- Learn more
> - [What is Amazon EC2 Auto Scaling? - AWS Docs](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html)
> - [Autoscaling - Wikipedia](https://en.wikipedia.org/wiki/Autoscaling)
> - [A Deep Dive into Cloud Auto Scaling Techniques - DigitalOcean](https://www.digitalocean.com/community/tutorials/auto-scaling-techniques-guide)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
