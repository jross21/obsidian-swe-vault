---
title: "Statistics"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Statistics

> [!abstract] In a nutshell
> The branch of math focused on collecting, summarizing, and drawing reliable conclusions from data.

## What it is
Statistics is the science of making sense of numbers. When you have a pile of data, statistics gives you tools to summarize it (what does it look like overall?) and to reason about it (what can it tell us about the bigger picture?). It is the mathematical backbone behind [[Data science]] and [[Machine learning]].

There are two big halves. *Descriptive statistics* summarizes what you already have using measures like the average (mean), the middle value (median), and how spread out the numbers are (standard deviation). *Inferential statistics* goes further: it uses a small sample to make educated guesses about a much larger group you could not measure entirely.

Think of tasting soup. You stir the pot, take one spoonful, and judge the whole pot from that taste. Statistics is the disciplined version of that: how big a spoonful, how to stir, and how confident you can be that one taste really represents the whole pot.

> [!tip] Why it matters
> - It is the foundation for analyzing data honestly and avoiding being fooled by randomness.
> - Polls, medical trials, A/B tests, and weather forecasts all rely on statistical reasoning.
> - It tells you not just an answer but how *confident* you can be in that answer.
> - Without it, [[Data science]] and [[Machine learning]] would have no rigorous footing.

## Example
A company wants to know if a new website button gets more clicks. They show the old button to 1,000 visitors and the new one to another 1,000. The new one gets slightly more clicks. Statistics helps answer: is this difference real, or just random luck? That is an inferential question.

```python
# Descriptive stats: average and spread of some test scores
scores = [88, 92, 79, 95, 84]
mean = sum(scores) / len(scores)   # the average
print("Average score:", mean)
```

## Diagram
```mermaid
flowchart TD
    A[Raw data] --> B[Descriptive statistics]
    A --> C[Take a sample]
    B --> D[Summary: mean, median, spread]
    C --> E[Inferential statistics]
    E --> F[Conclusions about the whole population]
```

> [!warning] Common pitfalls
> - Confusing correlation with causation; numbers moving together does not prove one causes the other.
> - Drawing big conclusions from a sample that is too small or not representative.
> - Reporting an average without showing the spread, which can hide important variation.
> - Cherry-picking results until something looks "significant" when it is really just chance.

## Review
What are the two main branches of statistics?::Descriptive statistics (summarizing data) and inferential statistics (drawing conclusions about a larger group). #flashcard
What do the mean, median, and standard deviation describe?::The center and spread of a set of numbers. #flashcard
Why can you not conclude causation from correlation alone?::Two things moving together may be linked by chance or a hidden third factor, not cause and effect. #flashcard

## Connections
prerequisite:: [[Algorithm]]

## Related concepts
- [[Data science]] — uses statistics as a core toolset
- [[Machine learning]] — built on statistical foundations
- [[Python]] — a common language for running statistical analysis
- Probability — the math of chance that underpins statistics
- [[Algorithm]] — statistical methods are often expressed as algorithms

> [!info]- Learn more
> - [Statistics on Wikipedia](https://en.wikipedia.org/wiki/Statistics)
> - [Introduction to Statistics (GeeksforGeeks)](https://www.geeksforgeeks.org/maths/introduction-to-statistics/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
