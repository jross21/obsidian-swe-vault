---
title: "Hyperparameter"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Hyperparameter

> [!abstract] In a nutshell
> A configuration set before training (like learning rate) that controls how a model learns.

## What it is
When you train a [[machine learning]] model, two kinds of numbers are at play. **Parameters** are the values the model figures out for itself during training (like the weights in a [[neural network]]). **Hyperparameters** are the settings *you* choose beforehand that control *how* the learning happens. The model doesn't learn these; you decide them.

A classic example is the **learning rate**, which controls how big a step the model takes each time it adjusts itself. Too large and it overshoots and never settles; too small and training crawls. Other hyperparameters include how many training rounds to run, how large each batch of data is, and how deep a decision tree can grow.

Think of baking a cake. The oven temperature and baking time are settings you choose before you start (hyperparameters). The cake's final texture and color are the result that emerges from those settings (parameters). Get the temperature wrong and even great ingredients turn out badly.

> [!tip] Why it matters
> - The right hyperparameters can be the difference between a model that works and one that doesn't, even with identical data.
> - They directly influence [[overfitting]] and [[underfitting]]: too much capacity can overfit, too much regularization can underfit.
> - Finding good values is its own task, called **hyperparameter tuning**, often automated with search techniques.

## Example
Setting hyperparameters before training begins:

```python
model = GradientBoosting(
    learning_rate=0.1,   # hyperparameter: step size
    n_estimators=200,    # hyperparameter: number of trees
    max_depth=4,         # hyperparameter: tree depth
)
model.fit(X_train, y_train)   # parameters are learned here
```

You pick the three values up top. The model learns its internal parameters during `fit`.

## Diagram
```mermaid
flowchart TD
    A[You set hyperparameters] --> B[Training begins]
    B --> C[Model learns parameters from data]
    C --> D[Evaluate performance]
    D -->|Not good enough| A
    D -->|Good| E[Final model]
```

> [!warning] Common pitfalls
> - Confusing hyperparameters (set by you) with parameters (learned by the model).
> - Tuning hyperparameters against the test set, which leaks information and inflates your scores. Use a separate validation set.
> - Changing many hyperparameters at once, so you can't tell which one helped.
> - Defaulting to library defaults without ever checking whether they suit your problem.

## Review
What is a hyperparameter?::A configuration you set before training that controls how the model learns, such as the learning rate. #flashcard
How do hyperparameters differ from parameters?::Hyperparameters are chosen by you before training; parameters are learned by the model during training. #flashcard
What is hyperparameter tuning?::The process of searching for the hyperparameter values that give the best model performance. #flashcard

## Related concepts
- [[Machine learning]] — where hyperparameters are configured.
- [[Neural network]] — has hyperparameters like learning rate and layer count.
- [[Overfitting]] — poorly chosen hyperparameters can cause it.
- [[Model]] — the thing whose behavior hyperparameters shape.

> [!info]- Learn more
> - [Hyperparameter Tuning - GeeksforGeeks](https://www.geeksforgeeks.org/machine-learning/hyperparameter-tuning/)
> - [What Is Hyperparameter Tuning? | IBM](https://www.ibm.com/think/topics/hyperparameter-tuning)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
