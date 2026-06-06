---
title: "Flask / FastAPI"
aliases: ["FastAPI", "Flask / FastAPI"]
tags: ["backend/framework", "type/concept", "topic/web"]
category: "Backend, APIs & Servers"
sub-category: "Framework"
status: new
level: intermediate
---

# Flask

> [!abstract] In a nutshell
> Lightweight Python web frameworks for building APIs; FastAPI is the modern, fast option with built-in typing.

## What it is
Flask and FastAPI are two small, flexible frameworks for writing the server side of apps in [[Python]]. Unlike "batteries included" [[Django]], they start tiny and let you add only the pieces you need. That makes them a favorite for building APIs — especially JSON [[REST API|REST APIs]] — and small [[Microservices]].

Flask is the older, minimalist classic: simple to learn, with a huge ecosystem of optional add-ons. FastAPI is the newer, modern cousin. It's built for speed and uses Python's type hints to automatically validate incoming data and generate interactive API documentation for free, which removes a lot of boilerplate and catches mistakes early.

Think of these as a basic toolbox rather than a furnished apartment. You pick exactly which tools to add, so the result stays light and tailored. FastAPI is like that toolbox upgraded with a label-maker and a built-in instruction sheet that writes itself.

> [!tip] Why it matters
> - They're great for APIs and microservices where you want control and a small footprint.
> - FastAPI is a current favorite because its typing catches bugs and auto-generates docs, saving real time.
> - The lightweight approach keeps simple projects simple instead of dragging in features you won't use.

## Example
A minimal FastAPI endpoint using type hints, which automatically validates the input and documents itself:

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/items/{item_id}")
def read_item(item_id: int):   # 'int' is enforced automatically
    return {"item_id": item_id}
```

Requesting `/items/7` returns `{"item_id": 7}`; a non-number returns a clear validation error.

## Diagram
```mermaid
flowchart LR
    Client[Client] --> Route[Route decorator]
    Route --> Handler[Handler function]
    Handler --> Validate[Type hints validate input]
    Validate --> Logic[Business logic]
    Logic --> JSON[Return JSON response]
    JSON --> Client
```

> [!warning] Common pitfalls
> - Because they're minimal, you must add and configure extras (database, [[Authentication vs authorization|auth]]) yourself — more freedom, more responsibility.
> - Confusing the two: Flask is the lightweight classic, FastAPI is the typed, async-friendly modern option.
> - Ignoring FastAPI's type hints throws away its biggest advantages (validation and auto-docs).
> - Reaching for these on a large, feature-rich app where [[Django]]'s built-ins would save more work.

## Review
How do Flask and FastAPI differ from "batteries included" Django?::They start tiny and let you add only the pieces you need, making them favorites for APIs and small microservices rather than feature-rich apps. #flashcard
What does FastAPI gain from using Python's type hints?::It automatically validates incoming data and generates interactive API documentation for free, reducing boilerplate and catching mistakes early. #flashcard
What is the key difference between Flask and FastAPI?::Flask is the older minimalist classic; FastAPI is the newer, typed, async-friendly option built for speed. #flashcard

> [!info]- Learn more
> - [FastAPI documentation (official)](https://fastapi.tiangolo.com/)
> - [FastAPI vs Flask: key differences (Codecademy)](https://www.codecademy.com/article/fastapi-vs-flask-key-differences-performance-and-use-cases)

## Related concepts
- [[Python]] — A readable, beginner-friendly language used for web, data, AI, scripting, and automation.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*