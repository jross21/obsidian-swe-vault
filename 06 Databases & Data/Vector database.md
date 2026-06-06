---
title: "Vector database"
aliases: []
tags: ["databases/type", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Type"
status: new
level: intermediate
---

# Vector database

> [!abstract] In a nutshell
> A database that stores data as numeric vectors for similarity search, key to AI apps.

## What it is
A vector database stores information as **vectors** — long lists of numbers that capture the *meaning* of a piece of text, an image, or a sound. These number-lists are called [[Embedding]]s, and an AI model produces them so that similar things end up with similar numbers. The database's specialty is finding items whose vectors are "closest" to a given one — in other words, finding things that *mean* something similar, not just things that match exact words.

A normal database finds rows that match exactly: give it "dog" and it finds the word "dog." A vector database finds things that are *related in meaning*: ask for "dog" and it can surface "puppy," "canine," or "golden retriever," because their vectors sit nearby.

Think of arranging books on a shelf not by title, but by topic and tone, so that books "about the same kind of thing" sit next to each other. When you want something similar to a book you loved, you just look at its neighbors. A vector database does that with math, at huge scale.

> [!tip] Why it matters
> - Powers semantic search — results based on meaning, not exact keywords.
> - It's the backbone of "retrieval" for [[AI]] and LLM features, letting an app fetch relevant facts to feed a model.
> - Makes recommendations and "find similar" features possible across text, images, and audio.
> - Scales similarity search to millions of items far faster than checking each one by hand.

## Example
Popular options include **Pinecone** and **pgvector** (which adds vector search to PostgreSQL). A chatbot might store your help docs as [[Embedding]]s, then for each question fetch the most similar doc chunks to ground its answer — a pattern often called retrieval-augmented generation.

## Diagram
```mermaid
flowchart LR
    Q[User query] --> M[Embedding model]
    M --> V[Query vector]
    V --> DB[(Vector database)]
    DB --> N[Nearest vectors<br/>by similarity]
    N --> C[Relevant chunks returned]
```

> [!warning] Common pitfalls
> - Thinking a vector database replaces your regular database — it usually works *alongside* one, not instead of it.
> - Forgetting that results are only as good as the embedding model that produced the vectors.
> - Expecting exact answers; similarity search returns "closest," which can include near-misses.
> - Reaching for one when plain keyword search would have been simpler and good enough.

## Review
How does a vector database's search differ from a normal database's exact match?::It finds items whose vectors are closest — things related in meaning (e.g. "dog" surfaces "puppy", "canine") — rather than rows that match exact words. #flashcard
What are embeddings in the context of a vector database?::Long lists of numbers, produced by an AI model, that capture the meaning of text, images, or audio so similar things get similar vectors. #flashcard
Why is a vector database central to LLM features like RAG?::It lets an app retrieve the most semantically relevant chunks (e.g. doc snippets) to feed a model so its answers are grounded in relevant facts. #flashcard

> [!info]- Learn more
> - [What Is a Vector Database? Similarity Search & Semantic Search for AI (Weaviate)](https://weaviate.io/blog/what-is-a-vector-database)
> - [Implementing Semantic Search with Vector database - GeeksforGeeks](https://www.geeksforgeeks.org/data-science/implementing-semantic-search-with-vector-database/)

## Related concepts
- [[NoSQL database]] — Non-table databases (documents, key-value, graph, wide-column) built for flexibility/scale.
- [[Embedding]]
- [[AI]]

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
