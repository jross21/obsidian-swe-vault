---
title: "System call"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: intermediate
---

# System call

> [!abstract] In a nutshell
> The controlled way a program asks the operating system kernel to do something privileged, like read a file.

## What it is
A system call is how a normal program politely requests a service it isn't allowed to do on its own. Reading a file, opening a network connection, creating a new process, or asking for more memory all require touching protected resources — so the program hands the request to the [[Kernel]], which does the privileged work and returns the result.

Programs run in a restricted "user mode" where they can't directly touch hardware. The kernel runs in a powerful "kernel mode." A system call is the official doorway between the two: it briefly switches the CPU into kernel mode, runs the requested operation, then switches back. This boundary is what keeps the whole system safe and stable.

Think of it like ordering at a restaurant kitchen. You (the program) can't walk into the kitchen and cook — that's off-limits. Instead you give your order to the waiter (the system call), who takes it to the chef (the kernel), who prepares it and sends the dish back out. You get what you wanted without ever entering the restricted area.

> [!tip] Why it matters
> - It is the only safe interface between everyday programs and the protected core of the system.
> - It enforces security: the kernel can check permissions before doing anything dangerous.
> - Almost everything useful — files, networking, time, memory — happens through system calls, usually hidden behind friendly library functions.

## Example
```c
// A high-level call like fopen() ultimately triggers the open() system call.
int fd = open("data.txt", O_RDONLY);  // ask the kernel to open a file
char buf[100];
read(fd, buf, 100);                   // ask the kernel to read bytes
close(fd);                            // ask the kernel to release the file
```
Each of `open`, `read`, and `close` crosses from user mode into the kernel and back.

## Diagram
```mermaid
sequenceDiagram
    participant P as Program (user mode)
    participant K as Kernel (kernel mode)
    participant H as Hardware
    P->>K: system call e.g. read()
    Note over K: switch to kernel mode
    K->>H: perform privileged operation
    H-->>K: result
    K-->>P: return result, switch back to user mode
```

> [!warning] Common pitfalls
> - Thinking you call system calls directly; usually a library function wraps them for you.
> - Ignoring that system calls are relatively slow because of the mode switch — making millions of tiny ones hurts performance.
> - Forgetting to check the return value; system calls fail (bad permissions, missing file) and report it via error codes.
> - Confusing a system call with a regular function call — only system calls cross into kernel mode.

## Review
What is a system call::A controlled request from a program to the kernel to perform a privileged operation. #flashcard
What two modes does a system call switch between::User mode and kernel mode. #flashcard
Why are system calls relatively expensive::Each one switches the CPU from user mode into kernel mode and back. #flashcard

## Related concepts
- [[Kernel]] — the part of the OS that handles system calls.
- Operating system — the broader software that exposes system calls.
- [[Process]] — created and managed via system calls.
- [[Virtual memory]] — allocated to programs through system calls.
- [[API]] — system calls are the OS's low-level interface to programs.

> [!info]- Learn more
> - [System Call - GeeksforGeeks](https://www.geeksforgeeks.org/operating-systems/introduction-of-system-call/)
> - [What is a System Call? - JumpCloud](https://jumpcloud.com/it-index/what-is-a-system-call)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
