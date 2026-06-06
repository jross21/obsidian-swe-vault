---
title: "Library vs Framework"
tags: ["comparison", "type/comparison"]
status: new
level: beginner
---

# Library vs Framework

> A [[Library]] is code you call when you need it, while a [[Framework]] is a structure that calls your code and dictates the overall shape of your app.

## TL;DR
Reach for a [[Library]] when you want a focused tool you stay in control of; reach for a [[Framework]] when you want an opinionated scaffold that handles the wiring for you.

## Side by side
| Aspect | [[Library]] | [[Framework]] |
| --- | --- | --- |
| Who is in control | You call it | It calls you |
| Inversion of control | No | Yes |
| Scope | Narrow, one job | Broad, whole app |
| Flexibility | High, mix and match | Lower, follow conventions |
| Learning curve | Usually small | Usually larger |
| Examples | Lodash, Requests | [[React]], Django, Rails |

## When to use which
- **Choose [[Library]] when** … you need a single capability, want to keep full control of program flow, or are adding to an existing codebase.
- **Choose [[Framework]] when** … starting a new app, you want built-in structure and conventions, or you value speed over fine-grained control.

## Related
- [[Library]]
- [[Framework]]
- Inversion of control
- [[API]]

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
