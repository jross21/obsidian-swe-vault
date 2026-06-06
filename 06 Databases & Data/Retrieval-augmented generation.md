---
title: "Retrieval-augmented generation"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Retrieval-augmented generation

> [!abstract] In a nutshell
> Giving a language model relevant retrieved documents at question time so its answers are grounded in real, current data.

## What it is
Retrieval-augmented generation (RAG) is a pattern for making a language model smarter without retraining it. On its own, a model only knows what it absorbed during training, which can be outdated or missing your private information. RAG fixes this by *looking things up* first: when a question comes in, the system searches a knowledge base for relevant documents and hands them to the model along with the question. The model then answers using that fresh context.

The lookup usually relies on **embeddings** — the question and the documents are turned into numeric vectors, and the system finds the documents whose vectors are closest in meaning. Those top matches get stuffed into the prompt as background, and the [[Transformer]]-based model generates its answer from them.

It's like the difference between a student answering from memory versus an open-book exam. With RAG, the model gets to flip to the relevant pages of your handbook before responding — so it can cite real facts instead of guessing.

> [!tip] Why it matters
> - **Fresh and private knowledge.** Answer from documents the model never saw in training, including today's data.
> - **Fewer made-up answers.** Grounding responses in retrieved text reduces hallucination.
> - **Cheaper than [[Fine-tuning]].** No retraining; just update the document store and the model stays current.
> - **Traceable.** You can show which sources an answer came from.

## Example
The RAG flow in plain steps:

```text
1. User asks: "What is our refund window?"
2. Retrieve: search the policy docs -> top match = "Returns.md"
3. Augment: build prompt = [ retrieved text ] + [ user question ]
4. Generate: model answers "30 days, per the Returns policy."
   (grounded in the retrieved document, not its training memory)
```

The model never memorized your refund policy — it read it at answer time.

## Diagram
```mermaid
sequenceDiagram
    participant U as User
    participant R as Retriever
    participant KB as Knowledge base
    participant M as Language model
    U->>R: Question
    R->>KB: Search for relevant docs
    KB-->>R: Top matching documents
    R->>M: Question + retrieved docs
    M-->>U: Grounded answer
```

> [!warning] Common pitfalls
> - **Garbage retrieval, garbage answer.** If the search returns the wrong documents, the model confidently answers from bad context.
> - **Context limits.** You can only fit so much retrieved text into the prompt; cramming in too much crowds out the question.
> - **Stale index.** If the document store isn't kept updated, RAG serves old information just like an untrained model would.
> - **Assuming RAG eliminates hallucination.** It reduces it, but the model can still misread or ignore the retrieved text.

## Review
What does RAG add to a language model at question time?::Relevant retrieved documents that ground the answer in real data. #flashcard
How does RAG usually find relevant documents?::By comparing embeddings (vectors) of the question and the documents to find the closest matches. #flashcard
Why choose RAG over fine-tuning?::It adds fresh or private knowledge without retraining and lets answers cite their sources. #flashcard

## Related concepts
- [[Fine-tuning]] — an alternative that bakes knowledge into the weights instead.
- [[Transformer]] — the model architecture RAG feeds context into.
- [[Attention mechanism]] — how the model focuses on the retrieved text.
- [[Vector database]] — commonly stores the embeddings RAG searches.
- [[Machine learning]] — the broader field RAG sits within.

> [!info]- Learn more
> - [What is RAG (Retrieval Augmented Generation)? — IBM](https://www.ibm.com/think/topics/retrieval-augmented-generation)
> - [Retrieval-augmented generation — Wikipedia](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)
> - [Retrieval augmented generation: Keeping LLMs relevant — Stack Overflow Blog](https://stackoverflow.blog/2023/10/18/retrieval-augmented-generation-keeping-llms-relevant-and-current/)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
