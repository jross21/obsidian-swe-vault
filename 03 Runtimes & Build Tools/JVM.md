---
title: "JVM (Java Virtual Machine)"
aliases: ["Java Virtual Machine", "JVM (Java Virtual Machine)"]
tags: ["runtimes-build/runtime", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Runtime"
status: new
level: advanced
---

# JVM

> [!abstract] In a nutshell
> The [[Virtual machine]] that runs [[Java]] [[Bytecode]], enabling "write once, run anywhere."

## What it is
The JVM, or Java Virtual Machine, is a program that knows how to run [[Java]] code. But it doesn't run the original source code directly. First, [[Java]] is compiled into [[Bytecode]] — a compact, halfway form that isn't human-friendly and isn't quite machine code either. The JVM then reads that [[Bytecode]] and executes it on whatever computer it's installed on.

The clever part is that the same [[Bytecode]] works everywhere there's a JVM. You compile your program once, and it runs on Windows, Mac, or Linux without any changes. That promise is summed up by the slogan "write once, run anywhere."

Think of the JVM like a universal power adapter for travelers. Your laptop charger (the [[Bytecode]]) stays the same, and the adapter handles the differences between wall sockets in each country. You don't need a different charger per country; you need one adapter that bridges the gap. The JVM is that adapter between your program and each operating system.

> [!tip] Why it matters
> - It lets [[Java]], Kotlin, and Scala run on any operating system without recompiling for each one.
> - It frees developers from worrying about the exact hardware or OS their code will land on.
> - It is the foundation of a massive ecosystem in enterprise software and Android development.

## Example
Running a compiled Java program on different systems:

```bash
javac Hello.java   # compiles source into Hello.class (bytecode)
java Hello         # the JVM runs the bytecode
```

That same `Hello.class` file runs unchanged on Windows or Linux — each just needs its own JVM installed.

## Diagram
```mermaid
flowchart LR
    Src[Java source code] -->|javac| BC[Bytecode dot class]
    BC --> JVMW[JVM on Windows]
    BC --> JVMM[JVM on Mac]
    BC --> JVML[JVM on Linux]
    JVMW --> Run[Program runs]
    JVMM --> Run
    JVML --> Run
```

> [!warning] Common pitfalls
> - Thinking the JVM runs `.java` source files directly — it runs the compiled [[Bytecode]] instead.
> - Assuming the JVM is only for [[Java]]; languages like Kotlin and Scala also target it.
> - Forgetting that the JVM itself must be installed on a machine before any [[Bytecode]] can run there.

## Review
Does the JVM run Java source code directly?::No — Java is first compiled into bytecode, and the JVM reads and executes that bytecode. #flashcard
What does "write once, run anywhere" mean for the JVM?::The same bytecode runs on any system that has a JVM installed, with no changes needed per platform. #flashcard
Is the JVM only for Java?::No — languages like Kotlin and Scala also compile to bytecode and target the JVM. #flashcard

> [!info]- Learn more
> - [Write once, run anywhere - Wikipedia](https://en.wikipedia.org/wiki/Write_once,_run_anywhere)
> - [How JVM Works - JVM Architecture - GeeksforGeeks](https://www.geeksforgeeks.org/java/how-jvm-works-jvm-architecture/)

## Connections
prerequisite:: [[Java]]

## Related concepts
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.
- [[Java]] — A mature, statically typed language that runs on the JVM, big in enterprise and Android.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
