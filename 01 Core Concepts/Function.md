---
title: "Function (method)"
aliases: ["Function (method)", "method"]
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Function

> [!abstract] In a nutshell
> A reusable, named block of code that takes inputs and (often) returns an output.

## What it is

A **function** is a named bundle of instructions you define once and then run whenever you need it, as many times as you like. You hand it some inputs (called [[Parameter|parameters]]), it does its work, and it usually hands you back a result (a [[Return value]]).

Think of it like a recipe. The recipe has a name ("make pancakes"), a list of ingredients you supply (flour, eggs, milk), and a sequence of steps. You don't rewrite the steps every time you're hungry — you just say "make pancakes" with today's ingredients and get pancakes out. A function is that recipe written for a computer: define the steps once, then *call* it by name whenever you want the result.

When the term shows up in [[OOP|object-oriented]] code, a function that lives inside an object or class is usually called a **method** — same idea, just attached to a thing.

> [!tip] Why it matters
>
> Functions are how programmers tame complexity. Two big payoffs:
>
> - **Don't repeat yourself ([[DRY]]).** If the same logic appears in ten places and you wrote it ten times, fixing a bug means ten edits. Put it in one function and you fix it once.
> - **Divide and conquer.** A large, scary problem becomes a handful of small, named pieces you can write, name, and test on their own. Code built from well-named functions reads almost like a description of what it does.
>
> You'll write and call functions constantly — they're one of the first things you learn in any language and one of the last things you stop thinking about.

## Example

```python
# Define it once...
def add(a, b):       # a and b are parameters
    return a + b     # hand back the result

# ...then call it whenever you need it
add(2, 3)            # returns 5
add(10, 100)         # returns 110
```

`add` takes two inputs and returns their sum. Defined once, reusable forever — no need to re-type `a + b` everywhere you want to add numbers.

> [!warning] Common pitfalls
> - **Doing too much.** A function called `add` that also saves to a database and sends an email is a trap — it's hard to name, test, and reuse. Aim for one clear job per function.
> - **Forgetting to return.** A function that computes a value but never `return`s it hands back "nothing" (e.g. `None`/`undefined`), a classic source of confusing bugs.
> - **Too many parameters.** If a function needs eight inputs, that's a hint it's doing too much or the inputs belong together in one object.
> - **Hidden side effects.** A function that quietly changes things outside itself (global [[State|state]], files) is surprising; prefer making inputs and outputs explicit.

## Review
What is a function called when it lives inside an object or class?::A method — same idea as a function, just attached to a thing in [[OOP|object-oriented]] code. #flashcard
How do functions help you follow the [[DRY]] principle?::By putting shared logic in one place, so fixing a bug means editing one function instead of every copy of the repeated code. #flashcard
What does a function return if it computes a value but forgets to `return` it?::"Nothing" (e.g. `None` in Python or `undefined` in JavaScript) — a classic source of confusing bugs. #flashcard

> [!info]- Learn more
> - [Function (computer programming) - Wikipedia](https://en.wikipedia.org/wiki/Function_(computer_programming))
> - [Functions in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/functions-programming/)

## Related concepts
- [[Parameter]] — Parameters are the named inputs a function expects; arguments are the actual values you pass in.
- [[Return value]] — The result a function hands back to whoever called it.
- [[Scope]] — The region of code where a given variable exists and can be used.
- [[DRY]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
