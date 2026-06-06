---
title: "Edge case"
aliases: []
tags: ["core-concepts/practices", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Practices"
status: new
level: intermediate
---

# Edge case

> [!abstract] In a nutshell
> An unusual or extreme input that can break code which otherwise works fine on normal data.

## What it is
An edge case is a situation at the "edge" of what your code expects. Most of the time you write code for the typical, normal input: a name, a list with a few items, a reasonable number. An edge case is the weird input that sits right at the boundary or far outside it: an empty list, the number zero, a name that's a thousand characters long, or a date of February 29th.

Your code might handle the common cases perfectly and still fall apart on these unusual ones. That's why edge cases matter: they are exactly where hidden [[Bug]] problems like to hide.

Think of designing a doorway. It works for people of average height all day long. The edge cases are the unusually tall person who has to duck and the toddler who can't reach the handle. If you only design for the average, the edges get hurt.

> [!tip] Why it matters
> - Handling edge cases is what separates fragile code from robust code that survives real-world messiness.
> - Real users always do unexpected things: leaving fields blank, pasting huge text, entering negative numbers.
> - Most production crashes come from inputs the developer never thought to check, not from the normal path.

## Example
A function that averages numbers works fine until the list is empty:

```python
def average(nums):
    return sum(nums) / len(nums)

average([])   # crashes: division by zero — the empty-list edge case
```

The fix is to check for the edge case first and decide what an empty list should return.

> [!warning] Common pitfalls
> - Only testing the "happy path" (normal input) and never the weird boundaries.
> - Forgetting the classic trio: empty, zero, and the very large or very small value.
> - Assuming users will only enter sensible data. They won't, so [[Defensive coding]] and [[Testing]] for edge cases pays off.

## Review
What is an edge case?::An unusual or extreme input at the boundary of (or far outside) what your code expects, which can break code that handles normal data fine. #flashcard
Why does only testing the "happy path" leave software fragile?::Most production crashes come from inputs the developer never checked, like empty lists, zero, or very large values, which only edge-case testing exposes. #flashcard
What is the classic trio of edge cases to remember?::Empty, zero, and the very large or very small value. #flashcard

> [!info]- Learn more
> - [Edge case - Wikipedia](https://en.wikipedia.org/wiki/Edge_case)
> - [Software Testing - Boundary Value Analysis (GeeksforGeeks)](https://www.geeksforgeeks.org/software-testing/software-testing-boundary-value-analysis/)
> - [What is an Edge Case in Software Testing? (TestDevLab)](https://www.testdevlab.com/blog/what-is-an-edge-case)

## Related concepts
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[Testing]] — Verifying that software works as intended through automated or manual checks.
- [[Defensive coding]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
