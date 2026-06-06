---
title: "Cross-platform"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Cross-platform

> [!abstract] In a nutshell
> Cross-platform software is built once and runs on multiple operating systems or devices, instead of being written separately for each.

## What it is
"Cross-platform" describes software that works across more than one platform — for example, an app that runs on both Android and iPhone, or a program that runs on Windows, macOS, and Linux. A "platform" here means an operating system or type of device.

Normally, each platform speaks its own language and expects software built specifically for it. Cross-platform tools let developers write one shared codebase and have it run in many places. They do this by translating that shared code into something each platform understands, or by running it inside a layer that behaves the same everywhere.

Think of a power adapter for international travel. You pack one device, and the adapter lets it plug into the different sockets you find in each country. Cross-platform development is that adapter for software: one app, many "sockets."

> [!tip] Why it matters
> - Saves time and money — you build and maintain one codebase instead of several.
> - Gives users a consistent experience no matter what device they use.
> - Lets small teams reach Android, iOS, web, and desktop without separate specialists for each.
> - A trade-off: you sometimes give up a little speed or platform-specific polish for that convenience.

## Example
A team uses [[Flutter]] to build a banking app. They write the screens, logic, and styling once. From that single project, they produce an Android app, an iPhone app, and a web version — rather than hiring three separate teams to write three separate apps. Popular cross-platform frameworks include Flutter, React Native, and Ionic.

## Diagram
```mermaid
flowchart TD
    A[One shared codebase] --> B{Cross-platform framework}
    B --> C[Windows]
    B --> D[macOS]
    B --> E[Android]
    B --> F[iOS]
```

> [!warning] Common pitfalls
> - Cross-platform apps can run slightly slower or feel less "native" than apps built for one platform.
> - Deep, platform-specific features sometimes still require custom native code.
> - "Write once, run anywhere" is a goal, not a guarantee — testing on every target platform is still essential.
> - Confusing cross-platform (runs on many systems) with open-source (free to inspect and modify) — they are unrelated ideas.

## Review
What does cross-platform mean?::Software that runs on multiple operating systems or devices from one shared codebase. #flashcard
What is the main benefit of cross-platform development?::Building and maintaining one codebase instead of separate versions for each platform. #flashcard
What is a common trade-off of cross-platform apps?::They may be slightly slower or less polished than fully native apps. #flashcard

## Related concepts
- [[Flutter]] — a popular cross-platform app framework.
- Operating System — the platforms cross-platform software targets.
- [[Framework]] — cross-platform development usually relies on a framework.
- [[Compiler]] — often used to translate shared code for each platform.
- [[Browser]] — itself a cross-platform layer for running web apps.

> [!info]- Learn more
> - [Cross-platform software - Wikipedia](https://en.wikipedia.org/wiki/Cross-platform_software)
> - [What Is Cross Platform Software Development? - Pulsion](https://www.pulsion.co.uk/blog/what-is-cross-platform-software-development/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
