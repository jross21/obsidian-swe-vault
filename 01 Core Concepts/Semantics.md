---
title: "Semantics"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Semantics

> [!abstract] In a nutshell
> What the code actually means and does, as opposed to how it's spelled.

## What it is
Semantics is the meaning behind your code — what it actually does when it runs. While [[Syntax]] is about whether the code is spelled and punctuated correctly, semantics is about whether it does the right thing. Code can be perfectly valid grammatically and still produce the wrong result.

Think of the sentence "The dog ate the homework" versus "The homework ate the dog." Both are grammatically correct English (correct syntax), but only one makes sense (correct semantics). In code, `a - b` and `b - a` are both valid, but they mean different things and give different answers.

This is why a program can run without any error yet still be wrong. The computer did exactly what you told it — it just wasn't what you meant. These meaning-level mistakes are called a [[Logic error]], and they're often harder to find than syntax errors because nothing crashes to point you at the problem.

> [!tip] Why it matters
> - Code can be syntactically correct but semantically wrong — it runs, but does the wrong thing.
> - Semantic mistakes are sneakier than syntax errors because there's no error message to guide you.
> - Most real debugging is about semantics: figuring out why working code produces a wrong answer.

## Example
This runs fine but has a semantic bug:

```python
def average(a, b):
    return a + b / 2   # means a + (b/2), not (a+b)/2
```

The syntax is valid; the meaning is wrong because of operator order.

> [!warning] Common pitfalls
> - Assuming "it ran without errors" means "it's correct" — that only confirms the [[Syntax]] was fine.
> - Confusing semantics with syntax; fixing punctuation won't fix a wrong-meaning mistake.
> - Overlooking small differences like order of operations or `>` vs `>=` that quietly change the meaning and cause a [[Bug]].

## Review
Why can a program run without errors yet still be wrong?::Because the computer did exactly what you told it (correct syntax) — it just wasn't what you meant (wrong semantics), producing a [[Logic error]]. #flashcard
Why are semantic mistakes often harder to find than syntax errors?::Because nothing crashes — there's no error message pointing you to the problem, so working code quietly produces a wrong answer. #flashcard
Does "it ran without errors" mean the code is correct?::No — it only confirms the [[Syntax]] was valid, not that the meaning (semantics) is right. #flashcard

> [!info]- Learn more
> - [Difference Between Syntax and Semantics - GeeksforGeeks](https://www.geeksforgeeks.org/cpp/difference-between-syntax-and-semantics/)
> - [Programming Languages: Lexicon vs. Syntax vs. Semantics - Baeldung](https://www.baeldung.com/cs/lexicon-vs-syntax-vs-semantics)

## Related concepts
- [[Syntax]] — The grammar rules of a language: where commas, brackets, and keywords go.
- [[Bug]] — A flaw that makes software behave incorrectly.
- [[Logic error]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
