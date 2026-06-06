---
title: "Pandas"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Pandas

> [!abstract] In a nutshell
> Pandas is a Python library for working with tabular data — rows and columns, like a spreadsheet — making it easy to load, clean, and analyze datasets in code.

## What it is
Pandas is one of the most popular tools in the [[Python]] world for handling structured data. Its star feature is the DataFrame: a two-dimensional table of rows and columns, much like a sheet in Excel or a table in a database. You can also work with a Series, which is just a single column. Once your data is in a DataFrame, pandas gives you a huge toolbox to filter, sort, group, combine, and summarize it with just a few lines of code.

Pandas reads data from many sources — CSV files, Excel, [[SQL]] databases, [[JSON]], and more — and turns them into DataFrames you can manipulate. It handles messy real-world data gracefully: filling in missing values, joining datasets together, and reshaping tables. It is built on top of NumPy and plays nicely with plotting libraries, so it sits at the center of most data analysis work in Python.

Think of pandas as a programmable spreadsheet. Instead of clicking and dragging in Excel, you write short instructions like "give me the average sales per region" — and pandas does it instantly, even across millions of rows.

> [!tip] Why it matters
> - The default tool for data cleaning and analysis in Python, used heavily in data science and machine learning.
> - Reads and writes dozens of formats, so it connects easily to files, databases, and APIs.
> - Handles tasks that are slow or fiddly in spreadsheets — large datasets, repeatable steps, complex joins.

## Example
```python
import pandas as pd

# Load a CSV into a DataFrame
df = pd.read_csv("sales.csv")

# Average sales grouped by region
result = df.groupby("region")["sales"].mean()
print(result)
```
Three lines load a file and compute average sales per region — work that would take many manual steps in a spreadsheet.

## Diagram
```mermaid
flowchart LR
    A[CSV, Excel, SQL, JSON] --> B[Load into DataFrame]
    B --> C[Clean and filter]
    C --> D[Group and summarize]
    D --> E[Charts or output files]
```

> [!warning] Common pitfalls
> - Confusing a Series (one column) with a DataFrame (a whole table).
> - Modifying a slice of a DataFrame and being surprised it did not change the original (the "SettingWithCopy" warning).
> - Looping row by row when a vectorized pandas operation would be far faster.
> - Loading a dataset bigger than memory; pandas keeps everything in RAM.

## Review
What is the main data structure in pandas?::The DataFrame, a two-dimensional table of rows and columns. #flashcard
What is a pandas Series?::A one-dimensional, single-column array-like structure. #flashcard
Name one common source pandas can read data from.::CSV files (also Excel, SQL, JSON). #flashcard

## Connections
prerequisite:: [[Data structure]]

## Related concepts
- [[Python]] — the language pandas is written for.
- NumPy — the numerical library pandas is built on top of.
- [[SQL]] — a query language for tables; pandas does similar joins and grouping in code.
- [[JSON]] — one of the many formats pandas can read and write.
- [[Data Structure]] — DataFrames and Series are specialized data structures.

> [!info]- Learn more
> - [pandas - Python Data Analysis Library (official site)](https://pandas.pydata.org/)
> - [Pandas Tutorial - GeeksforGeeks](https://www.geeksforgeeks.org/pandas/pandas-tutorial/)
> - [pandas-dev/pandas on GitHub](https://github.com/pandas-dev/pandas)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
