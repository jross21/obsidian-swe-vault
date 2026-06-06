---
title: "Boolean"
aliases: []
tags: ["core-concepts/fundamentals", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Fundamentals"
status: new
level: beginner
---

# Boolean

> [!abstract] In a nutshell
> A value that is either true or false.

## What it is
A Boolean is the simplest kind of value in programming: it can only ever be one of two things, true or false. There is no "maybe" and no in-between. Many other values get boiled down to a Boolean the moment a program needs to make a decision.

Think of a light switch. It is either on or off — those are the only options. A Boolean is that switch in code: a single tiny piece of data that answers a yes-or-no question.

Booleans show up everywhere a [[Conditional]] needs an answer. Comparisons like "is the score above 50?" produce a Boolean, and an [[Operator]] such as "and" or "or" combines several Booleans into one final true/false result.

> [!tip] Why it matters
> - It is the basis of all decision-making and logic in code.
> - Every `if` statement, every filter, every "should I do this?" check ultimately rests on a Boolean.
> - Naming Booleans clearly (like `is_active` or `has_access`) makes code read almost like plain English.

## Example
```python
is_active = True
if is_active:
    print("Welcome back")
```
`is_active` holds a single true/false value that the [[Conditional]] reads to decide what to do.

> [!warning] Common pitfalls
> - Confusing the Boolean `True` with the text string `"True"` — they look similar but behave very differently.
> - Writing clumsy double-checks like `if is_active == True` when `if is_active` already means the same thing.
> - Forgetting that comparisons (`>`, `==`) and logic words (`and`, `or`) produce Booleans, and trying to use their result as a number.

## Review
What are the only two possible values of a Boolean?::True and false — there is no "maybe" or in-between. #flashcard
Why are Booleans the basis of decision-making in code?::Every if statement, filter, and yes/no check ultimately rests on a Boolean true/false result. #flashcard
Why is `if is_active == True` considered clumsy?::Because `if is_active` already means the same thing when the value is a Boolean. #flashcard

> [!info]- Learn more
> - [Boolean data type - Wikipedia](https://en.wikipedia.org/wiki/Boolean_data_type)
> - [Boolean Data Type - GeeksforGeeks](https://www.geeksforgeeks.org/python/boolean-data-type/)

## Related concepts
- [[Conditional]] — Code that runs only when a condition is true, choosing between paths.
- [[Operator]] — A symbol that performs an action on values: math (+ -), comparison (> ==), or logic (and/or).

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
