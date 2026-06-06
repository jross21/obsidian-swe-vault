---
title: "Large language model (LLM)"
aliases: ["Large language model (LLM)", "LLM"]
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Large language model

> [!abstract] In a nutshell
> An AI model trained on huge amounts of text that can generate and understand human-like language.

## What it is
A large language model (LLM) is a very big [[Neural network]] trained on an enormous amount of text — books, websites, articles, code, and more. From all that reading, it learns the patterns of language: grammar, facts, writing styles, and the way ideas tend to follow one another.

At its core, an LLM does one deceptively simple thing: predict the next word (technically the next "token," which may be a word or a word fragment). You give it some text, it guesses the most likely continuation, adds it, and repeats. Do that fast enough and you get fluent paragraphs, answers, summaries, and translations. This is powered by an architecture called the transformer, which lets the model weigh every part of the input at once.

Imagine the world's most well-read autocomplete. Your phone suggests the next word from your recent texts; an LLM suggests the next word from having "read" a huge slice of the internet. That scale is what makes it feel like it understands you.

> [!tip] Why it matters
> - LLMs are the engine behind chatbots, coding assistants, search summaries, and writing tools.
> - One model can do many tasks — summarising, translating, answering, drafting — without task-specific programming.
> - You steer them with plain language ([[Prompt]]s), so non-programmers can use them directly.

## Example
You give a [[Prompt]], the model continues it one token at a time:

```text
Prompt:  "Translate to French: I love programming."
Output:  "J'adore la programmation."
```

Behind the scenes the model just kept predicting the next most-likely token until the sentence was complete.

## Diagram
```mermaid
flowchart LR
    A[Your prompt] --> B[Break into tokens]
    B --> C[Transformer model]
    C --> D[Predict next token]
    D --> E[Append token]
    E --> C
    E --> F[Final text]
```

> [!warning] Common pitfalls
> - LLMs can "hallucinate" — state false things confidently, because they predict plausible text, not verified truth.
> - They have a knowledge cutoff and a limited "context window" (how much text they can consider at once).
> - Same prompt, slightly different answers — outputs are probabilistic, not fixed.
> - Bigger is not always better or cheaper; large models cost a lot to run ([[Training vs inference]]).

## Review
What is the core task an LLM is trained to do?::Predict the next token (word or word fragment) in a sequence of text. #flashcard
What architecture powers modern LLMs?::The transformer. #flashcard
What does it mean when an LLM "hallucinates"?::It produces confident but false or made-up information. #flashcard

## Connections
prerequisite:: [[Prompt]], [[Model]]

## Related concepts
- [[Neural network]] — the structure an LLM is built from.
- [[Prompt]] — the instruction you give an LLM.
- [[Machine learning]] — the broader field LLMs come from.
- [[Model (machine learning)|Model]] — an LLM is one (very large) kind of model.
- [[Training vs inference]] — LLMs are costly to train and to run.

> [!info]- Learn more
> - [What is LLM? - Large Language Models Explained | AWS](https://aws.amazon.com/what-is/large-language-model/)
> - [Introduction to Large Language Models | Google for Developers](https://developers.google.com/machine-learning/crash-course/llm)
> - [Large language model - Wikipedia](https://en.wikipedia.org/wiki/Large_language_model)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
