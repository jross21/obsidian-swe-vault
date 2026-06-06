---
title: "Feature engineering"
aliases: []
tags: ["databases/ai-and-ml", "type/concept", "topic/ai"]
category: "Databases & Data"
sub-category: "AI & ML"
status: new
level: intermediate
---

# Feature engineering

> [!abstract] In a nutshell
> Crafting the input variables (features) that make a machine learning model work well.

## What it is
A [[machine learning]] model learns from **features**, which are the individual input variables it looks at to make a prediction. **Feature engineering** is the craft of creating, transforming, and selecting those features from raw data so the model has the most useful signal to learn from.

Raw data rarely arrives in a form a model can use well. A timestamp like "2026-06-05 14:30" means little on its own, but you can turn it into features like "is it a weekday," "is it work hours," or "hours since last purchase." Those derived features make hidden patterns obvious to the model.

It's like prepping ingredients before cooking. You don't throw a whole onion and unpeeled potatoes into the pot. You chop, peel, and measure first. Feature engineering is that prep work for data: the better you prepare the inputs, the better the final dish.

> [!tip] Why it matters
> - Often the single biggest lever on model quality. Good features beat a fancier algorithm fed raw data.
> - Helps reduce both [[overfitting]] and [[underfitting]] by giving the model cleaner, more relevant signal.
> - Makes models more interpretable, since well-named features explain *why* a prediction was made.

## Example
Turning raw columns into model-ready features:

```python
# Raw data: a purchase timestamp and a price
df["hour"] = df["timestamp"].dt.hour
df["is_work_hours"] = df["hour"].between(9, 17)
df["total"] = df["price"] * df["quantity"]   # a new derived feature
```

Three new, meaningful features built from columns the model couldn't use directly.

## Diagram
```mermaid
flowchart LR
    A[Raw data] --> B[Clean and transform]
    B --> C[Create new features]
    C --> D[Select best features]
    D --> E[Train model]
```

> [!warning] Common pitfalls
> - Leaking future information into a feature, so the model looks great in testing but cheats by seeing answers it won't have in production.
> - Creating hundreds of features without checking which actually help, which adds noise.
> - Forgetting to apply the exact same transformations at prediction time as at training time.
> - Encoding categories or scaling values inconsistently between training and live data.

## Review
What is feature engineering?::The process of creating, transforming, and selecting input variables from raw data to improve a model. #flashcard
Why is feature engineering important?::Better features usually improve accuracy more than a more complex algorithm fed raw data. #flashcard
What is data leakage in feature engineering?::Accidentally building a feature from information the model won't actually have at prediction time. #flashcard

## Related concepts
- [[Machine learning]] — the field that consumes engineered features.
- [[Dataset]] — the raw material features are built from.
- [[Overfitting]] — careful features help avoid memorizing noise.
- [[Model]] — what features ultimately feed into.

> [!info]- Learn more
> - [Feature Engineering in Machine Learning: A Practical Guide | DataCamp](https://www.datacamp.com/tutorial/feature-engineering)
> - [Feature engineering - Wikipedia](https://en.wikipedia.org/wiki/Feature_engineering)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
