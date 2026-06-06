---
title: "Gradient descent"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Gradient descent

> [!abstract] In a nutshell
> The optimization method that repeatedly nudges a model's parameters downhill to reduce its error.

## What it is
Gradient descent is the workhorse algorithm that lets a model *learn*. A model has a bunch of internal numbers (called parameters or weights), and a **loss function** that measures how wrong its predictions are. Gradient descent's whole job is to adjust those numbers so the loss gets as small as possible.

It works step by step. At the model's current settings, it computes the **gradient** — the direction in which the loss climbs most steeply. Then it takes a small step in the *opposite* direction (downhill). Repeat thousands of times and the loss keeps dropping until the model stops improving (it has "converged").

Imagine you're standing on a foggy hillside and want to reach the lowest valley. You can't see far, but you can feel which way the ground slopes under your feet. So you take a small step downhill, feel the slope again, step again, and keep going until the ground is flat. The slope is the gradient; the size of your steps is the **learning rate**.

> [!tip] Why it matters
> - **It's how almost every model trains.** From Linear regression to giant [[Neural network|neural networks]], gradient descent is the engine that tunes parameters.
> - **It scales.** It can optimize models with millions or billions of parameters efficiently.
> - The **learning rate** is a critical dial: too big and you overshoot the valley; too small and training crawls.

## Example
Minimizing a simple loss by stepping downhill in plain Python:

```python
w = 10.0          # a parameter, starting far from the best value
learning_rate = 0.1

for step in range(50):
    gradient = 2 * w        # slope of loss = w**2 at this point
    w = w - learning_rate * gradient   # step opposite the gradient
# w drifts toward 0, where the loss w**2 is smallest
```

Each iteration moves `w` a little closer to the value that makes the loss smallest.

## Diagram
```mermaid
flowchart TD
    A[Start with current parameters] --> B[Compute loss]
    B --> C[Compute gradient: direction of steepest increase]
    C --> D[Step opposite the gradient by learning rate]
    D --> E{Loss still dropping?}
    E -->|Yes| B
    E -->|No| F[Converged: keep parameters]
```

> [!warning] Common pitfalls
> - **Bad learning rate.** Too large and the loss bounces or explodes; too small and training takes forever. It's the most-tuned knob.
> - **Local minima and plateaus.** The algorithm can settle in a shallow dip that isn't the true lowest point, or stall on a flat region.
> - **Unscaled features.** Wildly different feature ranges make the loss surface lopsided, slowing or destabilizing descent.
> - Forgetting the loss must be **differentiable** — gradient descent needs a slope to follow.

## Review
What does gradient descent try to minimize?::The loss function, which measures how wrong the model's predictions are. #flashcard
Which direction does each step move relative to the gradient?::The opposite direction (downhill), since the gradient points uphill. #flashcard
What does the learning rate control?::The size of each step taken down the loss surface. #flashcard

## Related concepts
- [[Backpropagation]] — computes the gradients that gradient descent then uses.
- [[Neural network]] — the model class most often trained this way.
- Model training — the overall loop gradient descent powers.
- [[Machine learning]] — the field where this optimization lives.
- Loss function — the error measure being minimized.

> [!info]- Learn more
> - [What is Gradient Descent? — IBM](https://www.ibm.com/think/topics/gradient-descent)
> - [Linear regression: Gradient descent — Google for Developers](https://developers.google.com/machine-learning/crash-course/linear-regression/gradient-descent)
> - [Gradient Descent — ML Cheatsheet](https://ml-cheatsheet.readthedocs.io/en/latest/gradient_descent.html)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
