---
title: "Underfitting"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Underfitting

> [!abstract] In a nutshell
> When a model is too simple to capture the patterns in the data, performing poorly even on training data.

## What it is
**Underfitting** is what happens when a [[machine learning]] model is too simple for the job. It can't capture the real patterns in the data, so it does a bad job even on the examples it was trained on, never mind new ones. Where [[overfitting]] is a model that memorizes too much, underfitting is a model that learns too little.

This usually comes from a model that makes overly simple assumptions, often called **high bias**. A classic case is trying to fit a straight line to data that actually curves. No matter how you nudge the line, it can't bend to match the shape, so it misses the trend entirely.

Picture trying to describe the plot of a long novel in a single sentence. The summary is so crude that it's wrong about almost everything. The "model" (your one sentence) just isn't expressive enough to capture what's really going on.

> [!tip] Why it matters
> - An underfit model is weak everywhere, so it's easy to catch: both training and test scores are poor.
> - It signals you need a more capable model, better [[feature engineering]], or longer training.
> - Understanding it alongside overfitting helps you find the sweet spot, the heart of the bias-variance tradeoff.

## Example
The numbers for an underfit model look uniformly disappointing:

```text
Training accuracy:    58%   <- can't even learn the data it saw
Validation accuracy:  56%   <- equally bad on new data
```

Both scores are low and close together. The model isn't memorizing; it simply isn't learning enough.

## Diagram
```mermaid
flowchart TD
    A[Train model] --> B{Compare scores}
    B -->|Both low| C[Underfitting: model too simple]
    B -->|Both high| D[Good fit]
    C --> E[Fix: more complex model, better features, train longer]
```

> [!warning] Common pitfalls
> - Choosing a model that's too basic for a genuinely complex problem.
> - Stopping training too early before the model has had a chance to learn.
> - Over-aggressive regularization that handcuffs the model into being too simple.
> - Assuming low accuracy always means bad data, when sometimes the model itself just lacks capacity.

## Review
What is underfitting?::When a model is too simple to capture the data's patterns, so it performs poorly even on training data. #flashcard
How does underfitting differ from overfitting?::Underfitting means the model learns too little (poor everywhere); overfitting means it memorizes too much (great on training, poor on new data). #flashcard
What's one fix for underfitting?::Use a more complex model, add better features, or train longer. #flashcard

## Related concepts
- [[Overfitting]] — the opposite problem, where the model is too complex and memorizes noise.
- [[Machine learning]] — the field where balancing under- and overfitting is central.
- [[Feature engineering]] — richer features can give a model the signal it needs.
- [[Model]] — the underfit thing that needs more capacity.

> [!info]- Learn more
> - [Underfitting and Overfitting in ML - GeeksforGeeks](https://www.geeksforgeeks.org/machine-learning/underfitting-and-overfitting-in-machine-learning/)
> - [What is Underfitting? How to Detect and Overcome High Bias in ML Models | DataCamp](https://www.datacamp.com/tutorial/what-is-underfitting)
> - [Bias–variance tradeoff - Wikipedia](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
