---
title: "Algorithm"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Algorithm

> [!abstract] In a nutshell
> A step-by-step procedure for solving a problem or completing a task.

## What it is
An algorithm is a clear, ordered set of steps for getting something done. Given some input, it describes exactly what to do, step by step, to produce the right result. It's the "how" of solving a problem, independent of any particular [[Programming language]] — you can describe an algorithm in plain words before you write a single line of code.

Think of a recipe for baking a cake. It lists the steps in order: measure the flour, beat the eggs, mix, bake at 350° for 30 minutes. Follow the steps faithfully and you get a cake every time. An algorithm is the same idea applied to data: follow these steps and you'll get the sorted list, the shortest route, or the search result.

The same problem often has many possible algorithms, and some are far faster or use less memory than others. That's why programmers care not just about whether an algorithm works, but how efficiently it works — measured with [[Big O notation]].

> [!tip] Why it matters
> - Good algorithms make software fast and correct — they're the core of computer science.
> - The right algorithm can turn a task that takes hours into one that takes seconds.
> - Thinking in algorithms helps you plan a solution before getting lost in code.

## Example
A plain-language algorithm to find the largest number in a list:

```text
1. Assume the first number is the largest.
2. Look at each remaining number.
3. If it's bigger than your current largest, make it the new largest.
4. After checking all numbers, the largest is your answer.
```

This is the logic; you can then translate it into any language.

> [!warning] Common pitfalls
> - Confusing the algorithm (the logic) with the code (one specific implementation of it).
> - Assuming any working solution is good enough — a slow algorithm can be unusable at large scale.
> - Jumping straight to code without sketching the steps first, which often leads to a [[Logic error]].

## Review
What is an algorithm?::A clear, ordered set of steps for solving a problem or completing a task, independent of any particular programming language. #flashcard
Why can the same problem have many different algorithms?::Because there are multiple valid step-by-step approaches, and some are far faster or use less memory than others. #flashcard
What is the difference between an algorithm and code?::The algorithm is the logic (the steps), while code is one specific implementation of that logic in a language. #flashcard

> [!info]- Learn more
> - [Algorithm - Wikipedia](https://en.wikipedia.org/wiki/Algorithm)
> - [What is an Algorithm | Introduction to Algorithms - GeeksforGeeks](https://www.geeksforgeeks.org/dsa/introduction-to-algorithms/)

## Related concepts
- [[Data structure]] — A way of organizing data in memory so it can be used efficiently.
- [[Big O notation]] — A shorthand for how an algorithm's time or memory grows as the input gets bigger.
- [[Pseudocode]] — Informal, plain-language sketch of logic, not meant to run.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
