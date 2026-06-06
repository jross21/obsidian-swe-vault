---
title: "Time complexity"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Time complexity

> [!abstract] In a nutshell
> How the number of steps an algorithm takes scales with the size of its input.

## What it is
Time complexity measures how the amount of *work* an algorithm does changes as its input grows. Instead of counting seconds, which depend on your machine, it counts the number of basic steps, such as comparisons or additions, as a function of the input size n.

The point is to describe the trend, not the exact total. If processing 10 items takes some steps and processing 20 items roughly doubles them, the algorithm is linear. If doubling the input roughly quadruples the work, it's quadratic. We express the result with [[Big-O notation]] like O(n) or O(n squared).

Think of it like a recipe that scales with guests. Buttering one slice of toast per guest scales linearly: twice the guests, twice the toast. But if every guest had to shake hands with every other guest, the handshakes grow far faster than the guest count. Time complexity tells you which kind of growth your code has.

> [!tip] Why it matters
> - It predicts whether code that's snappy on test data will crawl on real data.
> - It's hardware-independent, so you can compare algorithms before writing them.
> - It's the main tool for choosing between two approaches to the same problem.
> - It explains why some "working" code becomes unusable as data grows.

## Example
```python
# O(n): one loop over n items -> work grows in step with n
def contains(items, target):
    for x in items:          # n steps in the worst case
        if x == target:
            return True
    return False

# O(n^2): nested loops -> work grows with n times n
def has_duplicate(items):
    for i in items:          # n
        for j in items:      # n again, for each i
            ...
```
The first scans the list once; the second compares every pair, so it slows down far more steeply.

## Diagram
```mermaid
flowchart LR
    A[Input size n] --> B[Count basic steps]
    B --> C{How do steps grow?}
    C -->|same regardless of n| D[Constant O of 1]
    C -->|in step with n| E[Linear O of n]
    C -->|n times n| F[Quadratic O of n squared]
```

> [!warning] Common pitfalls
> - It's about growth, not raw speed; an O(n) function can still be slow per step.
> - Best, average, and worst cases can differ, so be clear which one you mean.
> - Don't forget hidden loops inside library calls; they count too.
> - Time and [[Space complexity]] are separate; saving memory can cost time and vice versa.

## Review
What does time complexity actually count?::The number of basic steps an algorithm takes as a function of input size, not seconds. #flashcard
Why is time complexity hardware-independent?::It counts operations relative to input size, ignoring how fast any specific machine runs. #flashcard
What time complexity do two nested loops over n items usually have?::O(n squared), because the inner loop runs n times for each of the n outer iterations. #flashcard

## Connections
prerequisite:: [[Algorithm]], [[Binary search]], [[Sorting algorithm]]

## Related concepts
- [[Big-O notation]] — the shorthand used to write time complexity
- [[Space complexity]] — the memory counterpart to time complexity
- [[Algorithm]] — the procedure whose cost we measure
- [[Binary search]] — an O(log n) example worth studying
- [[Sorting algorithm]] — common ground for comparing complexities

> [!info]- Learn more
> - [Time complexity - Wikipedia](https://en.wikipedia.org/wiki/Time_complexity)
> - [Time and Space Complexity - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/time-complexity-and-space-complexity/)
> - [Big O Cheat Sheet – Time Complexity Chart](https://www.freecodecamp.org/news/big-o-cheat-sheet-time-complexity-chart/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
