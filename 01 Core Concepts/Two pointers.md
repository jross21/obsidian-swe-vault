---
title: "Two pointers"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Two pointers

> [!abstract] In a nutshell
> A technique that uses two indices moving through a sequence to solve problems in one pass.

## What it is
Two pointers is a way of scanning through a list, array, or string using two position markers instead of one. Each marker (a "pointer," which here just means an index like position 0, 1, 2) walks through the data, and you make decisions based on what both of them point at. Often this lets you solve a problem in a single sweep instead of checking every possible pair.

The two markers can move in different styles: they can start at opposite ends and walk toward each other, or both start at the front and move in the same direction at different speeds. The key idea is that by coordinating the two positions, you skip work you would otherwise repeat.

Think of two people reading a long bookshelf to find two books whose page counts add up to exactly 500. The slow way is to compare every book against every other book. The two-pointer way: sort the shelf, put one finger on the thinnest book and one on the thickest, and slide them inward. If the pair is too big, move the thick finger left; too small, move the thin finger right. You find the answer in one pass.

> [!tip] Why it matters
> - Turns many brute-force `O(n^2)` solutions into fast `O(n)` single-pass ones.
> - Uses almost no extra memory because it only tracks two indices.
> - Shows up constantly in coding interviews and in real string and array processing.
> - Works beautifully on sorted data and on linked lists.

## Example
Find whether a sorted array contains two numbers that add up to a target.

```python
def has_pair_with_sum(nums, target):
    left, right = 0, len(nums) - 1
    while left < right:
        total = nums[left] + nums[right]
        if total == target:
            return True
        if total < target:
            left += 1      # need a bigger sum, move left inward
        else:
            right -= 1     # need a smaller sum, move right inward
    return False
```

The pointers start at both ends and close in, so the whole array is scanned just once.

## Diagram
```mermaid
flowchart LR
    A["left = 0"] --> C{"sum vs target"}
    B["right = n-1"] --> C
    C -->|"too small"| D["move left right"]
    C -->|"too big"| E["move right left"]
    C -->|"equal"| F["found pair"]
    D --> C
    E --> C
```

> [!warning] Common pitfalls
> - Forgetting to sort first when the technique relies on order.
> - Letting the pointers cross (`left > right`) without stopping the loop.
> - Moving the wrong pointer, which silently skips valid answers.
> - Assuming it works for every problem; it shines mainly on sequences with structure or sorting.

## Review
- What problem does the two-pointer technique usually replace?::A slow nested-loop check of every pair, reducing it toward `O(n)`. #flashcard
- In the opposite-ends style, when do you move the left pointer?::When the current combination is too small and you need a larger value. #flashcard
- Why is two pointers memory-efficient?::It only stores two indices instead of extra data structures. #flashcard

## Related concepts
- [[Sliding window]] — a same-direction variation of the two-pointer idea
- [[Array]] — the most common data structure two pointers walks across
- [[Big O notation]] — describes the speedup two pointers provides
- [[Linked list]] — fast/slow pointers detect cycles and find midpoints

> [!info]- Learn more
> - [Two Pointers Technique - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/two-pointers-technique/)
> - [Two-Pointer Overview - Hello Interview](https://www.hellointerview.com/learn/code/two-pointers/overview)
> - [Two Pointers - USACO Guide](https://usaco.guide/silver/two-pointers)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
