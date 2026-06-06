---
title: "Prompt"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: beginner
---

# Prompt

> [!abstract] In a nutshell
> The instruction or question you give a language model to get the output you want.

## What it is
A prompt is the text you type to an AI model — usually a [[Large language model]] — to tell it what you want. It can be a question ("What's the capital of Japan?"), a command ("Summarise this email in two sentences"), or a chunk of context plus a task. Whatever you send in is the prompt; what comes back is the response.

Because LLMs work by continuing text, the prompt is your steering wheel. The clearer and more specific you are, the better the output. Adding examples, a role ("You are a helpful tutor"), constraints, and the desired format all shape the answer. The craft of writing good prompts is called prompt engineering.

Think of a prompt like the instructions you give a very capable but very literal new assistant. Say "write something about dogs" and you'll get something vague. Say "write a friendly 3-sentence intro to caring for a puppy, for first-time owners" and you'll get exactly what you pictured.

> [!tip] Why it matters
> - The prompt is the main way most people control AI — no coding required, just clear language.
> - Output quality follows prompt quality: vague in, vague out; specific in, useful out.
> - Good prompting unlocks the same model to do wildly different jobs.

## Example
A weak prompt versus a strong one:

```text
Weak:   Write about climate change.

Strong: In 3 short bullet points, explain to a 10-year-old
        what climate change is and one thing they can do.
        Keep it positive.
```

The strong prompt sets the audience, length, format, and tone — so the answer arrives ready to use.

## Diagram
```mermaid
flowchart LR
    A[You write a prompt] --> B[Language model]
    B --> C[Response]
    C --> D{Good enough?}
    D -- No --> A
    D -- Yes --> E[Use it]
```

> [!warning] Common pitfalls
> - Being too vague — the model fills gaps with guesses you may not like.
> - Forgetting to specify format (bullets, JSON, length), then being surprised by the shape.
> - Cramming several unrelated tasks into one prompt and getting muddled answers.
> - Assuming the model remembers everything — it only sees what fits in its context window.

## Review
What is a prompt?::The text instruction or question you give a language model to get a response. #flashcard
What is prompt engineering?::The practice of crafting and refining prompts to get better, more accurate outputs. #flashcard
Name two things that make a prompt stronger.::Being specific and stating the desired format, audience, length, role, or constraints. #flashcard

## Related concepts
- [[Large language model]] — the kind of model a prompt is written for.
- [[Model (machine learning)|Model]] — the thing that turns a prompt into a response.
- [[Machine learning]] — the field behind the models you prompt.
- [[API]] — how apps send prompts to a model programmatically.
- [[Neural network]] — the structure inside the model reading your prompt.

> [!info]- Learn more
> - [Prompt Engineering Guide](https://www.promptingguide.ai/)
> - [Prompt Engineering for AI Guide | Google Cloud](https://cloud.google.com/discover/what-is-prompt-engineering)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
