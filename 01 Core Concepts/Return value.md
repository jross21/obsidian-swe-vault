---
title: "Return value"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Return value

> [!abstract] In a nutshell
> The result a function hands back to whoever called it.

## What it is
A return value is the answer a [[Function]] gives back when it finishes its work. You call the function, it runs its steps, and then it "returns" a result you can use — store in a [[Variable]], print, or feed into another calculation. Without a return value, a function does its work but gives you nothing to work with afterward.

Think of it like ordering at a coffee shop. You hand over your request (the inputs), the barista does the work behind the counter, and then they hand you back a cup of coffee. That cup is the return value — the thing you actually walk away with and can do something with next.

In most languages a function returns a single value, but that value can be a list or an object holding many things. If a function doesn't explicitly return anything, it usually hands back a special "nothing" value (like `None` in Python or `undefined` in JavaScript).

> [!tip] Why it matters
> - Lets you use a function's output in further calculations or decisions.
> - Return values let small functions feed into bigger ones, building complex behavior from simple parts.
> - Capturing the result in a [[Variable]] is how you keep and reuse what a function computed.

## Example
The function returns a sum, which is then stored and reused:

```python
def add(a, b):
    return a + b

total = add(2, 3)   # total now holds 5
print(total * 10)   # 50
```

The returned `5` becomes the value of `total`.

> [!warning] Common pitfalls
> - Forgetting the `return` keyword, so the function computes the answer but hands back "nothing."
> - Calling a function but never storing or using its return value, so the result is lost.
> - Confusing printing with returning — printing shows a value on screen but doesn't hand it back for further use.

## Review
What is a return value?::The result a function hands back when it finishes, which you can store in a variable, print, or feed into another calculation. #flashcard
What does a function hand back if it doesn't explicitly return anything?::A special "nothing" value, like None in Python or undefined in JavaScript. #flashcard
What is the difference between printing and returning a value?::Printing shows a value on screen but doesn't hand it back, while returning makes the value available for further use. #flashcard

> [!info]- Learn more
> - [Function return values - MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Return_values)
> - [Return statement - Wikipedia](https://en.wikipedia.org/wiki/Return_statement)

## Related concepts
- [[Function]] — A reusable, named block of code that takes inputs and (often) returns an output.
- [[Variable]] — A named box that stores a piece of data your program can read and change.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
