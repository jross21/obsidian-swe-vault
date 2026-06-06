---
title: "Scheduler"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: advanced
---

# Scheduler

> [!abstract] In a nutshell
> The operating-system component that decides which process or thread gets to run on the CPU, and for how long.

## What it is
Your computer seems to run many programs at once, but a single CPU core can only execute one stream of instructions at any instant. The **scheduler** is the part of the operating system that creates the illusion of simultaneity by rapidly switching the CPU between all the runnable [[Process]]es and [[Thread]]s, giving each a small slice of time.

The scheduler keeps track of which tasks are **ready** to run, which are **blocked** (waiting for something like a disk read or network reply), and which is currently running. Every so often it pauses the running task, saves its state, picks the next one based on its rules, and resumes that one. This switch is called a **context switch**. Different scheduling strategies exist, such as round-robin (everyone takes turns) and priority-based (important tasks go first).

Picture a teacher running a classroom where every student wants to ask a question but there is only one teacher. The teacher is the scheduler: deciding who gets attention next, for how long, and making sure no one is ignored forever, while keeping the whole class moving.

> [!tip] Why it matters
> - It is why your music keeps playing while you compile code and browse the web on one machine.
> - Scheduling choices directly affect responsiveness (does the UI feel snappy?) and throughput (how much total work gets done).
> - Understanding it helps explain latency spikes, **starvation** (a task that never gets to run), and CPU-bound versus I/O-bound behavior.

## Example
Round-robin scheduling with a 10 ms time slice, three ready tasks:

```text
Time:  0----10----20----30----40----50 ms
CPU:   [ A ][ B ][ C ][ A ][ B ][ C ] ...
```
Each task runs for one slice, then the scheduler preempts it and moves to the next, cycling through all of them so none is left waiting too long.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Ready
    Ready --> Running: scheduler picks task
    Running --> Ready: time slice expires
    Running --> Blocked: waits for I/O
    Blocked --> Ready: I/O completes
    Running --> [*]: task finishes
```

> [!warning] Common pitfalls
> - Assuming higher priority always means faster; aggressive priorities can starve lower-priority tasks entirely.
> - Forgetting that context switches have a cost; switching too often wastes CPU on bookkeeping rather than real work.
> - Confusing the OS scheduler with application-level job schedulers (like cron or a task queue); they solve similar problems at different layers.

## Review
What does a scheduler decide?::Which ready process or thread runs on the CPU next, and for how long. #flashcard
What is a context switch?::Saving the state of the current task and loading another so the CPU can switch between them. #flashcard
What is starvation in scheduling?::When a task never gets CPU time because others keep being chosen ahead of it. #flashcard

## Related concepts
- [[Process]] — a running program the scheduler allocates CPU time to
- [[Thread]] — the smaller unit of execution often scheduled directly
- [[Concurrency]] — the multitasking illusion the scheduler enables
- Operating system — the system the scheduler is a core part of
- Context switch — the act of swapping one task for another on the CPU

> [!info]- Learn more
> - [Operating Systems: CPU Scheduling (University of Illinois Chicago)](https://www.cs.uic.edu/~jbell/CourseNotes/OperatingSystems/5_CPU_Scheduling.html)
> - [Thread Scheduling (GeeksforGeeks)](https://www.geeksforgeeks.org/operating-systems/thread-scheduling/)
> - [Process/Thread Scheduling (Loyola University Chicago)](https://os.cs.luc.edu/scheduling.html)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
