---
title: "Analytics"
aliases: []
tags: ["databases/more-concepts", "type/concept"]
category: "Databases & Data"
sub-category: "More concepts"
status: new
level: intermediate
---

# Analytics

> [!abstract] In a nutshell
> The practice of examining data to find patterns and insights that help people make better decisions.

## What it is
Analytics is the work of turning raw data into useful understanding. On its own, a pile of numbers — sales figures, clicks, sign-ups — doesn't tell you much. Analytics takes that data and answers questions: What happened? Why did it happen? What's likely to happen next?

It usually involves collecting data, cleaning it up, and then summarizing or visualizing it through charts, dashboards, and reports. The goal is always practical: to spot trends, catch problems early, and guide real decisions rather than guessing.

Think of analytics like a doctor reviewing your medical tests. The raw test results are just numbers on a page. The doctor interprets them — your blood pressure is trending up, this explains the headaches, here's what to watch for — turning data into advice you can act on.

> [!tip] Why it matters
> - Helps businesses decide what's working and what to change, backed by evidence.
> - Spots trends and problems early instead of reacting too late.
> - Different flavors answer different questions: *descriptive* (what happened), *diagnostic* (why), *predictive* (what's next).
> - Powers everything from product features to marketing to fraud detection.

## Example
```sql
-- A descriptive analytics query: which products sell best?
SELECT product_name, SUM(quantity) AS units_sold
FROM orders
GROUP BY product_name
ORDER BY units_sold DESC
LIMIT 5;
```
This summarizes thousands of orders into a clear answer: the top five best-selling products.

## Diagram
```mermaid
flowchart LR
  D[Raw data] --> C[Clean and prepare]
  C --> A[Analyze and summarize]
  A --> V[Charts and dashboards]
  V --> DEC[Better decisions]
```

> [!warning] Common pitfalls
> - Drawing conclusions from messy or incomplete data — garbage in, garbage out.
> - Confusing correlation with cause, assuming one thing made another happen.
> - Building flashy dashboards no one actually uses for decisions.
> - Ignoring sample size and treating tiny numbers as meaningful trends.

## Review
What is analytics?::The practice of examining data to find patterns and insights that guide better decisions. #flashcard
What is descriptive analytics?::Analysis that summarizes what has already happened, like a sales report. #flashcard
What is the difference between descriptive and predictive analytics?::Descriptive explains what happened; predictive estimates what is likely to happen next. #flashcard

## Related concepts
- [[Data warehouse]] — where analytics data is often stored
- [[SQL]] — the common language for querying data to analyze
- Business intelligence — the broader field analytics sits within
- [[Snowflake]] — a platform used to run large-scale analytics
- [[dbt]] — a tool that prepares data for analysis

> [!info]- Learn more
> - [What Is Business Intelligence (BI)? - IBM](https://www.ibm.com/think/topics/business-intelligence)
> - [Business intelligence vs. business analytics - Tableau](https://www.tableau.com/analytics/business-analytics-vs-data-analytics)

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
