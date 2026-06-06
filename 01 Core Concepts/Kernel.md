---
title: "Kernel"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: advanced
---

# Kernel

> [!abstract] In a nutshell
> The core of an operating system that manages hardware, memory, and processes.

## What it is
The kernel is the innermost, most privileged part of an operating system. It sits directly between your programs and the physical hardware — the CPU, memory, disk, and devices — and decides who gets what and when. When an app wants to read a file, use the network, or get more memory, the kernel is the one that actually makes it happen.

Because it has full control over the machine, the kernel runs in a protected, privileged mode that ordinary programs cannot enter. This separation keeps a buggy or malicious app from directly trashing the hardware or another program's data. Apps must politely ask the kernel for privileged actions through a [[System call]].

Think of the kernel as the air-traffic controller of your computer. Planes (programs) can't just land wherever they like; they request a runway, and the controller schedules CPU time, hands out memory, and routes them to devices safely so nobody collides. Everything flows through that central authority.

> [!tip] Why it matters
> - It is the foundation every other piece of software runs on; without it, programs can't touch hardware safely.
> - It enforces isolation and security between programs by managing separate memory spaces.
> - It handles scheduling (who runs next), memory allocation, and device drivers — the unglamorous plumbing that makes a computer usable.

## Example
When you run `cat file.txt`, the program doesn't read the disk itself. It asks the kernel via the `read()` [[System call]]; the kernel checks permissions, fetches the bytes from disk through a driver, and hands them back. The program never touches the hardware directly.

## Diagram
```mermaid
flowchart TD
    A[Applications: browser, editor, games] -->|System calls| K[Kernel]
    K -->|Schedules and allocates| H[Hardware: CPU, RAM, Disk, Devices]
    K --> M[Memory management]
    K --> P[Process scheduling]
    K --> D[Device drivers]
```

> [!warning] Common pitfalls
> - Confusing the kernel with the whole operating system; the OS also includes shells, utilities, and a UI on top.
> - Assuming apps talk to hardware directly — they go through the kernel via system calls.
> - Thinking "kernel panic" means hardware failure; it usually means the kernel hit an unrecoverable software error.
> - Believing a bigger kernel is better; designs range from large monolithic kernels to tiny microkernels, each with trade-offs.

## Review
What is the kernel's main job::To manage hardware, memory, and processes as the core of the operating system. #flashcard
Why does the kernel run in a privileged mode::So it can control hardware safely while keeping ordinary programs from doing so directly. #flashcard
How does an app ask the kernel to do something privileged::Through a system call. #flashcard

## Related concepts
- [[System call]] — the gateway programs use to request kernel services.
- Operating system — the larger software the kernel is the heart of.
- [[Virtual memory]] — a key resource the kernel manages.
- [[Process]] — the running programs the kernel schedules and isolates.
- [[Thread]] — the units of execution the kernel schedules onto the CPU.

> [!info]- Learn more
> - [Kernel (operating system) - Wikipedia](https://en.wikipedia.org/wiki/Kernel_(operating_system))
> - [Kernel in Operating System - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/kernel-in-operating-system/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
