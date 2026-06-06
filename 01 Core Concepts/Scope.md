---
title: "Scope"
aliases: []
tags: ["core-concepts/techniques", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Techniques"
status: new
level: intermediate
---

# Scope

> [!abstract] In a nutshell
> The region of code where a given [[Variable]] exists and can be used.

## What it is
Scope is the set of places in your code where a particular name — like a [[Variable]] — is "visible" and can be used. A name created in one spot might be reachable everywhere, or only inside a small block, depending on where you declared it.

Typically, a [[Variable]] declared inside a [[Function]] is "local" — it only exists while that function runs and can't be seen from outside. A [[Variable]] declared at the top level is "global" and can be seen from many places. This keeps different parts of a program from accidentally stepping on each other's data.

Think of scope like rooms in a house. Something you leave on your bedroom desk is only available in that room; something in the shared kitchen is available to everyone. You wouldn't expect a guest in the living room to grab a private note off your nightstand — that note is "out of scope" for them.

> [!tip] Why it matters
> - It determines which code can see and change which data, preventing accidental interference between unrelated parts of a program.
> - It helps you avoid name collisions — two different functions can each have a variable called `count` without clashing.
> - Understanding scope is essential for debugging "why can't my code see this variable?" errors, and for understanding [[Closure]] behavior.

## Example
A variable defined inside a function is local to it:

```python
def greet():
    message = "hello"   # local to greet()
    print(message)

greet()
print(message)   # Error: 'message' is not defined out here
```

The `message` variable only exists inside `greet()`; trying to use it outside is out of scope.

> [!warning] Common pitfalls
> - Assuming a variable declared inside a function or loop is available outside it — it usually isn't.
> - Accidentally "shadowing" an outer variable by reusing its name in an inner scope, leading to confusing bugs.
> - Overusing global variables, which makes code harder to reason about because anything can change them.

## Review
What is the difference between a local and a global variable?::A local variable exists only inside the function where it's declared; a global variable is declared at the top level and visible from many places. #flashcard
Why does scope help prevent name collisions?::Because two functions can each have a variable like `count` in their own local scope without clashing with one another. #flashcard
What is variable "shadowing"?::Reusing an outer variable's name in an inner scope, so the inner name hides the outer one and can cause confusing bugs. #flashcard

> [!info]- Learn more
> - [JavaScript Scope (W3Schools)](https://www.w3schools.com/js/js_scope.asp)
> - [Variable Scope in C: Local and Global Scope Explained (freeCodeCamp)](https://www.freecodecamp.org/news/scope-of-variables-in-c-local-and-global-scope-explained/)

## Connections
prerequisite:: [[Variable]]

## Related concepts
- [[Variable]] — A named box that stores a piece of data your program can read and change.
- [[Closure]] — A function that remembers variables from where it was created, even after that context is gone.
- [[Namespace]] — A container that keeps names (variables, functions) from colliding with identically named ones elsewhere.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
