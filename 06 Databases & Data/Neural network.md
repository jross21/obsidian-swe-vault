---
title: "Neural network"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Neural network

> [!abstract] In a nutshell
> A model loosely inspired by the brain, made of layers of simple units that learn patterns from data.

## What it is
A neural network is a way of building a [[Machine learning]] model out of many tiny calculators called neurons (or nodes). Each neuron takes some numbers in, multiplies them by adjustable weights, adds them up, and passes the result on. On their own, neurons are dumb. Stacked together in layers, they can learn surprisingly complex patterns.

The neurons are arranged in three kinds of layers: an input layer (where your data enters), one or more hidden layers (where the real work happens), and an output layer (where the answer comes out). During training, the network nudges all those weights up and down until its outputs match the right answers.

Picture a huge crowd passing a message down rows of people, where each person tweaks the message slightly based on what they hear. After lots of practice rounds, the crowd gets good at turning a question at the front into the right answer at the back. That tweaking is exactly what training a neural network does.

> [!tip] Why it matters
> - Neural networks are behind the most impressive AI today: image recognition, speech, translation, and [[Large language model]]s.
> - They shine on messy, high-dimensional data (images, audio, text) where hand-written rules would be hopeless.
> - "Deep learning" just means neural networks with many hidden layers.

## Example
A tiny network in code, with one hidden layer:

```python
import torch.nn as nn

model = nn.Sequential(
    nn.Linear(784, 128),   # input layer -> hidden layer (128 neurons)
    nn.ReLU(),             # activation: lets the network learn non-straight patterns
    nn.Linear(128, 10),    # hidden layer -> output (10 possible digits)
)
```

This shape can learn to read handwritten digits (0-9) from 28x28 pixel images (784 pixels).

## Diagram
```mermaid
flowchart LR
    I1[Input] --> H1[Hidden]
    I2[Input] --> H1
    I1 --> H2[Hidden]
    I2 --> H2
    H1 --> O[Output]
    H2 --> O
```

> [!warning] Common pitfalls
> - More layers is not automatically better — deep networks need lots of data and can overfit badly.
> - They are "black boxes": hard to explain why a network gave a particular answer.
> - They are computationally hungry; training large ones needs GPUs and time.
> - A network only knows the patterns in its training data — it can fail strangely on inputs unlike anything it saw.

## Review
What are the three kinds of layers in a neural network?::Input, hidden, and output layers. #flashcard
What does training a neural network actually adjust?::The weights (and biases) on the connections between neurons. #flashcard
What is "deep learning" in one phrase?::Neural networks with many hidden layers. #flashcard

## Connections
prerequisite:: [[Machine learning]], [[Model]], [[Large language model]]
<!--SR:!2026-06-05,0,230-->

## Related concepts
- [[Machine learning]] — the broader field neural networks belong to.
- [[Model (machine learning)|Model]] — a trained neural network is one kind of model.
- [[Large language model]] — built from very large neural networks.
- [[Training vs inference]] — how a network learns versus how it is used.
- [[Dataset]] — the examples a network trains on.

> [!info]- Learn more
> - [What Is a Neural Network? | IBM](https://www.ibm.com/think/topics/neural-networks)
> - [Introduction To Neural Networks - GeeksforGeeks](https://www.geeksforgeeks.org/deep-learning/neural-networks-a-beginners-guide/)
> - [Neural network (machine learning) - Wikipedia](https://en.wikipedia.org/wiki/Neural_network_(machine_learning))

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
