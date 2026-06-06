---
title: "Memoization"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Memoization

> [!abstract] In a nutshell
> Caching the result of a function call so repeated calls with the same input are instant.

## What it is
Memoization is a way to make a function faster by remembering what it has already worked out. The first time you call the function with a particular input, it does the full calculation and then stores the answer in a lookup table (usually a dictionary keyed by the inputs). Every time afterwards, if it sees the same input, it just hands back the stored answer instead of doing the work again.

Think of a checkout clerk who has to look up the price of an unusual item. The first time someone buys it, they phone the back office, wait, and write the price on a sticky note. The next time the same item comes up, they read the price off the sticky note instantly. The work only happens once; after that it is a quick glance.

This trades a bit of memory for a lot of speed. It shines when a function is "pure" (same input always gives the same output) and gets called with the same inputs over and over, which is exactly what happens in many recursive problems.

> [!tip] Why it matters
> - Turns slow recursive functions (like a naive Fibonacci) from minutes into milliseconds by skipping repeated work.
> - It is the "top-down" half of [[Dynamic programming]], one of the most common interview and optimization techniques.
> - Useful any time a calculation is expensive and the same questions get asked repeatedly.

## Example
```python
cache = {}
def fib(n):
    if n in cache:        # already worked this out? return it
        return cache[n]
    if n < 2:
        return n
    result = fib(n - 1) + fib(n - 2)
    cache[n] = result     # remember it for next time
    return result
```
Without the cache, `fib(40)` makes over a billion calls; with it, each `n` is computed just once.

## Diagram
```mermaid
flowchart TD
    A[Call function with input] --> B{Input in cache?}
    B -->|Yes| C[Return stored result]
    B -->|No| D[Compute the result]
    D --> E[Store result in cache]
    E --> C
```

> [!warning] Common pitfalls
> - Memoizing a function whose output depends on outside state or time, so the cached answer becomes wrong.
> - Letting the cache grow forever and eat all your memory; sometimes you need a size limit or eviction.
> - Using unhashable or inconsistent keys (e.g. a list) so the lookup never matches.
> - Assuming it helps when inputs are almost never repeated, in which case it is pure overhead.

## Review
What does memoization store and key by?::The result of a function call, keyed by that call's inputs. #flashcard
What does memoization trade away to gain speed?::Memory, since it keeps stored results around. #flashcard
Memoization is the top-down form of which technique?::Dynamic programming. #flashcard

## Related concepts
- [[Dynamic programming]] — breaking problems into overlapping subproblems, of which memoization is the top-down style
- [[Recursion]] — memoization most often speeds up recursive calls
- [[Caching]] — the general idea of storing results to avoid recomputation
- Hash table — the data structure usually used to hold the memo
- [[Time complexity]] — what memoization improves by cutting repeated work

> [!info]- Learn more
> - [What is Memoization? A Complete Tutorial - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/what-is-memoization-a-complete-tutorial/)
> - [Chapter 7 - Memoization and Dynamic Programming](https://inventwithpython.com/recursion/chapter7.html)
> - [Memoization vs. tabulation in dynamic programming - Educative](https://www.educative.io/blog/memoization-vs-tabulation)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
