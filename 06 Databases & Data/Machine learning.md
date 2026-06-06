---
title: "Machine learning"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Machine learning

> [!abstract] In a nutshell
> Teaching computers to find patterns and make predictions from data instead of following hand-written rules.

## What it is
Normally, a program does exactly what a human told it to do, step by step. Machine learning flips that around: instead of writing the rules yourself, you show the computer lots of examples and let it figure out the rules on its own. It looks for patterns in the data and uses them to make predictions about things it has never seen before.

A classic definition from the 1950s calls it giving computers "the ability to learn without being explicitly programmed." In practice, you feed an algorithm a pile of examples (say, thousands of photos labelled "cat" or "dog"), and it gradually adjusts itself until it can tell new photos apart.

Think of teaching a child to recognise dogs. You don't hand them a checklist of fur length, ear shape, and tail position. You just point at dogs over and over until they get the idea. Machine learning works the same way: lots of examples, and the pattern sinks in.

> [!tip] Why it matters
> - It powers things that are too messy to write rules for: spam filters, recommendations, face unlock, voice assistants, fraud detection.
> - It improves as it sees more data, so systems can get better over time instead of needing a rewrite.
> - It is the foundation under modern Artificial intelligence, including [[Large language model]]s.

## Example
A simple spam filter learns from examples instead of a fixed rule list:

```python
from sklearn.naive_bayes import MultinomialNB

# emails turned into numbers, plus their labels (1 = spam, 0 = not spam)
model = MultinomialNB()
model.fit(training_emails, training_labels)   # learn from examples

prediction = model.predict(new_email)          # guess on something new
```

The model was never told "the word FREE means spam" — it learned that pattern from the data.

## Diagram
```mermaid
flowchart LR
    A[Lots of examples] --> B[Learning algorithm]
    B --> C[Trained model]
    D[New unseen input] --> C
    C --> E[Prediction]
```

> [!warning] Common pitfalls
> - "More data" is not always the fix — bad or biased data teaches bad patterns ("garbage in, garbage out").
> - A model that aces the training examples but fails on new data is overfitting, not learning.
> - Machine learning predicts; it does not "understand." It can be confidently wrong.
> - It is not magic — picking the right features and cleaning the data is most of the real work.

## Review
What does machine learning learn from instead of explicit rules?::Examples in data, by finding patterns. #flashcard
Name one everyday product powered by machine learning.::Spam filters, recommendations, voice assistants, or fraud detection. #flashcard
What happens when training data is biased?::The model learns and repeats that bias — garbage in, garbage out. #flashcard

## Connections
prerequisite:: [[Model]], [[Dataset]]

## Related concepts
- Artificial intelligence — the broader field machine learning sits inside.
- [[Neural network]] — one popular kind of machine learning model.
- [[Model (machine learning)|Model]] — the trained result of a machine learning process.
- [[Dataset]] — the collection of examples a model learns from.
- [[Training vs inference]] — the two phases of a model's life.

> [!info]- Learn more
> - [What is Machine Learning? | IBM](https://www.ibm.com/think/topics/machine-learning)
> - [Machine Learning Tutorial - GeeksforGeeks](https://www.geeksforgeeks.org/machine-learning/machine-learning/)
> - [Machine learning - Wikipedia](https://en.wikipedia.org/wiki/Machine_learning)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
