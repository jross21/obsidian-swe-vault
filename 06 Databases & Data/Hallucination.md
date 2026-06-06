---
title: "Hallucination"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Hallucination

> [!abstract] In a nutshell
> When an AI model confidently produces information that is plausible-sounding but false.

## What it is
A **hallucination** is when an AI model states something that sounds completely believable but is simply wrong, made up, or unsupported by any real source. The tricky part is that the model delivers the falsehood with the same confident, fluent tone it uses for correct answers, so it's easy to be fooled.

This happens because a [[large language model]] doesn't look up facts in a database. It predicts the next likely word based on patterns it learned during training. When it hits a topic where its training was thin, contradictory, or outdated, the most "probable-sounding" continuation can be a smooth sentence that just isn't true.

Picture a student in an exam who doesn't know an answer but writes a confident, well-phrased response anyway, inventing a date or a quote that sounds right. It reads convincingly, yet it's fiction. AI models do the same thing because they're built to produce fluent text, not to admit "I don't know."

> [!tip] Why it matters
> - Hallucinations are the main reason you can't blindly trust AI output for facts, citations, or numbers.
> - They're dangerous precisely because they're confident and fluent, making them hard to catch.
> - Knowing about them pushes you toward grounding techniques, citations, and human review for anything high-stakes.

## Example
A typical hallucination, fabricating a precise but false detail:

```text
You:  "What year did the author of 'Pride and Prejudice' win the Nobel Prize?"
AI:   "Jane Austen won the Nobel Prize in Literature in 1817."

Reality: The Nobel Prize did not exist until 1901, and Austen never won one.
```

The answer is specific, fluent, and entirely invented.

## Diagram
```mermaid
flowchart TD
    A[Question] --> B[Model predicts likely next words]
    B --> C{Strong factual signal?}
    C -->|Yes| D[Likely accurate answer]
    C -->|Weak or missing| E[Fluent but fabricated answer]
    E --> F[Hallucination]
```

> [!warning] Common pitfalls
> - Trusting confident phrasing as a sign of accuracy. Fluency is not truth.
> - Accepting invented citations, statistics, or URLs without verifying them.
> - Assuming a bigger or newer model never hallucinates. They all can.
> - Using AI output for legal, medical, or financial facts without independent checks.

## Review
What is an AI hallucination?::When a model confidently produces information that sounds plausible but is false or fabricated. #flashcard
Why do language models hallucinate?::They predict likely-sounding words rather than looking up facts, so weak training signal can yield fluent but untrue text. #flashcard
What's one way to reduce hallucinations?::Ground the model in retrieved source material, require citations, and add human review. #flashcard

## Related concepts
- [[Large language model]] — the kind of model most associated with hallucinations.
- [[Prompt]] — vague prompts make hallucinations more likely.
- [[AI agent]] — inherits hallucination risk from its underlying model.
- [[Vector database]] — used in retrieval grounding to reduce hallucinations.

> [!info]- Learn more
> - [What Are AI Hallucinations? | IBM](https://www.ibm.com/think/topics/ai-hallucinations)
> - [What are AI hallucinations? | Google Cloud](https://cloud.google.com/discover/what-are-ai-hallucinations)
> - [Why language models hallucinate | OpenAI](https://openai.com/index/why-language-models-hallucinate/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
