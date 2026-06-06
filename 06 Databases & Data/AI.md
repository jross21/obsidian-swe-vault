---
title: "AI"
aliases: []
tags: ["databases/more-concepts", "type/concept"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# AI

> [!abstract] In a nutshell
> Artificial intelligence is software that learns patterns from data so it can make predictions or decisions instead of following hand-written rules.

## What it is
AI (artificial intelligence) is the broad idea of getting computers to do things that normally need human smarts: recognizing a face in a photo, understanding a sentence, spotting fraud, or recommending the next song. Most modern AI works by learning from examples rather than being told exact step-by-step instructions.

In the world of databases and data, AI shows up in two big ways. First, AI *uses* data: you feed it huge amounts of stored information so it can find patterns. Second, AI *improves* the data systems themselves, for example by automatically tuning a database, picking smart indexes, or flagging unusual activity that looks like a security breach.

Think of it like training a new employee. You don't hand them a rulebook for every possible situation; you show them lots of past examples, and over time they get good at judging new cases on their own. AI learns the same way, just from data instead of experience.

> [!tip] Why it matters
> - AI turns the mountains of data companies already store into useful predictions and automation.
> - Modern data tools use AI to auto-tune performance, optimize queries, and detect anomalies.
> - Specialized [[Vector Database|vector databases]] now exist specifically to power AI features like semantic search.
> - Knowing where AI fits helps you tell hype from genuinely useful applications.

## Example
A streaming service stores every "play," "skip," and "like" in its database. An AI model learns from millions of these rows that people who like songs A and B usually also like song C. Next time you finish song B, it queues up C.

```text
Past data (rows in a database)  -->  AI model learns patterns  -->  Prediction: "You'll like song C"
```

## Diagram
```mermaid
flowchart LR
    A[Stored data] --> B[Train AI model]
    B --> C[Learned patterns]
    D[New input] --> C
    C --> E[Prediction or decision]
```

> [!warning] Common pitfalls
> - Garbage in, garbage out: AI trained on biased or messy data makes biased or wrong predictions.
> - AI predictions are probabilities, not guarantees, so treat outputs as confident guesses, not facts.
> - Calling everything "AI" hides what is actually a simple rule or formula under a buzzword.
> - Models drift over time as the world changes, so they need retraining on fresh data.

## Review
What is the core idea behind modern AI?::Learning patterns from example data instead of following hand-written rules. #flashcard
Name one way AI improves database systems themselves.::Automatic performance tuning, smart indexing, query optimization, or anomaly detection. #flashcard
Why does data quality matter so much for AI?::Models learn from the data they are given, so bad data leads to bad predictions. #flashcard

## Related concepts
- [[Machine Learning]] — the main technique that powers most modern AI.
- [[Vector Database]] — storage built to support AI-driven similarity search.
- Big Data — the large datasets AI learns from.
- [[Data Pipeline]] — how data is gathered and prepared before feeding a model.

> [!info]- Learn more
> - [Introduction to Modern AI Databases (MongoDB)](https://www.mongodb.com/resources/basics/ai-databases)
> - [Understanding AI in Database Management (TiDB)](https://www.pingcap.com/article/understanding-ai-in-database-management-transforming-dbms/)
> - [How Generative AI Is Changing the Way We Work With Databases (Built In)](https://builtin.com/articles/generative-ai-database-management)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
