---
title: "ETL / ELT"
aliases: ["ELT", "ETL / ELT"]
tags: ["databases/analytics", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Analytics"
status: new
level: intermediate
---

# ETL

> [!abstract] In a nutshell
> Processes to Extract data from sources, Transform it, and Load it into a warehouse (the order can vary).

## What it is
ETL stands for **Extract, Transform, Load** — the three steps for taking raw data from wherever it lives and getting it into a clean, analysis-ready form in a [[Data warehouse]]. You *extract* it from source systems (apps, spreadsheets, other databases), *transform* it (clean it up, reshape it, combine it), and *load* it into the destination.

ELT is the same three steps in a different order — Extract, **Load**, **Transform**. Here you dump the raw data into the warehouse first and transform it afterward, using the warehouse's own power to do the heavy lifting. Modern cloud warehouses are so fast that ELT has become very popular.

Think of cooking from a grocery haul. *Extract* is buying ingredients from different stores. *Transform* is washing, chopping, and prepping them. *Load* is putting the finished dishes into the fridge. ETL preps before storing; ELT stuffs the fridge first and preps when you're ready to cook.

> [!tip] Why it matters
> - It's how messy, scattered raw data becomes consistent and ready for [[Analytics]].
> - It's the core of data engineering — almost every analytics setup relies on it.
> - Automating it keeps reports and dashboards fed with reliable, up-to-date data.
> - Choosing ETL vs ELT affects cost, speed, and where your transformation logic lives.

## Example
A common modern stack: **Fivetran** extracts and loads data into **[[Snowflake]]**, then **[[dbt]]** transforms it inside the warehouse — an ELT flow. The whole thing usually runs on a schedule as a [[Data pipeline]].

> [!warning] Common pitfalls
> - Treating "transform" as an afterthought — bad transformations quietly produce wrong numbers.
> - Mixing up ETL and ELT; the order changes where and how the heavy work happens.
> - Not handling failures, so a half-finished load leaves the warehouse in a confusing state.
> - Forgetting that source schemas change over time and can silently break the pipeline.

## Review
What do the three letters in ETL stand for?::Extract (pull raw data from sources), Transform (clean and reshape it), and Load (put it into the destination). #flashcard
How does ELT differ from ETL?::ELT loads raw data into the warehouse first and transforms it there afterward, using the warehouse's power — popular because modern cloud warehouses are so fast. #flashcard
Why does choosing ETL vs ELT matter?::It affects cost, speed, and where the transformation logic lives. #flashcard

> [!info]- Learn more
> - [What is ETL (Extract, Transform, Load)? (IBM)](https://www.ibm.com/think/topics/etl)
> - [ETL vs ELT - Difference Between Data-Processing Approaches (AWS)](https://aws.amazon.com/compare/the-difference-between-etl-and-elt/)
> - [Extract, transform, load - Wikipedia](https://en.wikipedia.org/wiki/Extract,_transform,_load)

## Related concepts
- [[Data warehouse]] — A database optimized for analyzing large volumes of historical data, not day-to-day app use.
- [[Data pipeline]] — An automated flow that moves and processes data from source to destination.
- [[dbt]]

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
