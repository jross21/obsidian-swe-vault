---
title: "Debugging"
aliases: []
tags: ["core-concepts/practices", "type/concept", "topic/testing"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Debugging

> [!abstract] In a nutshell
> The process of finding, understanding, and fixing bugs in your code.

## What it is
Debugging is detective work. Something is wrong with the program, and your job is to figure out what, where, and why, then fix it. It's a loop: observe the bad behavior, form a guess about the cause, test that guess, and repeat until you've cornered the real culprit.

The most important and often hardest part is understanding the [[Bug]], not just fixing it. A change that makes the symptom disappear isn't a real fix if you don't know why it worked; the problem will usually return. Good debugging is about building a true mental picture of what the code is actually doing versus what you assumed.

Think of it like finding why a string of holiday lights won't turn on. You don't yank wires at random; you check the plug, then test sections, then narrow down to the one dead bulb. You isolate the problem step by step until the cause is obvious.

> [!tip] Why it matters
> - It's a core daily skill. Developers often spend more time debugging than writing new code.
> - The faster and more systematically you can debug, the more productive you are.
> - Strong debugging skills make you fearless about working in unfamiliar or messy code.

## Example
Pausing the program at a [[Breakpoint]] to inspect what's really happening:

```python
def discount(price, pct):
    result = price - pct      # bug: subtracting a percent, not applying it
    return result             # set a breakpoint here and inspect `result`
```

Stepping through line by line and watching the values reveals that `result` is wrong, pointing you straight to the flawed line.

> [!warning] Common pitfalls
> - Changing code randomly hoping something works, instead of forming and testing a real hypothesis.
> - Fixing the symptom without finding the root cause, so the bug quietly reappears later.
> - Ignoring the [[Stack trace]] or error message, which often tells you exactly where to look.

## Review
What is the core loop of debugging?::Observe the bad behavior, form a guess about the cause, test that guess, and repeat until you've cornered the real culprit. #flashcard
Why is understanding a bug more important than just making the symptom disappear?::If you don't know why a change worked, it isn't a real fix and the problem will usually return. #flashcard
What two things often point you straight to the source of a bug?::The stack trace and the error message. #flashcard

> [!info]- Learn more
> - [Debugging - Wikipedia](https://en.wikipedia.org/wiki/Debugging)
> - [What Is Debugging? (IBM)](https://www.ibm.com/think/topics/debugging)

## Related concepts
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[Breakpoint]] — A marked spot where the debugger pauses execution.
- [[Stack trace]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
