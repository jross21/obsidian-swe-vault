---
title: "Model (machine learning)"
aliases: ["Model (machine learning)"]
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: beginner
---

# Model

> [!abstract] In a nutshell
> The trained artifact that takes inputs and produces predictions after learning from data.

## What it is
In machine learning, a model is the finished product of training. You start with a learning algorithm and a pile of data; after the algorithm has studied the data, what you are left with is the model — a bundle of learned numbers (called weights or parameters) that captures the patterns it found.

Once trained, the model is just a thing you can use: give it an input, get a prediction out. It is usually saved to a file (you might see extensions like `.pkl`, `.joblib`, or `.onnx`) so you can ship it, reload it, and run it anywhere without retraining.

Think of a model like a recipe that was perfected by trial and error. The cooking and tasting is the training; the final written-down recipe is the model. Anyone can follow that recipe to get the dish, without repeating all the experiments that produced it.

> [!tip] Why it matters
> - The model is the deliverable — it is what you actually deploy into an app or product.
> - Saving it as a file means you train once and reuse many times ([[Training vs inference]]).
> - The same model can be versioned, shared, and compared, which keeps results reproducible.

## Example
Train a model, save it, then load and use it later:

```python
import joblib

# after training:
joblib.dump(model, "spam_model.joblib")   # save the artifact

# somewhere else, later:
model = joblib.load("spam_model.joblib")  # reload it
model.predict(new_email)                   # use it, no retraining
```

The saved file *is* the model — all the learning is baked into it.

## Diagram
```mermaid
flowchart LR
    A[Algorithm plus data] --> B[Training]
    B --> C[Model file]
    C --> D[Load and run]
    D --> E[Predictions]
```

> [!warning] Common pitfalls
> - A model is only as good as the [[Dataset]] it learned from — it inherits any gaps or bias.
> - Don't confuse the algorithm (the learning method) with the model (the trained result).
> - Models can go stale: if the real world changes, an old model's predictions drift off ("model drift").
> - A bigger model is not automatically a better one for your task.

## Review
In one phrase, what is a machine learning model?::The trained result of an algorithm studying data — the thing that makes predictions. #flashcard
What is the difference between an algorithm and a model?::The algorithm is the learning method; the model is the trained output it produces. #flashcard
Why save a model to a file?::So you can reuse it later without retraining (train once, run many times). #flashcard

## Related concepts
- [[Machine learning]] — the process that produces a model.
- [[Training vs inference]] — building the model versus using it.
- [[Dataset]] — the examples a model learns from.
- [[Neural network]] — one common type of model.
- [[Large language model]] — a very large model trained on text.

> [!info]- Learn more
> - [What is an Artifact in Machine Learning? | H2O.ai](https://h2o.ai/wiki/artifacts/)
> - [Artifacts and models in MLflow - Microsoft Learn](https://learn.microsoft.com/en-us/azure/machine-learning/concept-mlflow-models?view=azureml-api-2)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
