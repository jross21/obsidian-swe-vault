---
title: "Training vs inference"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Training vs inference

> [!abstract] In a nutshell
> Training is teaching a model from data; inference is using the finished model to make predictions.

## What it is
A machine learning model has two distinct phases in its life. Training is the learning phase: you feed the model lots of examples and it adjusts its internal numbers (weights) over and over until its answers get good. This is the slow, expensive part.

Inference is the using phase: the model is done learning, and now you hand it a brand-new input and it spits out a prediction. Crucially, inference does not change the model — it just applies what was already learned. It is fast and happens every time someone uses the product.

Think of studying for a driving test versus actually driving. All those weeks of lessons and practice are training. The moment you are on the road making split-second decisions, that is inference. You are not learning to drive any more; you are doing it.

> [!tip] Why it matters
> - The two phases have very different costs: training is heavy (big GPUs, lots of data, long hours), inference is lighter and runs continuously.
> - It explains why a model can be expensive to build once but cheap to run a million times.
> - Where you run them differs too: training in a data centre, inference often on phones, browsers, or small servers.

## Example
The same model object, used in both phases:

```python
# TRAINING — happens once, slow, updates the model
model.fit(training_data, training_labels)

# INFERENCE — happens constantly, fast, model unchanged
prediction = model.predict(new_customer)
```

`fit` teaches the model; `predict` just uses it.

## Diagram
```mermaid
flowchart LR
    subgraph Training
        A[Lots of labelled data] --> B[Adjust weights repeatedly]
    end
    B --> C[Finished model]
    subgraph Inference
        C --> D[New input]
        D --> E[Prediction]
    end
```

> [!warning] Common pitfalls
> - Forgetting that inference does not improve the model — to learn new things you must retrain.
> - Underestimating inference costs: it is cheap per call, but billions of calls add up.
> - A model that trained perfectly can still infer poorly if real-world inputs differ from the training [[Dataset]].
> - Optimising only for training speed when inference latency is what users actually feel.

## Review
What happens during training?::The model learns from data by adjusting its weights to reduce errors. #flashcard
Does inference change the model?::No — inference only uses the already-trained model to make predictions. #flashcard
Which phase is usually more compute-heavy?::Training is the most resource-intensive phase. #flashcard

## Connections
prerequisite:: [[Model]], [[Dataset]]

## Related concepts
- [[Machine learning]] — the field these two phases belong to.
- [[Model (machine learning)|Model]] — produced by training, used during inference.
- [[Dataset]] — the data used to train (and test) a model.
- [[Neural network]] — a common model type with costly training.
- [[Large language model]] — famous for very expensive training and ongoing inference.

> [!info]- Learn more
> - [AI 101: Training vs. Inference | Backblaze](https://www.backblaze.com/blog/ai-101-training-vs-inference/)
> - [AI Inference vs Training: Key Differences | DigitalOcean](https://www.digitalocean.com/resources/articles/ai-inference-vs-training)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
