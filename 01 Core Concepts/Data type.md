---
title: "Data type"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept", "topic/data"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Data type

> [!abstract] In a nutshell
> The kind of value something is: number, text, true/false, list, and so on.

## What it is
A data type tells the computer what kind of value it's dealing with. Is it a whole number? Some text? A yes/no flag? A list of things? Each kind is a different data type, and knowing the type tells the program what it's allowed to do with the value and how to store it.

Think of types like categories of items in a kitchen. You can add two cups of flour together, but "adding" a cup of flour to a spoon doesn't mean anything. Numbers can be multiplied; text can be glued together; true/false flags can be flipped. The type decides which operations make sense.

Types also affect how a [[Variable]] holds its value and how much memory it uses. Languages differ in when they check types — see [[Static vs dynamic typing]] — and in how strict they are about mixing them, see [[Strongly vs weakly typed]].

> [!tip] Why it matters
> - Types determine what operations are allowed and how memory is used.
> - They catch mistakes early — trying to do math on text often fails loudly, which is helpful.
> - Choosing the right type (a number vs text, a whole number vs a decimal) prevents subtle bugs.

## Example
Common types in action:

```python
age = 30          # int (whole number)
name = "Ada"      # string (text)
is_admin = True   # boolean (true/false)
scores = [9, 8, 7]  # list (array)
```

Each value belongs to a different data type.

> [!warning] Common pitfalls
> - Treating a number stored as text like a real number — `"5" + "3"` may give `"53"`, not `8`.
> - Mixing up whole numbers (int) and decimals (float), which can cause rounding surprises.
> - Assuming all languages handle type mixing the same way — see [[Strongly vs weakly typed]].

## Review
What does a value's data type tell the program?::What kind of value it is and therefore which operations are allowed on it and how to store it in memory. #flashcard
Why might `"5" + "3"` give `"53"` instead of `8`?::Because the values are text (strings) rather than numbers, so `+` glues them together instead of doing math. #flashcard
What two aspects of typing differ between languages?::When types are checked ([[Static vs dynamic typing]]) and how strict the language is about mixing types ([[Strongly vs weakly typed]]). #flashcard

> [!info]- Learn more
> - [Data type - Wikipedia](https://en.wikipedia.org/wiki/Data_type)
> - [Data Types in Programming - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/data-types-in-programming/)

## Related concepts
- [[Variable]] — A named box that stores a piece of data your program can read and change.
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).
- [[Strongly vs weakly typed]] — Strongly typed languages resist mixing types without explicit conversion; weakly typed ones convert freely.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
