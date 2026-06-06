---
title: "Sliding window"
aliases: []
tags: ["core-concepts/algorithms-and-complexity", "type/concept", "topic/performance", "topic/devops"]
category: "Core Concepts & Terms"
sub-category: "Algorithms & complexity"
status: new
level: intermediate
---

# Sliding window

> [!abstract] In a nutshell
> A technique that maintains a moving range over data to compute results efficiently without recomputing.

## What it is
The sliding window technique keeps a "window," a contiguous range of elements, over a list or string and slides it along step by step. Instead of re-examining every element inside the window each time you move, you just add the new element entering on one side and remove the one leaving on the other. That small update is what makes it fast.

Windows come in two flavors. A fixed-size window always covers the same number of elements (say, every 3 in a row). A variable-size window grows and shrinks based on a condition (say, the longest stretch with no repeated character). Both reuse work from the previous position rather than starting over.

Imagine looking at a long train through a window on a station platform. As the train moves, one new car enters your view on the right and one car leaves on the left. You never need to walk the whole train; you just watch what enters and exits the frame. That is exactly how a sliding window updates its running total.

> [!tip] Why it matters
> - Collapses nested loops into a single pass, often `O(n^2)` down to `O(n)`.
> - Perfect for "longest," "shortest," or "maximum sum" questions over subranges.
> - Common in real systems: rate limiting, moving averages, and streaming metrics.
> - Builds directly on the [[Two pointers]] idea, so learning one helps the other.

## Example
Find the maximum sum of any 3 consecutive numbers.

```python
def max_sum_window(nums, k):
    window_sum = sum(nums[:k])     # first window
    best = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]  # add new, drop old
        best = max(best, window_sum)
    return best
```

The trick is `+= nums[i] - nums[i - k]`: it slides the window in one cheap step instead of re-summing.

## Diagram
```mermaid
flowchart LR
    A["window covers items 1 to 3"] --> B["add item 4"]
    B --> C["remove item 1"]
    C --> D["window now covers 2 to 4"]
    D --> E["update running result"]
```

> [!warning] Common pitfalls
> - Recomputing the whole window each step, which throws away the speed benefit.
> - Off-by-one errors when adding the entering element and removing the leaving one.
> - For variable windows, forgetting to shrink from the left when the condition breaks.
> - Mishandling the very first window before the slide loop begins.

## Review
- What two updates happen when a window slides by one?::Add the element entering on one side, remove the one leaving the other. #flashcard
- What is the difference between a fixed and variable sliding window?::Fixed keeps a constant size; variable grows or shrinks based on a condition. #flashcard
- Why is sliding window faster than nested loops?::It reuses the previous window's result instead of recomputing from scratch. #flashcard

## Related concepts
- [[Two pointers]] — sliding window is a same-direction two-pointer pattern
- [[Array]] — the typical structure a window slides across
- [[Big O notation]] — quantifies the single-pass speedup
- [[Rate limiting]] — real systems use sliding windows to cap request rates

> [!info]- Learn more
> - [How to Use the Sliding Window Technique - freeCodeCamp](https://www.freecodecamp.org/news/sliding-window-technique/)
> - [Sliding Window Algorithm - Baeldung on Computer Science](https://www.baeldung.com/cs/sliding-window-algorithm)
> - [Sliding Window Algorithm Explained - Built In](https://builtin.com/data-science/sliding-window-algorithm)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
