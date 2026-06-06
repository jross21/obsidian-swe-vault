---
title: "Big-O notation"
aliases: ["Big O notation"]
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Big-O notation

> [!abstract] In a nutshell
> A shorthand for how an algorithm's running time or memory grows as the input gets bigger.

## What it is
Big-O notation is a way to describe how the cost of an algorithm scales as you feed it more data. Instead of measuring exact seconds (which depend on your computer), it describes the *shape* of the growth: does doubling the input double the work, square it, or barely change it at all?

We write it like O(n), O(log n), or O(n squared). The letter n stands for the size of the input. Big-O focuses on the worst-case, big-picture trend and ignores constant factors and small details, because those stop mattering once the input is large.

Think of it like comparing travel methods for a trip. It doesn't matter whether your car is slightly faster than mine; what matters is that walking, driving, and flying scale completely differently as the distance grows. Big-O captures that "which category are you in" intuition for code.

> [!tip] Why it matters
> - It lets you compare algorithms fairly, regardless of hardware or language.
> - It predicts whether code that works on 100 items will survive 100 million items.
> - Interviewers and teammates use it as a common vocabulary for performance.
> - It helps you spot the difference between "fine" and "will freeze the app."

## Example
```text
O(1)        constant   -> look up an array element by index
O(log n)    logarithmic -> binary search in a sorted list
O(n)        linear     -> scan every item once
O(n log n)  linearithmic -> good sorting algorithms
O(n^2)      quadratic  -> compare every pair with nested loops
O(2^n)      exponential -> try every subset (avoid for big n)
```
As you move down the list, the same input size costs dramatically more work.

## Diagram
```mermaid
flowchart TD
    A[Input size n grows] --> B{What is the growth shape?}
    B -->|barely changes| C[O of 1 constant]
    B -->|grows slowly| D[O of log n]
    B -->|grows in step| E[O of n linear]
    B -->|grows steeply| F[O of n squared]
    B -->|explodes| G[O of 2 to the n]
```

> [!warning] Common pitfalls
> - Big-O hides constant factors, so an O(n) algorithm can lose to an O(n log n) one on small inputs.
> - It usually describes the worst case; average and best cases can differ a lot.
> - Lower Big-O is not always better in practice if the constants or memory use are huge.
> - Don't confuse the notation with actual runtime; it's about growth, not seconds.
> - Reading O(2n) as different from O(n); constants are dropped, so both are O(n).

## Review
What does the n in Big-O notation represent?::The size of the input the algorithm is working on. #flashcard
Why does Big-O ignore constant factors?::Because as the input grows large, the growth shape dominates and constants stop mattering. #flashcard
Which is faster for large inputs, O(n squared) or O(n log n)?::O(n log n) grows much more slowly, so it wins for large inputs. #flashcard

## Connections
prerequisite:: [[Binary search]], [[Sorting algorithm]], [[Algorithm]]

## Related concepts
- [[Time complexity]] — Big-O is the language used to express it
- [[Space complexity]] — the same notation applied to memory usage
- [[Binary search]] — a classic O(log n) algorithm
- [[Sorting algorithm]] — many run in O(n log n)
- [[Algorithm]] — the thing whose growth Big-O describes

> [!info]- Learn more
> - [Big O Notation - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/analysis-algorithms-big-o-analysis/)
> - [What is Big O Notation Explained: Space and Time Complexity](https://www.freecodecamp.org/news/big-o-notation-why-it-matters-and-why-it-doesnt-1674cfa8a23c/)
> - [Big O notation - Wikipedia](https://en.wikipedia.org/wiki/Big_O_notation)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
