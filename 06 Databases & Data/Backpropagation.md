---
title: "Backpropagation"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Backpropagation

> [!abstract] In a nutshell
> The algorithm that figures out how much each weight in a neural network contributed to the error, so they can all be corrected.

## What it is
Backpropagation — short for "backward propagation of errors" — is the method that lets a [[Neural network]] learn. A network makes a prediction, that prediction is wrong by some amount (the error), and backpropagation works out exactly how much *each individual weight* was responsible for that error. Those responsibility values are the **gradients** that [[Gradient descent]] then uses to nudge every weight in the right direction.

It happens in two passes. First the **forward pass**: input flows through the layers to produce an output. Then the **backward pass**: the error is sent backward through the network layer by layer, and using the chain rule of calculus, the algorithm computes each weight's share of the blame.

Imagine a relay race team that loses by a few seconds. Rather than guessing, the coach reviews the race backward — the anchor runner, then the third, second, and first — assigning each runner a precise portion of the lost time. Next practice, everyone knows exactly how much to improve. Backpropagation assigns that "blame" to every weight in one efficient sweep.

> [!tip] Why it matters
> - **It makes deep learning practical.** Computing each weight's gradient one-by-one would be impossibly slow; backprop does them all in a single backward pass.
> - **It's the bridge to learning.** Without the gradients backprop produces, gradient descent would have nothing to act on.
> - Nearly every modern model — image recognizers, [[Transformer|transformers]], language models — is trained with it.

## Example
The two-phase rhythm of training, in pseudocode:

```text
for each batch of training data:
    1. forward pass:   output = network(input)
    2. compute error:  loss = compare(output, correct_answer)
    3. backward pass:  gradients = backprop(loss)   # blame per weight
    4. update:         weights -= learning_rate * gradients
```

Steps 3 and 4 are backprop feeding [[Gradient descent]]: find the blame, then fix the weights.

## Diagram
```mermaid
flowchart LR
    subgraph Forward
    A[Input] --> B[Hidden layers] --> C[Output]
    end
    C --> D[Compute error vs target]
    D -.backward pass.-> B
    D -.backward pass.-> A2[Gradients for every weight]
```

> [!warning] Common pitfalls
> - **Confusing it with gradient descent.** Backprop *computes* the gradients; gradient descent *uses* them to update weights. They're partners, not the same thing.
> - **Vanishing or exploding gradients.** In very deep networks, gradients can shrink toward zero or blow up as they travel backward, stalling or wrecking training.
> - **Forgetting the forward pass first.** Backprop needs the values cached during the forward pass to compute its derivatives.
> - Non-differentiable steps break it — every operation in the path must have a usable slope.

## Review
What does backpropagation compute for each weight?::The gradient — how much that weight contributed to the overall error. #flashcard
What are the two passes in backpropagation?::The forward pass (make a prediction) and the backward pass (send the error back to get gradients). #flashcard
How do backpropagation and gradient descent work together?::Backprop computes the gradients; gradient descent uses them to update the weights. #flashcard

## Related concepts
- [[Gradient descent]] — consumes the gradients backprop produces.
- [[Neural network]] — the structure backpropagation trains.
- Model training — the loop where forward and backward passes repeat.
- [[Transformer]] — a network architecture trained via backpropagation.
- [[Machine learning]] — the broader field this belongs to.

> [!info]- Learn more
> - [What is Backpropagation? — IBM](https://www.ibm.com/think/topics/backpropagation)
> - [Backpropagation in Neural Network — GeeksforGeeks](https://www.geeksforgeeks.org/machine-learning/backpropagation-in-neural-network/)
> - [How the backpropagation algorithm works — Neural Networks and Deep Learning](http://neuralnetworksanddeeplearning.com/chap2.html)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
