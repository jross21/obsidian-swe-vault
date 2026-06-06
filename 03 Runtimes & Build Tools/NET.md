---
title: ".NET / CLR"
aliases: [".NET", ".NET / CLR", "CLR"]
tags: ["runtimes-build/runtime", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Runtime"
status: new
level: intermediate
---

# NET

> [!abstract] In a nutshell
> Microsoft's [[Runtime]] and platform for running [[C]] and related languages.

## What it is
.NET is Microsoft's platform for building and running software. At its heart sits the CLR (Common Language Runtime), a [[Runtime]] that executes your compiled code and handles behind-the-scenes chores like managing memory and cleaning up after your program. The most common language used on it is [[C]] (written "C#"), though others can target it too.

The idea is similar in spirit to the [[JVM]]: your code is compiled into an intermediate form, and the CLR runs that form. This means several different languages can all run on the same [[Runtime]] and even work together.

Picture a big, well-equipped workshop run by one company. .NET is the workshop: it supplies the workbench, the tools, the power, and the safety gear. You bring your project — usually written in [[C]] — and the workshop provides everything needed to build and run it. The CLR is the part of the workshop that actually powers the machines.

> [!tip] Why it matters
> - It is the foundation of the Microsoft development ecosystem, widely used in business and Windows software.
> - Modern .NET runs on Windows, Mac, and Linux, not just Windows.
> - It lets multiple languages (like [[C]] and F#) share the same [[Runtime]] and libraries.

## Example
Creating and running a simple .NET app from the command line:

```bash
dotnet new console   # creates a starter C# project
dotnet run           # the CLR compiles and runs it
```

The `dotnet` command handles building your [[C]] code and handing it to the CLR to execute.

> [!warning] Common pitfalls
> - Believing .NET is Windows-only — that was true years ago, but modern .NET is cross-platform.
> - Mixing up the older ".NET Framework" (Windows-only) with the newer "modern .NET" — they share a name but differ.
> - Confusing .NET (the whole platform) with the CLR (the runtime piece inside it) or with [[C]] (just one language that runs on it).

## Review
What is the relationship between .NET and the CLR?::The CLR (Common Language Runtime) is the runtime engine inside the broader .NET platform; .NET is the whole platform, the CLR is the piece that executes compiled code and manages memory. #flashcard
Why can multiple languages like C# and F# run on .NET?::Code is compiled into an intermediate form that the CLR executes, so several languages can target the same runtime and even interoperate. #flashcard
Is modern .NET Windows-only?::No — that was true of the older .NET Framework, but modern .NET is cross-platform and runs on Windows, Mac, and Linux. #flashcard

> [!info]- Learn more
> - [Common Language Runtime (CLR) overview - Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/standard/clr)
> - [Common Language Runtime - Wikipedia](https://en.wikipedia.org/wiki/Common_Language_Runtime)

## Related concepts
- [[C]] — Microsoft's modern, statically typed language, strong for Windows, games (Unity), and web.
- [[Runtime]] — The software that actually runs your program and provides the services it needs while running.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
