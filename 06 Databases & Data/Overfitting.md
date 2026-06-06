---
title: "Overfitting"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Overfitting

> [!abstract] In a nutshell
> When a model memorizes its training data and fails to generalize to new examples.

## What it is
When you train a [[machine learning]] model, you show it lots of examples and it learns patterns. **Overfitting** happens when the model learns those examples *too* well, including the random noise and quirks that don't represent the real world. It scores brilliantly on the data it studied but stumbles badly on anything new.

The model has essentially memorized the answers instead of understanding the subject. It captures every tiny bump in the training data, even the meaningless ones, so when fresh data arrives that doesn't share those exact bumps, the predictions fall apart.

Imagine a student who memorizes the answers to last year's exact exam questions. They ace a practice run on that old paper, but when this year's exam asks the same concepts in slightly different words, they're lost. They learned the questions, not the material.

> [!tip] Why it matters
> - A model that overfits looks great in testing yet fails in production, which is the worst kind of surprise.
> - Detecting it early (training accuracy keeps rising while validation accuracy drops) saves you from shipping something useless.
> - It pushes you toward techniques that improve real-world performance: more data, simpler models, and regularization.

## Example
A telltale sign of overfitting in the numbers:

```text
Training accuracy:    99%   <- looks amazing
Validation accuracy:  62%   <- the truth: it can't generalize
```

The large gap between how well the model does on data it has seen versus data it hasn't is the classic fingerprint of overfitting.

## Diagram
```mermaid
flowchart TD
    A[Train model] --> B{Compare scores}
    B -->|High train, low validation| C[Overfitting: memorized noise]
    B -->|Both high and close| D[Good generalization]
    C --> E[Fix: more data, simpler model, regularization]
```

> [!warning] Common pitfalls
> - Judging a model only by its training accuracy. Always check performance on data it has never seen.
> - Using a model far more complex than the problem needs, which gives it room to memorize.
> - Training on too little data, so the model latches onto coincidences.
> - Confusing it with [[underfitting]], its opposite, where the model is too simple to learn even the training data.

## Review
What is overfitting?::When a model fits its training data so closely (including noise) that it performs poorly on new data. #flashcard
How do you spot overfitting?::A large gap where training accuracy is high but validation or test accuracy is low. #flashcard
Name two ways to reduce overfitting.::Get more training data, use a simpler model, or apply regularization. #flashcard

## Related concepts
- [[Underfitting]] — the opposite problem, where the model is too simple to capture the patterns.
- [[Machine learning]] — the broader field where overfitting is a core concern.
- [[Model]] — the thing being trained that can overfit.
- [[Feature engineering]] — better features can reduce the temptation to overfit.

> [!info]- Learn more
> - [What is Overfitting? | IBM](https://www.ibm.com/think/topics/overfitting)
> - [Overfitting | Machine Learning | Google for Developers](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting)
> - [Overfitting - Wikipedia](https://en.wikipedia.org/wiki/Overfitting)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
