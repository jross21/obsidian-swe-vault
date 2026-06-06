---
title: "Parameter / argument"
aliases: ["argument", "Parameter / argument"]
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Parameter

> [!abstract] In a nutshell
> Parameters are the named inputs a function expects; arguments are the actual values you pass in.

## What it is
A parameter is a named slot in a [[Function]] for an input it needs. When you define a function, you list its parameters — these are like blanks to be filled in. When you actually call the function, the real values you supply for those blanks are called arguments. People often use the two words loosely, but the distinction is simple: parameter = the placeholder, argument = the value that fills it.

Think of an online form. The form has labeled fields like "Name" and "Email" — those labels are the parameters. When you actually type "Ada" and "ada@email.com," those typed-in values are the arguments. The form defines what it expects; you provide the specifics each time.

This little system is what makes functions flexible. The same `greet` function can welcome anyone, because the name is a parameter you fill in fresh on every call.

> [!tip] Why it matters
> - They make functions flexible and reusable with different data.
> - One function can handle endless cases just by passing different arguments.
> - Naming parameters well makes a function's purpose obvious at a glance.

## Example
`name` is the parameter; `"Ada"` is the argument:

```python
def greet(name):        # name is the parameter
    print("Hi, " + name)

greet("Ada")            # "Ada" is the argument
```

The placeholder `name` gets filled with the value `"Ada"`.

> [!warning] Common pitfalls
> - Passing arguments in the wrong order, so values land in the wrong parameters.
> - Passing too few or too many arguments for the [[Function]]'s parameters, causing an error.
> - Mixing up the two terms in conversation — harmless usually, but knowing the difference helps when reading error messages.

## Review
What is the difference between a parameter and an argument?::A parameter is the named placeholder in a function definition; an argument is the actual value passed in when the function is called. #flashcard
Why do parameters make functions reusable?::They let one function handle endless cases, since different arguments can fill the same placeholders on every call. #flashcard
What happens if you pass arguments in the wrong order?::Values land in the wrong parameters, so the function operates on the wrong data. #flashcard

> [!info]- Learn more
> - [Difference Between Parameters and Arguments - GeeksforGeeks](https://www.geeksforgeeks.org/computer-science-fundamentals/difference-between-parameters-and-arguments/)
> - [The Difference Between an Argument and a Parameter - Baeldung](https://www.baeldung.com/cs/argument-vs-parameter)

## Related concepts
- [[Function]] — A reusable, named block of code that takes inputs and (often) returns an output.
- [[Return value]] — The result a function hands back to whoever called it.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
