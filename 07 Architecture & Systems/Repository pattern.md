---
title: "Repository pattern"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/web", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: intermediate
---

# Repository pattern

> [!abstract] In a nutshell
> A layer that abstracts data access so business code doesn't know about the database details.

## What it is
The repository pattern puts a clean layer between your business logic and wherever your data actually lives. Instead of sprinkling database queries throughout your app, you define a repository with intent-revealing methods like `findUserByEmail()` or `save(order)`. The business code calls those methods and never sees a line of SQL.

Behind that interface, the repository hides all the messy details: which database you use, how queries are written, whether there's caching. To the rest of the app, a repository looks like a simple in-memory collection of objects that you can add to, search, and remove from. The fact that it's really talking to a database (or a file, or a remote API) is hidden.

Think of a librarian. You don't walk into the stacks and hunt through shelves yourself; you ask the librarian "find me books by this author," and they handle where things are physically stored. If the library reorganizes its shelves, your request doesn't change at all, because the librarian absorbs that complexity for you.

> [!tip] Why it matters
> - Business logic stays clean and focused, with no database details leaking in.
> - You can swap the data source (different database, add caching, change ORM) without touching business code.
> - It makes testing easy: substitute a fake in-memory repository instead of a real database.
> - It centralizes data-access logic in one place instead of scattering queries everywhere.

## Example
The repository exposes intent, not SQL; business code never knows how data is fetched.

```python
class UserRepository:
    def find_by_email(self, email):
        return db.query("SELECT * FROM users WHERE email = ?", email)

# Business code stays clean and database-agnostic:
user = user_repo.find_by_email("sam@example.com")
```

If the storage changes from SQL to a cloud API, only the repository changes; the caller does not.

## Diagram
```mermaid
flowchart TD
    B[Business logic] --> R[Repository interface]
    R --> I[Concrete implementation]
    I --> DB[(Database)]
```

> [!warning] Common pitfalls
> - Letting database concepts leak through the interface, defeating the whole point of the abstraction.
> - Adding a repository over an ORM that already abstracts data access, creating a needless extra layer.
> - Building one giant repository for everything instead of focused ones per entity or aggregate.
> - Putting business rules inside the repository; it should handle data access, not domain logic.

## Review
What does the repository pattern hide from business code?::All data-access details, such as the database, queries, and ORM, behind intent-revealing methods. #flashcard
Why does the repository pattern help with testing?::You can swap the real database for a fake in-memory repository, so tests don't need a real data store. #flashcard
What does a repository look like to the rest of the app?::An in-memory collection of domain objects you can add to, search, and remove from. #flashcard

## Related concepts
- [[Abstraction]] — the core idea of hiding data-access detail
- [[ORM (Object-relational mapping)]] — often used inside a repository implementation
- [[Dependency injection]] — how repositories are usually supplied to business code
- [[Facade pattern]] — another simplifying layer over complexity
- [[Separation of concerns]] — splitting data access from business logic

> [!info]- Learn more
> - [Repository Pattern (DevIQ)](https://deviq.com/design-patterns/repository-pattern/)
> - [Repository Pattern in Java (Java Design Patterns)](https://java-design-patterns.com/patterns/repository/)
> - [Designing the infrastructure persistence layer (Microsoft Learn)](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/infrastructure-persistence-layer-design)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
