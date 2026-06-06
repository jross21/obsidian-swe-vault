---
title: "Log / logging"
aliases: ["Log / logging", "logging"]
tags: ["dev-tooling/tool", "type/tool", "topic/devops"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# Log

> [!abstract] In a nutshell
> Recording events and messages as a program runs, so you can see what it did later.

## What it is
A log is a running diary your program writes about itself. As the code executes, it jots down notes: "user logged in," "payment succeeded," "couldn't connect to the database." These notes pile up into a log — a timestamped record of what happened, in what order.

Picture an airplane's black box flight recorder. While everything is fine, nobody looks at it. But the moment something goes wrong, that recording is the first thing investigators reach for, because it shows exactly what the system was doing leading up to the problem. Logs play the same role for software.

Logging is simply the act of writing these messages. You add lines to your code that say "record this," and the messages get sent somewhere you can read them later — the screen, a file, or a central log service. Unlike a [[Breakpoint]], which pauses a program so you can poke at it live, logs let you understand a program *after* it has run, even on a server you can't touch directly.

> [!tip] Why it matters
> - It's essential for understanding and troubleshooting live systems, where you can't attach a [[Debugger]] to a running production server.
> - Logs are often your only window into a [[Bug]] that happened to a real user at 3am.
> - They feed into [[Monitoring]] and alerting, so problems can be spotted automatically.
> - Good logs turn "I have no idea what went wrong" into "here's exactly what happened."

## Example
The simplest logging in JavaScript is a single line:

```javascript
console.log("Order received:", orderId);
```

On a server, the same idea scales up: every request might log a line like `2026-06-05 14:02:11 INFO  user=42 path=/checkout status=200`, so you can later trace exactly who did what and when.

> [!warning] Common pitfalls
> - Logging too little ("it just crashed") or too much (millions of noise lines that bury the one that matters).
> - Accidentally logging sensitive data like passwords, tokens, or credit card numbers — a real security risk.
> - Treating `console.log` as a substitute for real [[Debugging]] when stepping through with a debugger would be faster.
> - Forgetting that logs need to be stored and rotated; unbounded logs can fill up a disk and take the server down.

## Review
What role does a log play when something goes wrong on a production server you can't attach a debugger to?::It's often your only window into what happened, like an airplane's black box recorder showing what the system was doing leading up to the problem. #flashcard
Why is logging sensitive data like passwords or tokens a problem?::It creates a real security risk, since those secrets end up stored in plain text wherever the logs are kept. #flashcard
What is the difference between a log and a breakpoint for understanding a program?::A breakpoint pauses a running program to inspect it live, while logs let you understand a program after it has run, even on a server you can't touch. #flashcard

> [!info]- Learn more
> - [Logging Best Practices: 12 Dos and Don'ts (Better Stack)](https://betterstack.com/community/guides/logging/logging-best-practices/)
> - [Writing Best Practices For Application Logs (Heroku Dev Center)](https://devcenter.heroku.com/articles/writing-best-practices-for-application-logs)

## Related concepts
- [[Debugging]] — The process of finding, understanding, and fixing bugs.
- [[Monitoring]] — Tracking a live system's health, performance, and errors.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
