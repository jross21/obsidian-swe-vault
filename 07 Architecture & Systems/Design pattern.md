---
title: "Design pattern"
aliases: []
tags: ["architecture/concept", "type/concept", "topic/architecture"]
category: "Architecture & Systems"
sub-category: "Concept"
status: new
level: intermediate
---

# Design pattern

> [!abstract] In a nutshell
> A proven, reusable solution to a common software design problem.

## What it is
A design pattern is not code you copy and paste. It's a well-known template for how to structure code to solve a problem that programmers keep running into. Someone smart already worked out a good approach, gave it a name, and now everyone can reuse the idea instead of reinventing it.

Patterns also give developers a shared vocabulary. Saying "let's use a Factory here" instantly tells another developer how the code will be organized, the same way "let's make this a sandwich" tells a cook roughly what to build without spelling out every step.

Think of cooking recipes versus a chef's repertoire of techniques. A "braise" or a "roux" is a named technique any cook understands and can apply to many dishes. Design patterns are those techniques for code — reusable, named, and instantly recognizable to people who know them.

> [!tip] Why it matters
> - Gives teams a shared vocabulary, so "use an Observer" communicates a whole structure in two words.
> - Offers battle-tested approaches, so you avoid re-discovering mistakes others already solved.
> - Makes code easier for new developers to read when they recognize familiar patterns.

## Example
Three of the most famous patterns:

- **Singleton** — ensures there's only ever one instance of something (like a single shared configuration [[Object]]).
- **Factory** — a dedicated piece of code whose job is to create objects, hiding the messy details of how.
- **Observer** — lets objects "subscribe" so they're notified when something changes (the idea behind [[Event-driven architecture]]).

These come from the influential "Gang of Four" patterns book and show up across [[Object-oriented programming]].

> [!warning] Common pitfalls
> - Overusing patterns — forcing a Singleton or Factory where a plain [[Function]] would be simpler adds needless complexity.
> - Treating them as rules to memorize rather than tools to reach for when the problem actually fits.
> - Cargo-culting: applying a pattern because it sounds professional, not because it solves your real problem.
> - Forgetting that some classic patterns are workarounds for older languages and may be unnecessary in modern ones.

## Review
Is a design pattern code you copy and paste?::No — it's a named, reusable template for how to structure code to solve a recurring problem, not literal code; you adapt the idea to your situation. #flashcard
Besides reusable solutions, what other benefit do design patterns give a team?::A shared vocabulary — saying "use an Observer" or "use a Factory" instantly communicates a whole structure in a couple of words. #flashcard
What do the Singleton, Factory, and Observer patterns each do?::Singleton ensures only one instance of something exists; Factory is dedicated code that creates objects while hiding the details; Observer lets objects subscribe to be notified when something changes. #flashcard

> [!info]- Learn more
> - [Gang of Four (GOF) Design Patterns (GeeksforGeeks)](https://www.geeksforgeeks.org/system-design/gang-of-four-gof-design-patterns/)
> - [Gang of 4 Design Patterns Explained (DigitalOcean)](https://www.digitalocean.com/community/tutorials/gangs-of-four-gof-design-patterns)

## Related concepts
- [[Architecture]]
- [[MVC]] — A way to split an app into data (model), display (view), and logic that connects them (controller).
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
