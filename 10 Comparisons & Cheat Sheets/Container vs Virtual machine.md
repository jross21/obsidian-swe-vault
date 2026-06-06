---
title: "Container vs Virtual machine"
tags: ["comparison", "type/comparison", "topic/devops"]
status: new
level: intermediate
---

# Container vs Virtual machine

> A [[Container]] shares the host operating system kernel and isolates only the application, while a [[Virtual machine]] emulates whole hardware and runs its own full operating system.

## TL;DR
Reach for a [[Container]] when you want lightweight, fast, dense app packaging on a shared kernel; reach for a [[Virtual machine]] when you need strong isolation or a different operating system than the host.

## Side by side
| Aspect | [[Container]] | [[Virtual machine]] |
| --- | --- | --- |
| What is isolated | The app and its dependencies | The whole machine |
| Operating system | Shares the host kernel | Bundles its own guest OS |
| Startup time | Seconds or less | Tens of seconds to minutes |
| Resource footprint | Megabytes, lightweight | Gigabytes, heavier |
| Isolation strength | Process-level | Hardware-level, stronger |
| Density per host | Many per machine | Fewer per machine |
| Typical tools | Docker, Kubernetes | VMware, KVM, Hyper-V |

## When to use which
- **Choose [[Container]] when** … you want quick startup, high density, and consistent packaging for microservices and CI pipelines.
- **Choose [[Virtual machine]] when** … you need a different OS, strong tenant isolation, or to run legacy software that expects its own kernel.

## Related
- [[Container]]
- [[Virtual machine]]
- [[Docker]]
- [[Kubernetes]]
- Hypervisor

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
