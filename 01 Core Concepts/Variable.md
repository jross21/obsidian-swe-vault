---
title: "Variable"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Variable

> [!abstract] In a nutshell
> A named box that stores a piece of data your program can read and change.

## What it is
A variable is a named container for a value. You give it a name (like `age` or `total`) and put some data inside it. Later, your program can look up that name to read the value, or update the box with a new value. This lets a program remember things and work with them as it runs.

Think of a variable like a labeled box in a storage room. The label is the name (`age`), and whatever you put inside is the value (`30`). You can open the box to check what's in it, or swap the contents for something else. The label stays the same even when the contents change.

Each variable holds a certain kind of value — a number, some text, a true/false flag — which is its [[Data type]]. Where in your code a variable can be seen and used is called its [[Scope]]. Together, the current values of all a program's variables make up its [[State]].

> [!tip] Why it matters
> - Variables let programs remember and manipulate values instead of hardcoding everything.
> - They make code flexible — change the value in one place and the whole program adapts.
> - Clear variable names make code far easier to read and to debug later.

## Example
Storing and updating a value in Python:

```python
age = 30        # create a variable named age
age = age + 1   # read it, add one, store it back -> 31
```

The box labeled `age` now holds `31`.

> [!warning] Common pitfalls
> - Using vague names like `x` or `data` that don't explain what's stored — clear names save hours later.
> - Forgetting a variable only exists within its [[Scope]]; using it outside causes an error.
> - Confusing the variable's name (the label) with its value (the contents) — reassigning changes the contents, not the name.

## Review
In the labeled-box analogy, what is the variable's name versus its value?::The name is the label on the box (e.g. `age`); the value is whatever is stored inside (e.g. `30`) — the label stays the same even when the contents change. #flashcard
What determines where in your code a variable can be seen and used?::Its [[Scope]] — using a variable outside its scope causes an error. #flashcard
What do the current values of all a program's variables make up?::The program's [[State]] — its data at a given moment in time. #flashcard

> [!info]- Learn more
> - [Variable (computer science) - Wikipedia](https://en.wikipedia.org/wiki/Variable_(computer_science))
> - [Variable in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/variables-programming/)

## Related concepts
- [[Data type]] — The kind of value something is: number, text (string), true/false (boolean), list, etc.
- [[Scope]] — The region of code where a given variable exists and can be used.
- [[State]] — The current data a program or component holds at a moment in time.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
