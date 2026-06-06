---
title: "Null safety"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: intermediate
---

# Null safety

> [!abstract] In a nutshell
> Language features that prevent the classic crash of using a value that is null/undefined.

## What it is
"Null" (or `nil`, `None`, `undefined`) means "there's nothing here." The trouble is that programs constantly try to *use* values, and if a value is secretly null when you reach for one of its parts, the program crashes — the infamous NullPointerException. Null safety is a set of language features that catch this danger *before* it can crash you, ideally while you're still writing code.

Languages do this in a couple of ways. Some build nullability into the Type system: a variable's type says whether it's allowed to be null, and the compiler refuses to let you use a possibly-null value without first checking it. Others provide a wrapper type — `Optional`, `Maybe`, `Option` — that forces you to acknowledge "this might be empty" before you can get at the contents.

Think of a vending machine slot that might be empty. Null safety is the machine refusing to dispense until it confirms there's actually a snack in the slot — instead of dropping a brick on your foot when the slot turns out to be empty.

> [!tip] Why it matters
> - Turns runtime crashes into compile-time errors you fix early.
> - Makes "might be missing" explicit, so callers can't forget to handle the empty case.
> - Removes one of the most common bugs in software (Tony Hoare called null his "billion-dollar mistake").
> - Improves code clarity: types document exactly which values can be absent.

## Example
```kotlin
// Kotlin: the '?' marks a type as nullable
var name: String  = "Ada"   // can never be null
var nick: String? = null    // may be null

// println(nick.length)     // compile error: nick might be null
println(nick?.length)       // safe call -> prints null, no crash
println(nick?.length ?: 0)  // fall back to 0 if null
```
The `?` tells the compiler `nick` could be empty, and `?.` / `?:` force you to handle that case safely.

## Diagram
```mermaid
flowchart TD
    A[Access a value] --> B{Could it be null?}
    B -- declared non-null --> C[Use directly, safe]
    B -- declared nullable --> D{Did you check it?}
    D -- yes --> E[Use safely]
    D -- no --> F[Compiler error before running]
```

> [!warning] Common pitfalls
> - Using an "escape hatch" like Kotlin's `!!` or Java's `.get()` that bypasses the safety and re-introduces crashes.
> - Treating `Optional` as just another wrapper and never actually checking whether it's present.
> - Assuming null safety protects you across boundaries to languages or libraries that don't enforce it.
> - Confusing "null" (intentionally empty) with "undefined" or default values — they can behave differently.

## Review
What classic crash does null safety prevent?::Using a value that is null/undefined, which causes a NullPointerException or similar crash. #flashcard
Name two ways languages provide null safety.::Building nullability into the type system (so the compiler checks it) and offering Optional/Maybe wrapper types. #flashcard

## Related concepts
- Type system — where null-safety rules are usually enforced.
- Optional type — a wrapper representing "value present or absent."
- Exception handling — how unhandled null errors surface at runtime.
- [[Static typing]] — enables catching null mistakes at compile time.
- Defensive programming — guarding against missing or bad inputs.

> [!info]- Learn more
> - [Null safety - Kotlin Documentation](https://kotlinlang.org/docs/null-safety.html)
> - [Tired of Null Pointer Exceptions? Use Java SE 8's Optional! - Oracle](https://www.oracle.com/technical-resources/articles/java/java8-optional.html)
> - [Void safety - Wikipedia](https://en.wikipedia.org/wiki/Void_safety)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
