---
title: "Attention mechanism"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: advanced
---

# Attention mechanism

> [!abstract] In a nutshell
> A technique that lets a model weigh which parts of the input matter most when producing each piece of output.

## What it is
The attention mechanism is the idea that, when a model processes one part of its input, it should be able to *focus* on the most relevant other parts and largely ignore the rest. Rather than treating every word (or pixel) equally, attention assigns each one a weight — a score for how much it matters right now — and blends the inputs according to those weights.

It's usually explained with three roles: a **query** (what I'm looking for), **keys** (labels describing each item), and **values** (the actual content of each item). The query is compared against every key to get relevance scores; those scores are turned into weights; and the values are combined using the weights. It's a lot like looking something up in a database, except the match is soft and graded rather than exact.

Imagine reading the sentence "She poured water from the jug into it" and trying to figure out what "it" refers to. Your eyes flick back to "jug" — that word gets your attention; the others fade into the background. The attention mechanism gives a model that same ability to glance back and decide what's relevant.

> [!tip] Why it matters
> - **It's the heart of the [[Transformer]]**, and therefore of modern language models.
> - **Handles long-range links.** A word can attend directly to another far away in the text, so meaning isn't lost over distance.
> - **Interpretable, somewhat.** Attention weights can hint at which inputs the model leaned on for a given output.

## Example
A toy illustration of attention weights when resolving the word "it":

```text
Sentence: "The trophy didn't fit in the suitcase because it was too big."

Query = representation of "it"
Attention weights over earlier words:
  trophy   0.71   <- highest: "it" attends here
  suitcase 0.22
  fit      0.04
  the      0.03

Result: "it" is interpreted mostly in terms of "trophy".
```

The model softly combines the values, weighted toward what the query found relevant.

## Diagram
```mermaid
flowchart LR
    Q[Query: what am I looking for] --> S[Compare query to each key]
    K[Keys: labels for each item] --> S
    S --> W[Softmax into weights]
    V[Values: content of each item] --> M[Weighted sum]
    W --> M
    M --> O[Attention output]
```

> [!warning] Common pitfalls
> - **Mixing up attention and the Transformer.** Attention is the mechanism; the [[Transformer]] is the full architecture that uses it heavily.
> - **Reading attention weights as explanations.** They show what was weighted, but high weight does not always mean "this is why" — treat them as hints, not proof.
> - **Cost grows fast.** Comparing every item to every other item scales with the square of the input length, which gets expensive for long sequences.
> - Forgetting the **softmax** step — raw scores must be normalized into weights that sum to one.

## Review
What three roles does the attention mechanism use?::Query, keys, and values. #flashcard
What does an attention weight represent?::How much one input matters for producing a particular output. #flashcard
Which famous architecture is built around attention?::The Transformer. #flashcard

## Related concepts
- [[Transformer]] — the architecture built around attention.
- [[Neural network]] — the broader model family.
- [[Backpropagation]] — trains the attention weights along with everything else.
- [[Retrieval-augmented generation]] — also retrieves relevant context, at the document level.
- [[Machine learning]] — the field this technique belongs to.

> [!info]- Learn more
> - [What is an attention mechanism? — IBM](https://www.ibm.com/think/topics/attention-mechanism)
> - [Queries, Keys, and Values — Dive into Deep Learning](https://d2l.ai/chapter_attention-mechanisms-and-transformers/queries-keys-values.html)
> - [Attention Is All You Need — original paper (arXiv)](https://arxiv.org/abs/1706.03762)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
