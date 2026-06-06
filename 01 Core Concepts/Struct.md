---
title: "Struct"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: beginner
---

# Struct

> [!abstract] In a nutshell
> A lightweight custom type that bundles several related fields together under one name, often stored directly by value.

## What it is
When several pieces of data naturally belong together, like a point's `x` and `y`, or a person's name, age, and email, it is awkward to pass them around as separate variables. A **struct** (short for *structure*) lets you group them into a single named type, so you can treat the whole bundle as one thing.

Each piece inside a struct is called a **field** and has its own name and type. Once defined, you create instances of the struct and access fields by name (like `point.x`). In many languages, structs are **value types**: when you assign one to another or pass it to a function, the whole bundle is copied, rather than both names pointing at the same shared object. Their fields are typically laid out contiguously in memory, which makes them fast and predictable.

Think of a paper form with labeled blanks: Name, Date, Amount. The form template is the struct definition; a single filled-out form is one instance. Everything that belongs together travels on the same sheet.

> [!tip] Why it matters
> - **Organization:** related data moves together as one meaningful unit instead of loose variables.
> - **Clarity:** named fields make code self-documenting (`order.total` beats a mystery third argument).
> - **Performance:** being value types stored contiguously, structs are often cheap to create and access, with no pointer chasing.

## Example
```go
type Point struct {
    X int
    Y int
}

func main() {
    p := Point{X: 3, Y: 4}
    q := p          // q is a COPY; changing q does not affect p
    q.X = 99
    // p is still {3, 4}, q is {99, 4}
}
```
`p` and `q` are independent because the struct was copied by value on assignment.

## Diagram
```mermaid
classDiagram
    class Point {
        +int X
        +int Y
    }
    class User {
        +string Name
        +int Age
        +string Email
    }
```

> [!warning] Common pitfalls
> - Forgetting that copying a struct copies everything; large structs can be costly to pass around by value.
> - Assuming structs behave like reference-based objects; in many languages assigning a struct does not share state.
> - Putting too many unrelated fields into one struct; a bloated struct often signals it should be split.

## Review
What is a struct?::A custom type that groups related named fields together under one name. #flashcard
What does it mean that a struct is a value type?::Assigning or passing it copies the whole bundle rather than sharing a reference. #flashcard
What is a field in a struct?::A named, typed piece of data that lives inside the struct. #flashcard

## Related concepts
- [[Data type]] — the broader category a struct defines
- [[Object]] — a similar grouping that usually also carries behavior
- [[Enum]] — another custom type, modeling a fixed set of choices
- [[Class]] — a reference-type cousin that bundles data and methods
- Value type — the copy-on-assign behavior many structs have

> [!info]- Learn more
> - [Defining and Instantiating Structs (The Rust Book)](https://doc.rust-lang.org/book/ch05-01-defining-structs.html)
> - [Structures in Golang (GeeksforGeeks)](https://www.geeksforgeeks.org/go-language/structures-in-golang/)
> - [Structs - C# language specification (Microsoft Learn)](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/language-specification/structs)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
