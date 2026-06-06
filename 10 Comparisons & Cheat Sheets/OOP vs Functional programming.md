---
title: "OOP vs Functional programming"
tags: ["comparison", "type/comparison"]
status: new
level: intermediate
---

# OOP vs Functional programming

> [[Object-oriented programming]] organizes code around objects that bundle state and behavior, while [[Functional programming]] organizes code around pure functions and avoids shared mutable state.

## TL;DR
Reach for [[Object-oriented programming]] when modeling entities with identity and behavior; reach for [[Functional programming]] when transforming data with predictable, composable steps.

## Side by side
| Aspect | [[Object-oriented programming]] | [[Functional programming]] |
| --- | --- | --- |
| Core unit | Objects and classes | Pure functions |
| State | Encapsulated, often mutable | Immutable, avoided |
| Building block | Methods on objects | Function composition |
| Side effects | Common and managed | Minimized and isolated |
| Reuse via | Inheritance, polymorphism | Higher-order functions |
| Reasoning | Around identity and lifecycle | Around inputs to outputs |
| Examples | Java, C#, Ruby | Haskell, Elixir, Clojure |

## When to use which
- **Choose [[Object-oriented programming]] when** … modeling real-world entities, building large systems with clear boundaries, or working in an OOP-first ecosystem.
- **Choose [[Functional programming]] when** … transforming data pipelines, needing easy testing and concurrency, or wanting fewer bugs from shared mutable state.

## Related
- [[Object-oriented programming]]
- [[Functional programming]]
- [[Immutability]]
- [[Pure function]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
