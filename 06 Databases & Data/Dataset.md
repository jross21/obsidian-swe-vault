---
title: "Dataset"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/data", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: beginner
---

# Dataset

> [!abstract] In a nutshell
> The collection of examples used to train, validate, and test a machine learning model.

## What it is
A dataset is simply the pile of examples a machine learning model learns from. Each example (often called a row or a sample) has some inputs and, usually, a correct answer (a label). Thousands of photos tagged "cat" or "dog," a spreadsheet of houses with their sale prices — those are datasets.

To build a trustworthy model, you don't use all your data for learning. You split the dataset into three parts: a training set (the model learns from this), a validation set (used to tune the model and catch problems while building), and a test set (held back to the very end to give an honest grade on data the model has never seen). A common split is roughly 70% training, 15% validation, 15% test.

Think of studying for an exam. The training set is your textbook, the validation set is the practice quizzes you use to check your progress, and the test set is the real exam — questions you have never seen, so the score actually means something.

> [!tip] Why it matters
> - The dataset is the raw material of [[Machine learning]] — its quality caps how good any model can be.
> - Splitting it properly is what stops you fooling yourself with fake-high accuracy.
> - A representative dataset helps a model generalise; a skewed one bakes in bias.

## Example
A tiny tabular dataset (the last column is the label):

```text
rooms   area_m2   age_years   price
3       95        10          320000
2       60        25          210000
5       150       3           540000
...
```

Split it: train on most rows, validate on some, and keep a final chunk untouched as the test set.

## Diagram
```mermaid
flowchart TD
    A[Full dataset] --> B[Training set 70 percent]
    A --> C[Validation set 15 percent]
    A --> D[Test set 15 percent]
    B --> E[Model learns]
    C --> F[Tune and check]
    D --> G[Final honest score]
```

> [!warning] Common pitfalls
> - Letting test data leak into training ("data leakage") gives a falsely high score.
> - A dataset that does not reflect real-world inputs produces a model that fails in production.
> - Too little data leads to overfitting; the model memorises instead of learning.
> - Imbalanced datasets (99% one category) can make a lazy model look accurate while being useless.

## Review
What three parts is a dataset usually split into?::Training, validation, and test sets. #flashcard
Why hold back a test set until the end?::To get an honest measure of performance on data the model has never seen. #flashcard
What is data leakage?::When test or future information sneaks into training, inflating the apparent score. #flashcard

## Related concepts
- [[Machine learning]] — the field that consumes datasets.
- [[Model (machine learning)|Model]] — what gets built from a dataset.
- [[Training vs inference]] — training uses the dataset; inference does not.
- Overfitting — what happens when a model memorises its dataset.
- [[Neural network]] — a model type especially hungry for large datasets.

> [!info]- Learn more
> - [Datasets: Dividing the original dataset | Google for Developers](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets)
> - [Training, validation, and test data sets - Wikipedia](https://en.wikipedia.org/wiki/Training,_validation,_and_test_data_sets)
> - [Train-Test-Validation Split - Analytics Vidhya](https://www.analyticsvidhya.com/blog/2023/11/train-test-validation-split/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
