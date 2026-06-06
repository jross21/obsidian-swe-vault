---
title: "Debugger"
aliases: []
tags: ["dev-tooling/tool", "type/tool", "topic/testing"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# Debugger

> [!abstract] In a nutshell
> A tool that pauses running code so you can inspect values and walk through it step by step.

## What it is
A **debugger** lets you freeze your program in mid-run and look inside it. Instead of guessing why something went wrong, you can stop at any line, see exactly what every [[Variable]] holds at that moment, and then step forward one line at a time to watch how things change.

This is far more powerful than scattering print statements through your code and re-running it. With a debugger you set a [[Breakpoint]] — a marked spot where execution pauses — and the program halts there so you can poke around. You can inspect, step over functions, or step into them to go deeper.

Think of it like pausing a movie and examining a single frame. You can study exactly what's on screen, rewind your understanding, and then advance frame by frame to catch the precise moment something goes wrong — instead of watching the whole thing at full speed and missing it.

> [!tip] Why it matters
> - It's the most effective way to understand and fix tricky bugs.
> - It shows the program's real state instead of forcing you to guess from the outside.
> - It's built into most modern tools, so a good [[IDE]] usually has one ready to go.

## Example
A breakpoint set in code so the debugger pauses there:
```python
def total(items):
    sum = 0
    for item in items:
        breakpoint()   # execution pauses here so you can inspect `sum` and `item`
        sum += item.price
    return sum
```
When this runs, the program stops at `breakpoint()` and hands you an interactive prompt to examine the current values.

> [!warning] Common pitfalls
> - Reaching for print statements out of habit when a debugger would find the problem faster.
> - Forgetting to remove leftover breakpoints before shipping code.
> - Stepping past the actual bug because you're moving through code on autopilot instead of reading each value.

## Review
What can you do with a debugger that print statements can't?::Freeze the program mid-run at a breakpoint, inspect exactly what every variable holds at that moment, and step forward one line at a time to watch state change. #flashcard
What's the difference between "step over" and "step into" a function?::Step over executes the function and moves to the next line; step into descends inside the function to debug it line by line. #flashcard
Why are debuggers usually quick to start using in modern setups?::They're built into most tools, so a good IDE typically has one ready to go. #flashcard

> [!info]- Learn more
> - [Debug code with Visual Studio Code](https://code.visualstudio.com/docs/debugtest/debugging)
> - [Overview of the debugger | Microsoft Learn](https://learn.microsoft.com/en-us/visualstudio/debugger/debugger-feature-tour?view=vs-2022)

## Related concepts
- [[Debugging]] — The process of finding, understanding, and fixing bugs.
- [[Breakpoint]] — A marked spot where the debugger pauses execution.
- [[IDE]] — An app combining a code editor, debugger, and tools in one place.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
