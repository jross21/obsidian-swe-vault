---
title: "Space complexity"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/web", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: advanced
---

# Space complexity

> [!abstract] In a nutshell
> How much extra memory an algorithm needs as its input grows.

## What it is
Space complexity measures how an algorithm's memory use grows with the size of its input. Just like [[Time complexity]] counts steps, space complexity counts the extra storage, like temporary variables, helper arrays, or the call stack from recursion, that the algorithm needs while it runs.

We usually care about *auxiliary* space: the extra memory beyond the input itself. Some algorithms work in place and need almost no extra room (constant space, O(1)); others build a copy or a lookup table that grows with the input (linear space, O(n)). It's expressed in [[Big-O notation]], the same way as time.

Think of it like doing a jigsaw puzzle on a small table. You can sort pieces in place using barely any extra room, or you can spread every piece out into its own little pile, which is faster to scan but eats up the whole table. Space complexity is about how much extra table you need as the puzzle gets bigger.

> [!tip] Why it matters
> - Memory is finite; an algorithm that's fast but memory-hungry can crash on big inputs.
> - On phones, embedded devices, and servers under load, extra memory is expensive.
> - There's often a trade-off: using more memory can buy faster time, and vice versa.
> - It explains "out of memory" errors that have nothing to do with how fast the code is.

## Example
```python
# O(1) extra space: reverses in place, no growing helper
def reverse_in_place(a):
    i, j = 0, len(a) - 1
    while i < j:
        a[i], a[j] = a[j], a[i]
        i, j = i + 1, j - 1

# O(n) extra space: builds a whole new list
def reverse_copy(a):
    return a[::-1]           # allocates a fresh list the size of a
```
Both reverse a list, but the first reuses the existing array while the second doubles the memory.

## Diagram
```mermaid
flowchart TD
    A[Algorithm runs on input of size n] --> B{How much extra memory?}
    B -->|fixed amount| C[O of 1 constant space]
    B -->|grows with n| D[O of n linear space]
    B -->|recursion stack| E[Depends on call depth]
```

> [!warning] Common pitfalls
> - Recursion quietly uses stack memory; deep recursion can blow the stack even if code looks tiny.
> - Don't count the input itself; auxiliary space is the extra you add.
> - A faster algorithm may use far more memory, so check both before choosing.
> - Hidden copies (slicing, concatenation) can allocate big chunks you didn't expect.

## Review
What does space complexity measure?::How much extra memory an algorithm needs as its input grows, expressed in Big-O. #flashcard
What is auxiliary space?::The extra memory an algorithm uses beyond storing the input itself. #flashcard
Why can recursion increase space complexity?::Each recursive call adds a frame to the call stack, so deep recursion uses more memory. #flashcard

## Connections
prerequisite:: [[Algorithm]]

## Related concepts
- [[Time complexity]] — the runtime counterpart, often traded off against space
- [[Big-O notation]] — the shorthand used to express space growth
- [[Algorithm]] — what we are measuring the memory of
- [[Recursion]] — a common source of hidden stack memory
- [[Dynamic programming]] — trades extra memory to save repeated work

> [!info]- Learn more
> - [Space complexity - Wikipedia](https://en.wikipedia.org/wiki/Space_complexity)
> - [Space Complexity: Understanding How Algorithms Use Memory | DataCamp](https://www.datacamp.com/tutorial/space-complexity)
> - [Constant & Linear Space Complexity in Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/constant-linear-space-complexity-in-algorithms/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
