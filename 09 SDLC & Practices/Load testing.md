---
title: "Load testing"
aliases: []
tags: ["sdlc/testing", "type/practice", "topic/performance", "topic/testing"]
category: "SDLC & Practices"
sub-category: "Testing"
status: new
level: intermediate
---

# Load testing

> [!abstract] In a nutshell
> Simulating heavy traffic to see how a system performs under expected and peak demand.

## What it is
Your app might work perfectly when you're the only user, then fall over the moment a thousand people show up at once. Load testing is how you find out *before* that happens. It uses tools to simulate many virtual users hitting your system at the same time, then measures how it responds — how fast, how reliably, and at what point it starts to struggle.

The goal is to answer questions like "Can we handle Black Friday traffic?" or "How many users until response times get unacceptable?" By generating that traffic artificially, you surface bottlenecks — a slow database query, a maxed-out server — in a controlled environment instead of during a real surge.

It's like a stress test for a bridge. Engineers don't wait for rush hour to discover the weight limit; they roll on increasingly heavy trucks and watch where it bends. Load testing rolls more and more simulated users onto your system to see where it bends — so you can reinforce it first.

> [!tip] Why it matters
> - **Avoid outages:** find the breaking point before real traffic does.
> - **Capacity planning:** learn how much hardware you need for expected demand.
> - **Protect [[Latency]]:** ensure response times stay acceptable under peak load.
> - **Confidence for big events:** validate the system before launches, sales, or marketing pushes.

## Example
A k6 script that ramps up to 1,000 virtual users hitting an endpoint:

```javascript
import http from 'k6/http';

export const options = {
  stages: [
    { duration: '2m', target: 1000 },  // ramp up to 1000 users
    { duration: '5m', target: 1000 },  // hold the load
    { duration: '2m', target: 0 },     // ramp back down
  ],
};

export default function () {
  http.get('https://example.com/api/products');
}
```

This simulates a realistic surge and reports response times and error rates as the load climbs.

## Diagram
```mermaid
flowchart LR
    A[Load testing tool] -->|simulated users| B[System under test]
    B --> C[Measure response time]
    B --> D[Measure error rate]
    C --> E{Within targets?}
    D --> E
    E -- Yes --> F[Capacity confirmed]
    E -- No --> G[Find and fix bottleneck]
```

> [!warning] Common pitfalls
> - **Testing against the wrong environment:** results from a tiny test server won't predict production.
> - **Unrealistic traffic patterns:** real users browse, pause, and log in — not just hammer one endpoint.
> - **Confusing load and stress testing:** load tests expected/peak demand; stress tests push *past* the limit to find the breaking point.
> - **Ignoring the database:** the bottleneck is often data access, not the web server.

## Review
What does load testing simulate?::Many virtual users hitting a system at once to measure performance under expected and peak demand. #flashcard
What is the difference between load testing and stress testing?::Load testing checks behavior under expected/peak demand; stress testing pushes beyond limits to find the breaking point. #flashcard
Why test against a production-like environment?::Because results from a small or different setup won't reliably predict real-world performance. #flashcard

## Related concepts
- Performance testing — the broader family load testing belongs to
- [[Latency]] — a key metric load tests watch
- [[Scalability]] — what load testing helps you plan for
- Throughput — how much work the system handles per unit time
- Stress testing — pushing past limits rather than to expected peak

> [!info]- Learn more
> - [Load testing for engineering teams (Grafana k6)](https://k6.io/)
> - [Load Testing Tools Compared (Ranorex)](https://www.ranorex.com/blog/load-testing-tools/)
> - [K6 vs JMeter (Frugal Testing)](https://www.frugaltesting.com/blog/k6-vs-jmeter-a-modern-approach-to-load-testing)

---
*Part of [[SDLC & Practices (MOC)|SDLC & Practices]]*
