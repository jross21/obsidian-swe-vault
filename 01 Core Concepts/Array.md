---
title: "Array / list"
aliases: ["Array / list", "list"]
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Array

> [!abstract] In a nutshell
> An ordered collection of items stored under one name and accessed by position (index).

## What it is
An array (often called a list) is a single container that holds many values in a fixed order. Instead of creating ten separate variables for ten scores, you keep them all in one array and reach any item by its position number, called an [[Index]].

Picture an egg carton. It is one object, but it has numbered slots. You can say "give me the egg in slot 0" and go straight to it without checking the others. An array works the same way: the items sit in a row, each with its own slot number.

A key detail that trips up beginners: in most languages the counting starts at 0, not 1. So the first item lives at index 0, the second at index 1, and so on. Because the items are ordered, arrays pair naturally with a [[Loop]] that walks through every slot.

> [!tip] Why it matters
> - It is the most common way to hold multiple related values, so you will use it constantly.
> - It keeps related data together and in order, which makes it easy to process in bulk.
> - It is the foundation many other [[Data structure]] types are built on top of.

## Example
```python
scores = [10, 20, 30]
print(scores[0])   # 10  -- the first item, at index 0
print(scores[2])   # 30  -- the third item, at index 2
```
Each value lives at a numbered position, so you grab any one of them directly.

## Diagram
```mermaid
flowchart LR
    A[Array scores] --> I0[index 0<br/>value 10]
    A --> I1[index 1<br/>value 20]
    A --> I2[index 2<br/>value 30]
    L[Loop] -->|walks each slot| A
```

> [!warning] Common pitfalls
> - Forgetting that indexes start at 0, so reaching for `scores[3]` in a 3-item list is "off the end" and causes an error.
> - Assuming arrays can grow for free — in some languages their size is fixed, and resizing has a cost.
> - Mixing up the position (the [[Index]]) with the value stored at that position.

## Review
What is an array?::A single container that holds many values in a fixed order, where each item is reached by its position number (index). #flashcard
At what index does the first item of an array live in most languages?::Index 0, because counting starts at zero rather than one. #flashcard
Why does reaching for scores[3] in a 3-item list cause an error?::Because indexes start at 0, so a 3-item list has indexes 0, 1, and 2, making index 3 "off the end." #flashcard

> [!info]- Learn more
> - [Array (data structure) - Wikipedia](https://en.wikipedia.org/wiki/Array_(data_structure))
> - [Why array index starts from zero - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/why-array-index-starts-from-zero/)

## Connections
contrast:: [[Linked list]]

## Related concepts
- [[Data structure]] — A way of organizing data in memory so it can be used efficiently.
- [[Index]] — A data structure that speeds up looking up rows, like a book's index.
- [[Loop]] — Code that repeats while a condition holds or for each item in a collection.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
