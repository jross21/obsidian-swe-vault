---
title: "Databases & Data (MOC)"
tags: [moc]
category: "Databases & Data"
---

# Databases & Data

> Map of Content for the **Databases & Data** category — 71 concepts.

Back to [[Home]] · Browse the others from there.

## Concept
- [[ACID]] — Four guarantees (Atomicity, Consistency, Isolation, Durability) that make transactions reliable.
- [[Database]] — An organized, persistent store of data that apps can query and update.
- [[Join]] — Combining rows from two or more tables based on a related column.
- [[Migration]] — A versioned, repeatable change to a database's schema.
- [[Normalization]] — Organizing data to reduce duplication by splitting it across related tables.
- [[Primary key]] — A primary key uniquely identifies a row; a foreign key links to another table's primary key.
- [[Query]] — A request to read or change data in a database.
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.
- [[Table]] — Tables hold data; rows are individual records; columns are the fields.
- [[Transaction]] — A group of database operations that all succeed or all fail together.

## Type
- [[Graph database]] — A database that stores data as nodes and relationships, ideal for highly connected data.
- [[NoSQL database]] — Non-table databases (documents, key-value, graph, wide-column) built for flexibility/scale.
- [[Relational database]] — A database storing data in tables of rows and columns with defined relationships.
- [[Time-series database]] — A database optimized for timestamped data like metrics, sensor readings, and logs.
- [[Vector database]] — A database that stores data as numeric vectors for similarity search, key to AI apps.

## Product
- [[MongoDB]] — A popular NoSQL document database storing JSON-like records.
- [[MySQL]] — A widely used open-source relational database.
- [[PostgreSQL]] — A powerful, open-source relational database known for reliability and features.
- [[Redis]] — An in-memory key-value store used for caching, queues, and fast lookups.
- [[SQLite]] — A tiny relational database stored in a single file, with no server.

## Analytics
- [[Change data capture]] — Streaming a database's row-level changes to other systems in near real time.
- [[Data lake]] — A central store that holds huge amounts of raw data in any format until it's needed.
- [[Data pipeline]] — An automated flow that moves and processes data from source to destination.
- [[Data warehouse]] — A database optimized for analyzing large volumes of historical data, not day-to-day app use.
- [[ETL]] — Processes to Extract data from sources, Transform it, and Load it into a warehouse (order varies).

## Performance
- [[Connection pool]] — A reusable set of open database connections shared by an app to avoid the cost of opening new ones.
- [[Database index]] — A lookup structure that lets a database find rows fast without scanning the whole table, like a book's index.

## Scaling
- [[Partitioning]] — Splitting a large table into smaller pieces by a key to improve performance and manageability.
- [[Replication]] — Keeping copies of data on multiple servers for reliability and faster reads.
- [[Sharding]] — Splitting one big database into smaller pieces (shards) spread across servers to handle more load.

## AI & ML
- [[AI agent]] — A system that uses a model to plan and take actions toward a goal, often calling tools in a loop.
- [[Attention mechanism]] — A technique that lets a model weigh which parts of the input matter most for each output.
- [[Backpropagation]] — The algorithm that computes how much each weight in a neural network contributed to the error.
- [[Dataset]] — The collection of examples used to train, validate, and test a machine learning model.
- [[Feature engineering]] — Crafting the input variables (features) that make a machine learning model work well.
- [[Fine-tuning]] — Further training a pretrained model on your own data to specialize it for a task.
- [[Gradient descent]] — The optimization method that nudges a model's parameters downhill to reduce its error.
- [[Hallucination]] — When an AI model confidently produces information that is plausible-sounding but false.
- [[Hyperparameter]] — A configuration set before training (like learning rate) that controls how a model learns.
- [[Large language model]] — An AI model trained on huge amounts of text that can generate and understand human-like language.
- [[Machine learning]] — Teaching computers to find patterns and make predictions from data instead of following hand-written rules.
- [[Model]] — The trained artifact that takes inputs and produces predictions after learning from data.
- [[Neural network]] — A model loosely inspired by the brain, made of layers of simple units that learn patterns from data.
- [[Overfitting]] — When a model memorizes its training data and fails to generalize to new examples.
- [[Prompt]] — The instruction or question you give a language model to get the output you want.
- [[Reinforcement learning]] — Training an agent to make decisions by rewarding good actions and penalizing bad ones.
- [[Retrieval-augmented generation]] — Giving a language model relevant retrieved documents so its answers are grounded in real data.
- [[Supervised learning]] — Training a model on labeled examples so it learns to predict the label for new inputs.
- [[Tokenization]] — Breaking text into the small units (tokens) that a language model actually processes.
- [[Training vs inference]] — Training is teaching a model from data; inference is using the finished model to make predictions.
- [[Transformer]] — The neural network architecture behind modern language models, built on the attention mechanism.
- [[Underfitting]] — When a model is too simple to capture the patterns in the data, performing poorly even on training data.
- [[Unsupervised learning]] — Finding structure or groupings in data that has no labels, like clustering customers.

## More concepts
- [[AI]]
- [[Analytics]]
- [[dbt]]
- [[Embedding]]
- [[Key-value]]
- [[Snowflake]]

## Internals
- [[Isolation level]] — How strictly a database keeps concurrent transactions from interfering, trading consistency for speed.
- [[Materialized view]] — A precomputed, stored result of a query that speeds up reads at the cost of staleness.
- [[OLTP vs OLAP]] — Transactional databases for fast day-to-day writes versus analytical ones for big read-heavy queries.
- [[Optimistic locking]] — Assuming conflicts are rare: let transactions proceed and check for clashes only at commit time.
- [[Pessimistic locking]] — Locking data up front so no one else can change it while you work, preventing conflicts.
- [[Stored procedure]] — Code stored and run inside the database itself to encapsulate logic close to the data.

## Design
- [[Denormalization]] — Deliberately duplicating data to speed up reads, trading storage and update complexity for performance.

## Data engineering
- [[Apache Kafka]] — A distributed event-streaming platform widely used as the backbone for real-time data pipelines.
- [[Batch processing]] — Processing data in large chunks on a schedule, rather than one record at a time.
- [[Data lakehouse]] — An architecture that combines a data lake's flexibility with a warehouse's structure and performance.
- [[Schema evolution]] — Changing a data schema over time without breaking systems that read older or newer data.
- [[Stream processing]] — Processing data continuously as it arrives, enabling near-real-time results.

