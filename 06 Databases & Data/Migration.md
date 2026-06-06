---
title: "Migration"
aliases: []
tags: ["databases/concept", "type/concept", "topic/data"]
category: "Databases & Data"
sub-category: "Concept"
status: new
level: intermediate
---

# Migration

> [!abstract] In a nutshell
> A versioned, repeatable change to a database's schema.

## What it is
A migration is a small, recorded script that changes the structure of a database — for example, adding a new column, creating a table, or renaming a field. Each migration captures one step in how your database's [[Schema]] evolves over time, and they're applied in order so any copy of the database can be brought up to date.

The key idea is "versioned and repeatable." Instead of someone logging into the live database and tweaking it by hand (easy to forget, impossible to undo cleanly), you write the change as code that gets checked into [[Version control]] alongside the rest of the app. Anyone on the team — and any server — can run the same migrations and end up with exactly the same database structure.

It's like a recipe written down step by step. Anyone who follows the recipe in order gets the same cake, whether they're in the kitchen today or a new cook joins next year. Hand-editing the database is like cooking from memory: it works until it doesn't.

> [!tip] Why it matters
> - Lets a whole team evolve the database safely and in sync, instead of each person guessing.
> - Changes are reviewable, repeatable, and usually reversible (a "down" migration can undo a "up").
> - The same scripts run in development, testing, and production, so there are no surprises when you ship.
> - Keeps database structure changes tied to the code that depends on them.

## Example
A typical migration file adds a column:
```sql
-- migration: add_phone_to_users
ALTER TABLE users ADD COLUMN phone VARCHAR(20);
```
Run it once and every database gets the new `phone` column. Many tools (often via an [[ORM]]) generate and track these files for you so you never lose track of which have been applied.

> [!warning] Common pitfalls
> - Editing the live database by hand instead of through a migration, so environments drift apart.
> - Writing migrations that can't be undone, leaving no safe way back if something breaks.
> - Running a destructive migration (like dropping a column) without a backup or a plan for old data.
> - Forgetting that a big migration can lock a large table and briefly take the app offline.

## Review
What is a database migration?::A small, versioned, repeatable script that changes the database schema (e.g. adding a column or table), applied in order so any copy can be brought up to date. #flashcard
Why write schema changes as migrations instead of hand-editing the live database?::Migrations are checked into version control and run identically by anyone and any server, so environments don't drift apart and changes are reviewable and reversible. #flashcard
What risk comes with a destructive migration like dropping a column?::Without a backup or plan for the old data it's irreversible, and a big migration can also lock a large table and briefly take the app offline. #flashcard

> [!info]- Learn more
> - [Versioned schema migrations — PlanetScale](https://planetscale.com/blog/versioned-schema-migrations)
> - [Migration | GORM Documentation](https://gorm.io/docs/migration.html)

## Related concepts
- [[Schema]] — The defined structure of a database: tables, columns, types, and relationships.
- [[ORM]] — A layer that lets you work with a database using your language's objects instead of raw SQL.
- [[Version control]] — Recording and managing changes to files over time so you can review or revert.

---
*Part of [[Databases & Data (MOC)|Databases & Data]]*
