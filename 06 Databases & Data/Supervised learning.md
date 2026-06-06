---
title: "Supervised learning"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Supervised learning

> [!abstract] In a nutshell
> Training a model on labeled examples so it learns to predict the label for new inputs.

## What it is
Supervised learning is a way of teaching a computer by example. You give it lots of inputs that already come with the correct answer attached, called **labeled data**, and it gradually learns the pattern that connects input to answer. Later, when you hand it a brand-new input it has never seen, it predicts the answer on its own.

"Supervised" refers to the fact that, during training, the model always has a correct answer to check itself against. Every time it guesses, it compares its guess to the real label and adjusts so it does a little better next time.

Think of a child learning animals with flashcards. Each card shows a picture (the input) and the name on the back (the label). After enough cards, the child can name an animal they have never seen before. Supervised learning works the same way, just with data instead of cards.

> [!tip] Why it matters
> - It is behind everyday tools: **spam filters**, fraud detection, image recognition, and price prediction.
> - Splits into two main jobs: **classification** (predict a category, like spam or not-spam) and **regression** (predict a number, like a house price).
> - Its accuracy depends heavily on having lots of **clean, well-labeled data**.

## Example
Labeled training rows for a spam classifier:

```text
"win a free prize now"     -> spam
"meeting moved to 3pm"     -> not spam
"claim your reward today"  -> spam
```

After training on many such examples, the model predicts spam or not-spam for new, unlabeled emails.

## Diagram
```mermaid
flowchart LR
    L[Labeled examples] --> T[Train model]
    T --> M[Trained model]
    N[New unlabeled input] --> M
    M --> P[Predicted label]
```

> [!warning] Common pitfalls
> - **Overfitting**: the model memorizes the training examples instead of learning the general pattern, so it does poorly on new data.
> - Biased or noisy labels lead to biased or wrong predictions, garbage in, garbage out.
> - Confusing it with **unsupervised learning**, which finds patterns in data that has no labels at all.

## Review
What makes learning "supervised"?::The training data is labeled, so the model can compare each guess to the correct answer and improve #flashcard
What are the two main types of supervised learning?::Classification (predict a category) and regression (predict a number) #flashcard
What is overfitting?::When a model memorizes the training data instead of the general pattern, hurting performance on new inputs #flashcard

## Related concepts
- [[Unsupervised learning]] — learning from data that has no labels
- [[Machine learning]] — the broader field supervised learning belongs to
- Training data — the labeled examples a model learns from
- [[Model]] — the trained system that makes predictions
- [[Overfitting]] — a key failure mode to guard against

> [!info]- Learn more
> - [Supervised machine learning (GeeksforGeeks)](https://www.geeksforgeeks.org/machine-learning/supervised-machine-learning/)
> - [What is supervised learning? (Nomtek)](https://www.nomtek.com/blog/what-is-supervised-learning)
> - [Labeled data: core to training supervised ML models (Label Your Data)](https://labelyourdata.com/articles/introduction-to-labeled-data-what-why-and-how)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
