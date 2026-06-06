---
title: "Ruby on Rails"
aliases: []
tags: ["backend/framework", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Framework"
status: new
level: intermediate
---

# Ruby on Rails

> [!abstract] In a nutshell
> An opinionated Ruby framework famous for rapid web development.

## What it is
Ruby on Rails (usually just "Rails") is a framework for building web apps in the [[Ruby]] language. Its defining philosophy is *convention over configuration*: instead of asking you to make hundreds of small setup decisions, Rails assumes sensible defaults. If you follow its naming and folder conventions, an enormous amount of code "just works" without you wiring it together.

That opinionated approach is what makes Rails famous for speed. A solo developer or tiny team can go from idea to working app remarkably fast, because Rails handles routing, database access through its [[ORM]], and the connective tissue of a typical web app. It's organized around the [[MVC]] pattern, splitting data, display, and logic into predictable places.

Think of Rails like a meal-kit delivery service. The ingredients are pre-measured and the recipe is laid out step by step, so you cook a great dinner quickly — as long as you follow the recipe. Wander off and improvise, and you lose most of the convenience.

> [!tip] Why it matters
> - Convention-over-configuration lets small teams move fast and ship products quickly, which made it a startup favorite.
> - A rich ecosystem of reusable "gems" means many features are a quick install away.
> - Its strong conventions make Rails codebases feel familiar across different projects.

## Example
Generating a full set of pages to create, read, update, and delete a resource takes a single command:

```
rails generate scaffold Post title:string body:text
```

Rails creates the model, database table, controller, and views — a working CRUD feature with almost no hand-written code.

> [!warning] Common pitfalls
> - The "magic" that makes Rails fast can be confusing when you need to understand what's happening behind the scenes.
> - Straying from Rails conventions often means losing its benefits and fighting the framework.
> - Convenience features like loading related records can quietly cause slow, inefficient database queries.
> - Assuming "fast to build" means "automatically scalable" — large Rails apps still need careful performance work.

## Review
What is Rails's defining philosophy of "convention over configuration"?::Rails assumes sensible defaults so that if you follow its naming and folder conventions, an enormous amount of code "just works" without manual wiring. #flashcard
Why is Rails famous for rapid development?::Its opinionated conventions handle routing, database access via its ORM, and the connective tissue of a web app, letting small teams go from idea to working app very fast. #flashcard
What happens if you stray from Rails conventions?::You often lose its benefits and end up fighting the framework instead of working with it. #flashcard

> [!info]- Learn more
> - [Ruby on Rails (official site)](https://rubyonrails.org/)
> - [Convention over configuration (Wikipedia)](https://en.wikipedia.org/wiki/Convention_over_configuration)

## Related concepts
- [[Ruby]] — A developer-friendly, expressive language famous for the Rails web framework.
- [[MVC]] — A way to split an app into data (model), display (view), and logic that connects them (controller).
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*