---
title: "dbt"
aliases: []
tags: ["databases/more-concepts", "type/concept"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# dbt

> [!abstract] In a nutshell
> A tool that lets data teams transform raw data inside a warehouse using plain SQL, with software-engineering practices like testing and version control.

## What it is
dbt (short for "data build tool") helps clean up and reshape data that's already sitting in a data warehouse. Raw data is usually messy — spread across many tables, full of duplicates, named inconsistently. dbt lets you write SQL queries that turn that mess into tidy, trustworthy tables that analysts can actually use.

The key idea is that dbt only does the *transform* step — the "T" in ELT. It doesn't pull data in or load it; it reshapes what's already there. You write each transformation as a *model* (a SQL SELECT statement), and dbt figures out the right order to run them and how they depend on each other.

Think of dbt like a kitchen prep station in a restaurant. The raw ingredients (data) have already been delivered to the fridge (the warehouse). dbt is the prep cook who chops, mixes, and arranges everything into ready-to-cook portions, following written recipes (models) so every dish comes out consistent.

> [!tip] Why it matters
> - Lets anyone who knows SQL build reliable, reusable data transformations.
> - Brings software discipline to data: version control, automated tests, and documentation.
> - Tracks *lineage* — you can see exactly which raw tables feed each report.
> - Change a model once and the fix flows to everything that depends on it.

## Example
```sql
-- A dbt model: models/clean_customers.sql
SELECT
  id AS customer_id,
  LOWER(email) AS email,
  created_at::date AS signup_date
FROM raw.customers
WHERE email IS NOT NULL
```
dbt runs this SELECT and saves the tidy result as a reusable table other models and reports can build on.

## Diagram
```mermaid
flowchart LR
  R[Raw tables in warehouse] --> M1[Model: clean_customers]
  R --> M2[Model: clean_orders]
  M1 --> M3[Model: customer_revenue]
  M2 --> M3
  M3 --> BI[Dashboards and reports]
```

> [!warning] Common pitfalls
> - Expecting dbt to extract or load data — it only transforms what's already in the warehouse.
> - Skipping tests, so broken data slips into reports unnoticed.
> - Writing one giant model instead of small, reusable ones.
> - Ignoring lineage and creating tangled dependencies that are hard to change.

## Review
What does dbt do?::It transforms raw data already in a warehouse into clean, reusable tables using SQL. #flashcard
Which step of ELT does dbt handle?::The transform step — it does not extract or load data. #flashcard
What is a dbt model?::A SQL SELECT statement that defines one transformation, which dbt turns into a table or view. #flashcard

## Related concepts
- [[SQL]] — the language dbt models are written in
- [[Data warehouse]] — where dbt runs its transformations
- [[Snowflake]] — a common warehouse dbt works with
- [[Analytics]] — what the cleaned data ultimately powers
- [[Version control]] — a practice dbt brings into data work

> [!info]- Learn more
> - [What is dbt? - dbt Developer Hub](https://docs.getdbt.com/docs/introduction)
> - [dbt Overview: What is dbt - Analytics8](https://www.analytics8.com/blog/dbt-overview-what-is-dbt-and-what-can-it-do-for-my-data-pipeline/)
> - [Data build tool - Wikipedia](https://en.wikipedia.org/wiki/Data_build_tool)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
