---
title: "Unsupervised learning"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Unsupervised learning

> [!abstract] In a nutshell
> Finding structure or natural groupings in data that has no labels, like sorting customers into segments nobody defined in advance.

## What it is
Unsupervised learning is a style of [[Machine learning]] where you hand the algorithm a pile of data with no answers attached and ask it to find the hidden patterns on its own. There's no "correct" label saying *this is a cat* or *this customer will churn* — the machine just looks for items that resemble each other and groups them together.

The most common job is **clustering**: dividing data into groups so that things inside a group are similar and things in different groups are different. Other jobs include spotting odd data points (anomaly detection) and squeezing many features down into a few (dimensionality reduction).

Think of dumping a giant box of mixed LEGO bricks on the floor with no instructions. Nobody tells you the categories, but you'd naturally start making piles — reds here, long flat pieces there, tiny ones in the corner. You discovered the groupings yourself by noticing similarity. That's exactly what unsupervised learning does with data.

> [!tip] Why it matters
> - **No labels needed.** Labeling data by hand is slow and expensive; unsupervised learning works on raw, unlabeled data you already have.
> - **Discovery, not prediction.** It's great for exploring data when you don't yet know what you're looking for — market segmentation, fraud detection, recommendation grouping.
> - It often runs *before* other work, revealing structure that guides later [[Supervised learning]] or business decisions.

## Example
A retailer has purchase histories for 10,000 shoppers but no predefined customer types. A clustering algorithm like k-means groups them automatically:

```python
from sklearn.cluster import KMeans

# rows = customers, columns = [spend, visits_per_month, avg_basket]
model = KMeans(n_clusters=3)
segments = model.fit_predict(customer_data)
# -> [0, 2, 1, 0, 1, ...] : each customer gets a group, no labels given
```

The output might reveal "big spenders," "weekend browsers," and "deal hunters" — categories the business never explicitly defined.

## Diagram
```mermaid
flowchart LR
    A[Unlabeled data points] --> B[Clustering algorithm]
    B --> C[Group 1]
    B --> D[Group 2]
    B --> E[Group 3]
    C --> F[Similar items grouped together]
    D --> F
    E --> F
```

> [!warning] Common pitfalls
> - **You still pick the number of groups.** Algorithms like k-means need you to choose how many clusters to find, and a bad guess gives meaningless groups.
> - **No ground truth to check against.** Because there are no labels, judging whether the grouping is "right" is subjective and harder than in [[Supervised learning]].
> - **Garbage in, garbage out.** Unscaled or noisy features can dominate the similarity math, so clusters reflect units rather than meaning.
> - Confusing it with supervised learning — if your data already has target answers, you usually don't need unsupervised methods.

## Review
What does unsupervised learning work with that supervised learning does not?::Data with no labels or correct answers attached. #flashcard
What is the most common unsupervised learning task?::Clustering — grouping similar data points together. #flashcard
Why is unsupervised learning harder to evaluate?::There is no ground-truth label to compare the results against. #flashcard

## Related concepts
- [[Supervised learning]] — the counterpart that learns from labeled examples.
- [[Machine learning]] — the broader field both styles belong to.
- [[Reinforcement learning]] — a third paradigm that learns from rewards.
- [[Feature engineering]] — preparing the inputs clustering relies on.
- Model training — the process of fitting any of these algorithms to data.

> [!info]- Learn more
> - [What Is Unsupervised Learning? — IBM](https://www.ibm.com/think/topics/unsupervised-learning)
> - [What is clustering? — Google for Developers](https://developers.google.com/machine-learning/clustering/overview)
> - [Unsupervised learning — Wikipedia](https://en.wikipedia.org/wiki/Unsupervised_learning)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
