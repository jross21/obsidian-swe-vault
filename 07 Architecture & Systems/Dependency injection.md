---
title: "Dependency injection"
aliases: []
tags: ["architecture/design-patterns", "type/concept", "topic/security", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Design patterns"
status: new
level: advanced
---

# Dependency injection

> [!abstract] In a nutshell
> Giving a component the things it depends on from outside, instead of having it create them itself.

## What it is
Most pieces of code need other pieces to do their job. A code that sends email needs an email service; a code that saves orders needs a database connection. Those needed pieces are called "dependencies." Dependency injection means handing those dependencies *into* the code from the outside, rather than having the code build them on its own.

The benefit is flexibility. If a class builds its own database connection inside itself, it's stuck with that exact connection forever, and testing it is hard. If you instead pass the connection in, you can swap it for a different one, or a fake one for testing, without touching the class.

Think of a coffee machine that takes a water filter. A bad design would weld a specific filter permanently inside. A good design lets you slide a filter in from outside, so you can replace it, upgrade it, or pop in a test cartridge. Dependency injection is sliding the filter in instead of welding it in place.

> [!tip] Why it matters
> - Makes code far easier to test, because you can inject fake or simplified dependencies.
> - Lets you swap implementations (real vs. mock, one database vs. another) without rewriting the class.
> - Reduces Coupling by separating *using* a thing from *creating* it.
> - Underpins many frameworks (Spring, Angular, .NET) that wire your app together for you.

## Example
```python
# Without DI: the class creates its own dependency (rigid)
class OrderService:
    def __init__(self):
        self.db = PostgresDatabase()  # locked in

# With DI: the dependency is passed in (flexible)
class OrderService:
    def __init__(self, db):
        self.db = db  # caller decides what db is

service = OrderService(PostgresDatabase())   # real
test_service = OrderService(FakeDatabase())  # for testing
```
The second version lets the caller decide which database to use, so testing and swapping become easy.

## Diagram
```mermaid
flowchart LR
    Injector["Injector or framework"] -->|provides| Dependency["Database connection"]
    Injector -->|injects into| Service["OrderService"]
    Dependency --> Service
    Service --> Work["Does its job"]
```

> [!warning] Common pitfalls
> - Over-injecting tiny or trivial dependencies adds ceremony without much benefit.
> - Heavy DI frameworks can make the flow of a program harder to trace ("magic" wiring).
> - A class that needs a huge number of injected dependencies is often a sign it's doing too much.

## Review
What does dependency injection do?::It supplies a component's dependencies from outside instead of letting it create them. #flashcard
Why does dependency injection make testing easier?::You can inject fake or simplified dependencies in place of real ones. #flashcard
What design quality does dependency injection improve?::It reduces coupling by separating using a dependency from creating it. #flashcard

## Connections
prerequisite:: [[Factory pattern]], [[Interface]]

## Related concepts
- Coupling — the tightness of dependencies that DI helps loosen
- Loose coupling — the goal DI moves you toward
- [[Factory pattern]] — often used to construct the objects DI injects
- Unit testing — benefits hugely from injectable fakes and mocks
- [[Interface]] — what injected dependencies are usually typed against

> [!info]- Learn more
> - [Dependency injection - Wikipedia](https://en.wikipedia.org/wiki/Dependency_injection)
> - [A quick intro to Dependency Injection - freeCodeCamp](https://www.freecodecamp.org/news/a-quick-intro-to-dependency-injection-what-it-is-and-when-to-use-it-7578c84fa88f/)
> - [Dependency injection - .NET, Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/core/extensions/dependency-injection/overview)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
