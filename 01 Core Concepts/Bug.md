---
title: "Bug"
aliases: []
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Bug

> [!abstract] In a nutshell
> A flaw in software that makes it behave incorrectly or differently from what was intended.

## What it is
A bug is a mistake in the code that causes the program to do the wrong thing. Maybe it crashes, maybe it shows the wrong number, maybe a button does nothing when you click it. Whatever the symptom, a bug is the gap between what the software is supposed to do and what it actually does.

Bugs are not rare accidents; they are a normal, constant part of building software. Even careful, experienced developers write them every day. The job isn't to never create bugs (impossible) but to find and fix them efficiently, which is called [[Debugging]].

Think of a recipe with a typo that says "2 cups of salt" instead of "2 teaspoons." The recipe looks fine at a glance, follows all the right steps, but produces something inedible. The instructions had a flaw, and the result is wrong. That's a bug.

> [!tip] Why it matters
> - Finding and fixing bugs is a huge part of the daily job, often taking more time than writing new code.
> - Bugs caught early (while coding) are far cheaper to fix than ones discovered by users in production.
> - Understanding how bugs creep in helps you write code that has fewer of them.

## Example
A greeting that crashes when the name is blank:

```python
def greet(name):
    return "Hello, " + name.upper()

greet(None)   # crashes — None has no .upper(); the bug is no check for missing input
```

The app works for real names but breaks the moment someone submits a blank one.

> [!warning] Common pitfalls
> - Confusing a bug (code does the wrong thing) with a missing feature (code was never meant to do that yet).
> - "Fixing" the symptom you see without finding the real cause, so the bug pops back up elsewhere.
> - Assuming "it works on my machine" means it's bug-free; many bugs only show up with certain data or an [[Edge case]].

## Review
What is a bug, defined in terms of intent?::The gap between what software is supposed to do and what it actually does. #flashcard
How does a bug differ from a missing feature?::A bug means the code does the wrong thing; a missing feature means the code was never meant to do that yet. #flashcard
Why is fixing the symptom of a bug without finding the root cause risky?::The underlying cause remains, so the bug usually pops back up elsewhere later. #flashcard

> [!info]- Learn more
> - [What is a bug (computer bug)? (TechTarget)](https://www.techtarget.com/searchsoftwarequality/definition/bug)
> - [What are software bugs? Definition, Types & Tools (Sonar)](https://www.sonarsource.com/resources/library/software-bugs/)

## Related concepts
- [[Debugging]] — The process of finding, understanding, and fixing bugs.
- [[Exception]] — A controlled way for code to signal and respond to problems instead of just crashing.
- [[Edge case]] — An unusual or extreme input that can break otherwise-working code.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
