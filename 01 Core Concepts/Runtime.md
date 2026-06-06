---
title: "Runtime / runtime environment"
aliases: ["Runtime / runtime environment", "runtime environment"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: intermediate
---

# Runtime

> [!abstract] In a nutshell
> The software that actually runs your program and provides the services it needs while running.

## What it is
A runtime (or runtime environment) is the surrounding software that takes your program and actually executes it, giving it the things it needs while it runs, like memory management, access to files, and built-in functions. Your code on its own is just text; the runtime is what brings it to life.

Think of a theater production. The script is your code, full of lines and directions, but it doesn't do anything sitting on a page. The runtime is the theater itself: the stage, lighting, sound system, and crew that make the performance actually happen in front of an audience. Without that environment, the script is just words.

The runtime usually includes or works alongside an [[Interpreter]] or a [[Virtual machine]] that carries out the instructions. A familiar example is [[Node.js]], which is a runtime that lets JavaScript run outside the browser. The term "runtime" can also just mean "the time when a program is running," as opposed to when it's being written or compiled.

> [!tip] Why it matters
> - Without a runtime your code is just text; it's where execution actually happens.
> - Provides shared services like memory and input/output, so you don't have to build those from scratch.
> - Determines where your code can run; the same language can target different runtimes for different environments.

## Example
```bash
node app.js   # Node.js (the runtime) executes your JavaScript file
```
Here the Node.js runtime runs JavaScript on a server or your laptop, outside any web browser, providing files, networking, and more.

> [!warning] Common pitfalls
> - Confusing runtime with the [[Compiler]] or build step; building prepares code, while the runtime executes it.
> - Forgetting that "runtime error" means a problem that appears only while running, not when the code is written.
> - Assuming any environment will run your program; you usually need the matching runtime installed first.

## Review
What does a runtime environment provide to a running program?::Shared services like memory management, file and network access, and built-in functions, so your code does not have to build those from scratch. #flashcard
What is the difference between a "runtime error" and a build/compile error?::A runtime error appears only while the program is running, whereas a build error is caught earlier when the code is being prepared or compiled. #flashcard
Why is Node.js described as a runtime rather than just a language tool?::It is the surrounding software that actually executes JavaScript outside the browser, supplying files, networking, and other services. #flashcard

> [!info]- Learn more
> - [Runtime system - Wikipedia](https://en.wikipedia.org/wiki/Runtime_system)
> - [Runtime Environments in Compiler Design - GeeksforGeeks](https://www.geeksforgeeks.org/compiler-design/runtime-environments-in-compiler-design/)
> - [What is runtime? - TechTarget](https://www.techtarget.com/searchsoftwarequality/definition/runtime)

## Related concepts
- [[Interpreter]] — A tool that reads and executes source code line by line at runtime, without a separate compile step.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.
- [[Node.js]] — A runtime that lets JavaScript run outside the browser, e.g.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
