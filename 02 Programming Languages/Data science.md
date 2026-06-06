---
title: "Data science"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Data science

> [!abstract] In a nutshell
> A field that combines programming, statistics, and domain knowledge to pull useful insights out of large amounts of data.

## What it is
Data science is the practice of turning raw data into knowledge you can act on. It blends several skills: writing code (often in [[Python]], [[SQL]], or [[R]]), applying [[Statistics]], and understanding the real-world problem you are trying to solve. The goal is to find patterns, make predictions, or answer questions that the data hides.

The work usually follows a cycle: gather data, clean it up (raw data is often messy), explore it, build models or run analyses, and finally explain the findings to people who will make decisions. Communication matters as much as math, because insights are useless if no one understands them.

Think of a data scientist as a detective. The data is a pile of clues, some misleading. The detective collects evidence, sorts the relevant from the irrelevant, follows patterns, and then explains "who did it" in a way the rest of the team can act on.

> [!tip] Why it matters
> - Helps organizations make decisions based on evidence rather than guesses.
> - Powers everyday tools like recommendations, fraud detection, and demand forecasting.
> - Sits at the heart of [[Machine learning]] and Artificial intelligence work.
> - Turns the flood of data companies collect into something genuinely useful.

## Example
An online store has years of purchase records. A data scientist cleans the data, then builds a model that predicts which customers are likely to stop buying. The marketing team uses those predictions to send timely offers, reducing customer loss.

```python
# A tiny taste: load sales data and look at the average order value
import pandas as pd
sales = pd.read_csv("orders.csv")
print(sales["order_total"].mean())
```

## Diagram
```mermaid
flowchart LR
    A[Collect data] --> B[Clean data]
    B --> C[Explore and visualize]
    C --> D[Build model or analysis]
    D --> E[Communicate insights]
    E --> F[Better decisions]
```

> [!warning] Common pitfalls
> - Underestimating data cleaning; messy data leads to wrong conclusions no matter how clever the model.
> - Confusing correlation with causation: two things moving together does not prove one causes the other.
> - Building complex models without checking whether they actually answer the real question.
> - Forgetting the human side; insights nobody understands or trusts go unused.

## Review
What three areas does data science combine?::Programming, statistics, and domain (subject-matter) knowledge. #flashcard
What languages are commonly used in data science?::Python, SQL, and R. #flashcard
Why is data cleaning so important?::Raw data is usually messy, and bad input leads to wrong conclusions. #flashcard

## Related concepts
- [[Statistics]] — the mathematical foundation for analyzing data
- [[Python]] — the most popular language for data science
- [[Machine learning]] — building models that learn from data
- Artificial intelligence — the broader field data science feeds into
- [[SQL]] — used to pull data out of databases

> [!info]- Learn more
> - [What is Data Science? (IBM)](https://www.ibm.com/think/topics/data-science)
> - [Data science on Wikipedia](https://en.wikipedia.org/wiki/Data_science)
> - [What Is Data Science? (Coursera)](https://www.coursera.org/articles/what-is-data-science)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
