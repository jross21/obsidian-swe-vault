---
title: "Pointer / reference"
aliases: ["Pointer / reference", "reference"]
tags: ["core-concepts/execution", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Execution"
status: new
level: advanced
---

# Pointer

> [!abstract] In a nutshell
> A value that points to where data lives in memory rather than holding the data itself.

## What it is
When a program runs, every piece of data sits somewhere in the computer's memory, and each spot has an address (think of it like a house number on a street). A pointer, or reference, is a value that stores that address instead of the data itself. So rather than carrying around a whole chunk of information, your code carries a tiny note that says "the thing you want is over there."

This matters because copying large amounts of data is slow and wasteful. By passing around the address, many parts of your program can look at and change the exact same data without making duplicates.

Imagine a coat-check ticket at a theater. The ticket isn't your coat, it's a small slip that tells the attendant exactly where your coat is hanging. You can hand the ticket to a friend, and now they can fetch the same coat. A pointer works the same way: it's the ticket, not the coat.

> [!tip] Why it matters
> - Lets different parts of code share and modify the same data efficiently, without copying it.
> - Underpins how many languages handle [[Object]]s and complex data structures behind the scenes.
> - Helps explain confusing bugs where changing data "here" unexpectedly changes it "there" too.

## Example
```c
int age = 30;
int *ptr = &age;   // ptr holds the address of age
*ptr = 31;         // follow the pointer and change the value
// age is now 31
```
In C the `&` gets the address and `*` follows it; in Java or Python, [[Object]] [[Variable]]s are references under the hood, even though you never see the addresses.

> [!warning] Common pitfalls
> - Confusing the pointer (the address) with the data it points to.
> - A "null" or empty pointer that points nowhere, causing crashes when you try to follow it.
> - Two references pointing at the same data: changing it through one surprises code using the other.

## Review
What does a pointer store instead of the data itself?::The memory address where the data lives. #flashcard
Why is passing a pointer more efficient than passing the data?::It avoids copying large amounts of data — many parts of the program can share and modify the same data via its address. #flashcard
What happens when you follow a null (empty) pointer?::It points nowhere, so dereferencing it causes a crash. #flashcard

> [!info]- Learn more
> - [Pointer (computer programming) — Wikipedia](https://en.wikipedia.org/wiki/Pointer_(computer_programming))
> - [Pointers in C — GeeksforGeeks](https://www.geeksforgeeks.org/c/c-pointers/)

## Connections
prerequisite:: [[Variable]]

## Related concepts
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[Variable]] — A named box that stores a piece of data your program can read and change.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
