---
title: "MVC (Model-View-Controller)"
aliases: ["Model-View-Controller", "MVC (Model-View-Controller)"]
tags: ["backend/pattern", "type/concept", "topic/ai", "topic/architecture"]
category: "Backend, APIs & Servers"
sub-category: "Pattern"
status: new
level: intermediate
---

# MVC

> [!abstract] In a nutshell
> A way to split an app into data (model), display (view), and logic that connects them (controller).

## What it is
MVC stands for Model-View-Controller, a classic way of organizing an app into three clear parts so the code doesn't turn into a tangled mess. The **Model** is the data and the rules around it (think users, orders, the database). The **View** is what the user sees (the pages, the layout). The **Controller** is the go-between: it takes a request, asks the model for data, and chooses which view to show.

The point of this split is *separation of concerns*. Each part has one job, so you can change how something looks (view) without touching how data is stored (model), and vice versa. This keeps a growing codebase understandable and makes teamwork easier, since people can work on different parts without stepping on each other.

Think of a restaurant. The kitchen and pantry are the model (where the food and recipes live). The plated dish on your table is the view (what you actually experience). The waiter is the controller — taking your order, relaying it to the kitchen, and bringing back the right plate. Nobody does everyone else's job.

> [!tip] Why it matters
> - It's a classic structure that keeps [[Backend|backends]] organized and predictable as they grow.
> - The clean separation makes code easier to test, maintain, and reason about.
> - Because it's so common, recognizing MVC helps you find your way around unfamiliar projects fast.

## Example
Many frameworks are built around MVC. In [[Ruby on Rails]] or [[Django]], a typical "show a blog post" flow looks like: the Controller receives the request for `/posts/5`, asks the Model for post number 5 from the database, then hands that data to the View, which renders the HTML page the reader sees.

## Diagram
```mermaid
flowchart LR
    User[User] -->|Request| Controller[Controller]
    Controller -->|Ask for data| Model[Model and database]
    Model -->|Return data| Controller
    Controller -->|Hand data| View[View]
    View -->|Rendered page| User
```

> [!warning] Common pitfalls
> - Letting too much logic pile into the controller, creating "fat controllers" that become hard to maintain.
> - Blurring the lines — for example, putting business rules in the view — which defeats the whole purpose.
> - Assuming MVC is the only way to structure an app; it's one useful [[Architecture|architectural]] pattern among several.
> - Over-applying it to tiny scripts where the extra structure just adds overhead.

## Review
What are the three parts of MVC and what does each do?::Model is the data and rules around it; View is what the user sees; Controller is the go-between that takes a request, asks the model for data, and chooses which view to show. #flashcard
What is the main benefit of the MVC split (separation of concerns)?::Each part has one job, so you can change how something looks (view) without touching how data is stored (model), keeping a growing codebase understandable and easier for teams to work on in parallel. #flashcard
What is a "fat controller" and why is it a pitfall?::A controller that has too much logic piled into it, making it hard to maintain; logic should be kept properly separated. #flashcard

> [!info]- Learn more
> - [MVC (MDN Glossary)](https://developer.mozilla.org/en-US/docs/Glossary/MVC)
> - [Model–view–controller (Wikipedia)](https://en.wikipedia.org/wiki/Model%E2%80%93view%E2%80%93controller)

## Related concepts
- [[Architecture]]
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[Framework]] — A larger, opinionated structure that runs your code within its rules ('inversion of control').

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*