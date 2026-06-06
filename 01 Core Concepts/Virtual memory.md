---
title: "Virtual memory"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: advanced
---

# Virtual memory

> [!abstract] In a nutshell
> An abstraction that gives each program its own large, private address space backed by RAM and disk.

## What it is
Virtual memory is a trick the operating system plays so that every program thinks it has a huge, continuous block of memory all to itself — even if the real physical RAM is smaller or shared among many programs. The program uses "virtual addresses," and special hardware in the CPU (the memory management unit) translates those into actual physical locations behind the scenes.

This abstraction does two big things. First, it isolates programs: each one gets its own private Address space, so a bug in one app can't read or scribble over another app's memory. Second, it lets the system pretend there's more memory than physically exists by parking unused chunks on the disk and pulling them back into RAM when needed.

Imagine an enormous office where every worker is handed a personal floor plan numbered "room 1, room 2, room 3…" up to a million. In reality the building has far fewer rooms, and the building manager secretly maps each worker's "room 5" to whatever real room is free — sometimes a real office, sometimes a storage unit in the basement. Each worker happily uses their own clean numbering, unaware of the juggling.

> [!tip] Why it matters
> - It isolates programs from each other, improving security and stability.
> - It lets you run programs larger than physical RAM by spilling to disk.
> - It frees programmers from worrying about exactly where in RAM their data physically lives.

## Example
Two copies of the same program can both use virtual address `0x4000` for their data. The OS maps each one to a different physical RAM location, so they never collide. If RAM fills up, the OS moves a rarely-used page to disk and reloads it later when accessed.

## Diagram
```mermaid
flowchart LR
    subgraph ProgramA
        VA1[Virtual address 0x4000]
    end
    subgraph ProgramB
        VB1[Virtual address 0x4000]
    end
    VA1 --> MMU[MMU translates addresses]
    VB1 --> MMU
    MMU --> R1[RAM frame 12]
    MMU --> D1[Disk swap area]
```

> [!warning] Common pitfalls
> - Confusing virtual memory with "swap" or the page file; swapping to disk is one feature of virtual memory, not the whole thing.
> - Assuming more virtual memory makes things faster; if the system constantly swaps to disk (thrashing), performance collapses.
> - Forgetting that disk is thousands of times slower than RAM, so heavy paging is painful.
> - Thinking each program's addresses are real physical locations — they are translated.

## Review
What illusion does virtual memory give each program::Its own large, private, continuous address space. #flashcard
How can a system run programs bigger than physical RAM::By moving unused memory pages out to disk and back as needed. #flashcard
What hardware translates virtual addresses to physical ones::The memory management unit (MMU) in the CPU. #flashcard

## Related concepts
- [[Paging]] — the technique that moves fixed-size blocks between RAM and disk.
- Address space — the private range of addresses each program sees.
- [[Kernel]] — the OS component that manages virtual memory.
- RAM — the fast physical memory virtual memory maps onto.
- [[Process]] — each gets its own isolated virtual address space.

> [!info]- Learn more
> - [Virtual memory - Wikipedia](https://en.wikipedia.org/wiki/Virtual_memory)
> - [Virtual Address Space - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/virtual-address-space-in-operating-system/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
