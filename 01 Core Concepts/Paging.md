---
title: "Paging"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: advanced
---

# Paging

> [!abstract] In a nutshell
> The OS technique of moving fixed-size blocks of memory between RAM and disk to support virtual memory.

## What it is
Paging is the mechanism that makes [[Virtual memory]] practical. The operating system chops memory into small, equal-sized blocks. The blocks of a program's virtual memory are called *pages*, and the matching slots in physical RAM are called *frames*. A typical page is 4 kilobytes. Because every page is the same size, any page can drop into any free frame, so memory doesn't need to be one big contiguous chunk.

The OS keeps a lookup table — the *page table* — that records which virtual page currently lives in which physical frame. When a program touches a page that isn't in RAM, that's a "page fault": the OS grabs the page from disk, loads it into a free frame, updates the table, and the program continues as if nothing happened.

Think of a library with limited shelf space. Books (pages) you're actively reading sit on the shelves (RAM frames). Books you haven't opened in a while get moved to the basement archive (disk). A catalog (the page table) tracks where each book is, so when you ask for one in the basement, a librarian fetches it onto a shelf for you.

> [!tip] Why it matters
> - It eliminates external fragmentation: fixed-size frames mean memory never gets carved into awkward leftover gaps.
> - It lets programs use more memory than physically exists by keeping idle pages on disk.
> - It enables per-page protection and sharing, which the [[Kernel]] uses for security and efficiency.

## Example
A program accesses virtual address in page 7. The page table shows page 7 isn't in RAM — a page fault. The OS reads page 7 from disk into frame 3, records "page 7 -> frame 3," and resumes the instruction. Next time, the access is instant because it's already mapped.

## Diagram
```mermaid
flowchart LR
    V[Virtual page 7] --> PT[Page table lookup]
    PT -->|mapped| F[RAM frame 3]
    PT -->|not in RAM: page fault| DK[Load from disk]
    DK --> F
```

> [!warning] Common pitfalls
> - Confusing pages (virtual blocks) with frames (physical RAM slots); they are the same size but live in different places.
> - Thrashing: if too many programs need too much memory, the OS spends all its time swapping pages instead of doing work.
> - Assuming a page fault is an error; most page faults are normal and simply trigger a load from disk.
> - Thinking smaller pages are always better; tiny pages mean huge page tables, while large pages can waste space.

## Review
What is a page versus a frame::A page is a fixed-size block of virtual memory; a frame is the same-size slot in physical RAM. #flashcard
What is a page fault::When a program accesses a page not currently in RAM, triggering a load from disk. #flashcard
How does paging avoid external fragmentation::By using equal-sized blocks, so any page fits in any free frame. #flashcard

## Related concepts
- [[Virtual memory]] — the abstraction that paging implements.
- Address space — divided into pages for management.
- [[Kernel]] — the OS component that handles page faults and the page table.
- RAM — holds the frames that pages are loaded into.
- Cache — a related idea of keeping hot data in faster storage.

> [!info]- Learn more
> - [Memory paging - Wikipedia](https://en.wikipedia.org/wiki/Memory_paging)
> - [Paging - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/paging-in-operating-system/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
