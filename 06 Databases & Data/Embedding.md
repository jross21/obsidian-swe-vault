---
title: "Embedding"
aliases: []
tags: ["databases/more-concepts", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# Embedding

> [!abstract] In a nutshell
> A way of turning words, images, or other data into a list of numbers so that similar things end up with similar numbers.

## What it is
An embedding is a translation of messy real-world data — like a sentence, a photo, or a product — into a list of numbers (a *vector*) that a computer can work with. Computers can't directly compare the *meaning* of "dog" and "puppy", but they can compare numbers. Embeddings assign those numbers so that related items land close together.

These numbers aren't picked by hand; a machine-learning model learns them from huge amounts of data. The clever part is that the resulting numbers capture meaning: "king" and "queen" end up near each other, and so do photos of cats, even if they look different.

Think of embeddings like placing every concept on a giant map. Things with similar meaning are placed near each other — all the kitchen items in one neighborhood, all the sports terms in another. Once everything has a location, finding "similar" items is just measuring which points are close together.

> [!tip] Why it matters
> - Lets computers measure how *similar* two things are, even fuzzy things like meaning.
> - Powers search that understands intent, recommendations, and chatbots.
> - Underpins how AI tools find relevant documents (the basis of vector search and RAG).
> - Turns text, images, and audio into one common numeric format models can handle.

## Example
```text
"cat"   -> [0.21, -0.07, 0.88, ...]
"kitten"-> [0.19, -0.05, 0.91, ...]   (very close to "cat")
"car"   -> [-0.64, 0.12, 0.03, ...]   (far from "cat")
```
Because "cat" and "kitten" mean similar things, their number lists are nearly the same, while "car" sits far away.

## Diagram
```mermaid
flowchart LR
  T[Word, image, or text] --> M[Embedding model]
  M --> V[Vector of numbers]
  V --> S[Compare distances]
  S --> R[Find similar items]
```

> [!warning] Common pitfalls
> - Thinking the numbers are meaningful one by one — only their relative positions matter.
> - Comparing embeddings made by different models, which don't share the same map.
> - Forgetting embeddings reflect their training data, including its biases.
> - Expecting exact matches; embeddings measure similarity, not equality.

## Review
What is an embedding?::A list of numbers representing data like words or images, arranged so similar items get similar numbers. #flashcard
Why are embeddings useful?::They let computers measure similarity of meaning, powering search, recommendations, and AI. #flashcard
What does it mean when two embeddings are close together?::The two items they represent are similar in meaning or content. #flashcard

## Related concepts
- [[Vector database]] — stores embeddings and finds nearby ones fast
- [[Machine learning]] — how embeddings are learned from data
- Semantic search — search powered by embedding similarity
- RAG — uses embeddings to fetch relevant context for an AI
- [[Large language model]] — relies on embeddings to represent text

> [!info]- Learn more
> - [What is Embedding? - AWS](https://aws.amazon.com/what-is/embeddings-in-machine-learning/)
> - [What are Vector Embeddings - Pinecone](https://www.pinecone.io/learn/vector-embeddings/)
> - [Embedding (machine learning) - Wikipedia](https://en.wikipedia.org/wiki/Embedding_(machine_learning))

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
