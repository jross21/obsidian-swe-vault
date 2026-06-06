---
title: "Breakpoint"
aliases: []
tags: ["dev-tooling/tool", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# Breakpoint

> [!abstract] In a nutshell
> A marked spot where the debugger pauses execution so you can inspect what's happening.

## What it is
A breakpoint is a flag you place on a specific line of code that tells the [[Debugger]] to stop the program right there. Instead of running from start to finish in a blink, the program freezes the moment it reaches that line, and you get to look around: what values do the [[Variable|variables]] hold? Which path did the code take to get here?

Think of it like a pause button on a movie. If you want to study exactly how a magic trick is done, you don't watch at full speed — you pause on the key frame and examine every detail. A breakpoint does the same for your code: it pauses on the frame you care about so you can study the state of the program.

You set breakpoints in your editor or [[IDE]] (usually by clicking next to the line number), then run the program in "debug" mode. When execution hits the line, everything halts and waits for you.

> [!tip] Why it matters
> - It lets you freeze a program at exactly the right moment to inspect its state, instead of guessing what went wrong.
> - It's far more precise than scattering print statements everywhere — you can step line by line from the pause point.
> - It's the core technique behind interactive [[Debugging]], helping you catch the moment a [[Bug]] appears.

## Example
In VS Code, you click in the margin to the left of a line and a red dot appears — that's your breakpoint:

```python
def divide(a, b):
    result = a / b   # ← set a breakpoint here
    return result
```

When you run in debug mode and call `divide(10, 0)`, the program pauses on that line so you can see that `b` is `0` before the crash happens.

> [!warning] Common pitfalls
> - Forgetting to run in *debug* mode — a normal run ignores breakpoints entirely.
> - Setting a breakpoint on a line that never actually runs (e.g. inside an `if` that's never true), then wondering why it never pauses.
> - Leaving breakpoints scattered around and getting confused later — clean them up when you're done.
> - Expecting a breakpoint to pause every iteration of a fast loop manually; for that, a conditional breakpoint (pause only when a condition is true) is usually what you want.

## Review
What does setting a breakpoint on a line of code do?::It tells the debugger to halt the program when execution reaches that line, so you can inspect the variables and the path the code took to get there. #flashcard
Why might a breakpoint never pause your program even when set correctly?::You may not be running in debug mode (a normal run ignores breakpoints), or the line never actually executes (e.g. inside an `if` that's never true). #flashcard
When is a conditional breakpoint the right tool?::When you only want to pause under a specific condition — for example, on a particular iteration of a fast loop — rather than every time the line runs. #flashcard

> [!info]- Learn more
> - [Debug code with Visual Studio Code](https://code.visualstudio.com/docs/debugtest/debugging)
> - [Use the right type of breakpoint | Microsoft Learn](https://learn.microsoft.com/en-us/visualstudio/debugger/using-breakpoints?view=vs-2022)

## Related concepts
- [[Debugger]] — A tool that pauses running code so you can inspect values step by step.
- [[Debugging]] — The process of finding, understanding, and fixing bugs.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
