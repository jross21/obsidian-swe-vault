---
title: "Framework"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Framework

> [!abstract] In a nutshell
> A larger, opinionated structure that runs your code within its rules ('inversion of control').

## What it is
A framework is a ready-made skeleton for an entire app. It already has a structure, a flow, and a set of expectations, and you fill in the blanks with your own code. The framework decides the overall shape; you supply the specific details.

The defining trait is "inversion of control." With a plain [[Library]], your code calls the library. With a framework, the framework calls your code at the right moments. It's in charge of the flow, and your code plugs into the slots it provides. Frameworks are also "opinionated," meaning they have a preferred way of doing things and expect you to follow it.

Think of building a house from a pre-designed floor plan. The walls, rooms, and plumbing layout are already decided. You choose the paint, furniture, and decorations, but you build within the plan's structure. A framework gives your code that floor plan, with guardrails included.

> [!tip] Why it matters
> - It gives you a ready-made architecture, so you build faster within sensible guardrails.
> - It handles common heavy lifting (routing, data handling, security) so you focus on your features.
> - Following its [[Convention|conventions]] makes your code more consistent and easier for others to read.

## Example
In a web framework like Django, you don't write the loop that listens for web requests. The framework does that and calls your function when a matching request arrives:
```python
# Django calls this view for you when someone visits /hello
def hello(request):
    return HttpResponse("Hi there!")
```
You wrote the function, but the framework decides when to run it.

> [!warning] Common pitfalls
> - Confusing a framework with a [[Library]]: you call a library, but a framework calls you.
> - Fighting the framework's conventions instead of following them, which leads to messy, fragile code.
> - Reaching for a heavy framework on a tiny project when a small [[Library]] would do, adding needless [[Boilerplate]] and complexity.

## Review
What is "inversion of control" in the context of a framework?::Instead of your code calling reusable code (as with a library), the framework controls the flow and calls your code at the right moments, with your code plugging into the slots it provides. #flashcard
What does it mean that frameworks are "opinionated"?::They have a preferred, well-defined way of doing things and expect you to follow their conventions rather than inventing your own structure. #flashcard
In a web framework like Django, why don't you write the loop that listens for requests?::The framework owns that loop and calls your view function when a matching request arrives, so you only supply the request-handling logic. #flashcard

> [!info]- Learn more
> - [Django (web framework) - Wikipedia](https://en.wikipedia.org/wiki/Django_(web_framework))
> - [Django introduction - MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Introduction)
> - [The Difference Between a Framework and a Library - freeCodeCamp](https://www.freecodecamp.org/news/the-difference-between-a-framework-and-a-library-bd133054023f/)

## Connections
contrast:: [[Library]]

## Related concepts
- [[Library]] — A collection of prewritten code you call when you need it; you stay in control of the flow.
- [[Boilerplate]] — Repetitive setup code you must write to get something working, with little unique logic.
- [[Convention]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
