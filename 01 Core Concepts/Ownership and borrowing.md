---
title: "Ownership and borrowing"
aliases: []
tags: ["core-concepts/language-and-types", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Language & types"
status: new
level: advanced
---

# Ownership and borrowing

> [!abstract] In a nutshell
> Rust's memory-safety model where each value has one owner and references are checked at compile time.

## What it is
Ownership and borrowing is how the Rust language keeps memory safe *without* a [[Garbage collection|garbage collector]] and without leaving cleanup up to the programmer. The rule is simple: every value has exactly one owner, and when that owner goes out of scope, the value is automatically freed. If you hand the value to someone else, ownership *moves* — the original holder can no longer use it.

Constantly moving values would be painful, so Rust also lets you *borrow*: you lend out a reference to a value without giving up ownership. You can hand out many read-only borrows at once, OR a single read-and-write borrow — but never both at the same time. A part of the compiler called the borrow checker enforces all this before your program ever runs.

Think of a library book. Only one library *owns* it. You can borrow it (a reference) and read it, and several people can read photocopies (shared borrows). But only one person can borrow the editable original to scribble notes (a mutable borrow), and no one may scribble while others are reading. When everyone returns their copies, the book goes back on the shelf — no one has to manually "delete" it.

> [!tip] Why it matters
> - Eliminates whole bug classes: use-after-free, double-free, dangling pointers, and data races.
> - Gives memory safety with no runtime garbage collector, so performance stays predictable.
> - Catches mistakes at compile time, not as crashes in production.
> - Makes safe concurrency far easier, since shared mutation is restricted by the rules.

## Example
```rust
fn main() {
    let s = String::from("hello");
    let len = length_of(&s);   // borrow s (don't move it)
    println!("{} is {} chars", s, len); // still usable here
}

fn length_of(text: &String) -> usize { // &String = a borrow
    text.len()
} // borrow ends; ownership never left main
```
Passing `&s` lends the string to the function; ownership stays in `main`, so `s` is still valid afterward.

## Diagram
```mermaid
stateDiagram-v2
    [*] --> Owned: value created
    Owned --> Moved: assigned or passed by value
    Owned --> Borrowed: lent via reference
    Borrowed --> Owned: borrow ends
    Moved --> [*]: original owner now invalid
    Owned --> Dropped: owner leaves scope
    Dropped --> [*]: memory freed
```

> [!warning] Common pitfalls
> - Trying to use a value after it has been moved — the compiler rejects it.
> - Holding a mutable borrow and an immutable borrow simultaneously, which the borrow checker forbids.
> - Fighting the borrow checker instead of restructuring; often the fix is changing who owns what.
> - Assuming references can outlive the data they point to; lifetimes prevent dangling references.

## Review
What is the core ownership rule in Rust?::Each value has exactly one owner, and the value is freed when that owner goes out of scope. #flashcard
What borrowing combination is forbidden at the same time?::A mutable (read-write) borrow together with any other borrow of the same value. #flashcard

## Related concepts
- [[Garbage collection]] — the automatic alternative Rust deliberately avoids.
- [[Memory management]] — the broader topic ownership solves at compile time.
- [[Pass by reference vs value]] — borrowing is Rust's safe take on references.
- [[Pointer]] — the low-level concept references safely wrap.
- Memory leak — a class of bug ownership helps prevent.

> [!info]- Learn more
> - [What is Ownership? - The Rust Programming Language](https://doc.rust-lang.org/book/ch04-01-what-is-ownership.html)
> - [Understanding Ownership - The Rust Book](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
> - [Rust's Ownership and Borrowing Enforce Memory Safety - DZone](https://dzone.com/articles/rusts-ownership-and-borrowing-enforce-memory-safety)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
