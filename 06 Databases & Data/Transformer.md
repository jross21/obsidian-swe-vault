---
title: "Transformer"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Transformer

> [!abstract] In a nutshell
> The neural network architecture behind modern language models, built on the attention mechanism so it can read a whole sequence at once.

## What it is
A Transformer is a type of [[Neural network]] introduced in the 2017 paper *Attention Is All You Need*. It became the foundation for almost every modern language model — the "T" in GPT stands for Transformer. Its big idea: instead of reading text one word at a time in order, look at all the words at once and let each word decide which other words matter to it, using the [[Attention mechanism]].

Older sequence models read left to right, like reading a sentence through a narrow slit. That made them slow and forgetful over long passages. The Transformer drops the slit entirely. Every word can directly "attend to" every other word in the input, no matter how far apart, and the whole sequence is processed in parallel — which is also why Transformers train so fast on modern hardware.

Picture a roundtable meeting where everyone can hear everyone else simultaneously. To decide what to say, each participant glances around and weighs which colleagues' comments are most relevant to them right now. A model reading "the bank of the river" lets "bank" pay attention to "river" and instantly resolve which meaning is intended.

> [!tip] Why it matters
> - **It powers today's AI.** Large language models, image generators, translation, and speech systems are mostly Transformers.
> - **Parallel and scalable.** Processing whole sequences at once makes training fast and lets models grow to billions of parameters.
> - **Long-range understanding.** Attention links distant words directly, so context isn't lost across long inputs.

## Example
A Transformer block, conceptually, in a few lines of pseudocode:

```text
for each layer in the transformer:
    x = x + multi_head_attention(x)   # each token looks at all tokens
    x = x + feed_forward(x)           # process each token's new info
    x = layer_norm(x)                 # keep values stable
# positional encodings were added to x first, so order is preserved
```

Stack dozens of these blocks and you get the core of a model like GPT.

## Diagram
```mermaid
flowchart TD
    A[Input tokens] --> B[Add positional encoding]
    B --> C[Multi-head self-attention]
    C --> D[Feed-forward network]
    D --> E[Layer normalization]
    E --> F{More layers?}
    F -->|Yes| C
    F -->|No| G[Output predictions]
```

> [!warning] Common pitfalls
> - **Thinking it understands order for free.** Attention is order-blind by itself; **positional encodings** must be added so the model knows word order.
> - **Quadratic cost.** Every token attending to every other token means cost grows with the square of the sequence length, making very long inputs expensive.
> - **Confusing Transformer with attention.** Attention is the key *mechanism*; the Transformer is the full *architecture* built around it plus feed-forward layers, normalization, and stacking.
> - Assuming bigger always means smarter — scale helps, but data quality and training matter just as much.

## Review
What core mechanism is the Transformer built on?::The attention mechanism, specifically self-attention. #flashcard
Why are Transformers faster to train than older sequence models?::They process the whole sequence in parallel instead of one word at a time. #flashcard
Why do Transformers need positional encodings?::Attention has no built-in sense of order, so position information must be added explicitly. #flashcard

## Related concepts
- [[Attention mechanism]] — the technique the Transformer is built around.
- [[Neural network]] — the broader model family.
- [[Backpropagation]] — how Transformers are trained.
- [[Fine-tuning]] — adapting a pretrained Transformer to a task.
- [[Retrieval-augmented generation]] — feeds extra context into Transformer-based models.

> [!info]- Learn more
> - [Transformer (deep learning) — Wikipedia](https://en.wikipedia.org/wiki/Transformer_(deep_learning))
> - [Attention Is All You Need — original paper (arXiv)](https://arxiv.org/abs/1706.03762)
> - [How Transformers Work — DataCamp](https://www.datacamp.com/tutorial/how-transformers-work)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
