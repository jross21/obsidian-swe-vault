---
title: "Deno"
aliases: []
tags: ["runtimes-build/runtime", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Runtime"
status: new
level: intermediate
---

# Deno

> [!abstract] In a nutshell
> A modern, secure [[JavaScript]]/[[TypeScript]] [[Runtime]] built by the original creator of [[Node.js]].

## What it is
Deno is a program that runs [[JavaScript]] and [[TypeScript]] code outside the browser, much like [[Node.js]] does. What makes it notable is who made it and why: it was created by the same person who started [[Node.js]], who later listed the things he wished he'd done differently the first time. Deno is his attempt at a cleaner do-over.

Two things stand out. First, it runs [[TypeScript]] directly, with no separate setup step. Second, it is secure by default: a program can't read your files, reach the network, or touch your system unless you explicitly grant it permission.

Imagine moving into a brand-new house designed by someone who'd lived in an older one for years. They kept the good ideas and fixed the annoying ones — better wiring, locks on the right doors by default. Deno is that "second house" for the JavaScript runtime world.

> [!tip] Why it matters
> - It is a cleaner, more modern alternative to [[Node.js]] for people starting fresh.
> - Built-in [[TypeScript]] support means less configuration before you can write typed code.
> - Its security-by-default model limits the damage a sloppy or malicious package can do.

## Example
Running a script with Deno, where network access must be granted on purpose:

```bash
deno run --allow-net server.ts
```

Without the `--allow-net` flag, the same program simply cannot reach the internet — Deno blocks it until you say it's allowed.

> [!warning] Common pitfalls
> - Expecting every [[Node.js]] package to work unchanged — compatibility has improved a lot but isn't total.
> - Forgetting the permission flags and then being confused when a script "can't" read a file or use the network.
> - Assuming Deno has replaced [[Node.js]] — Node is still far more widely used in real-world projects.

## Review
What makes Deno "secure by default"?::A program can't read files, reach the network, or touch the system unless you explicitly grant permission with flags. #flashcard
What advantage does Deno offer for TypeScript?::It runs TypeScript directly with no separate setup or build step. #flashcard
Who created Deno and why?::The original creator of Node.js, as a cleaner do-over fixing things he wished he'd done differently. #flashcard

> [!info]- Learn more
> - [Welcome to Deno](https://docs.deno.com/runtime/)
> - [Security and permissions - Deno docs](https://docs.deno.com/runtime/fundamentals/security/)

## Related concepts
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.
- [[TypeScript]] — JavaScript with added static types that catch errors before running.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
