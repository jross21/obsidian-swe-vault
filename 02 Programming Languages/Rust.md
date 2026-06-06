---
title: "Rust"
aliases: []
tags: ["programming-languages/systems", "type/language"]
category: "Programming Languages"
sub-category: "Systems"
status: new
level: intermediate
---

# Rust

> [!abstract] In a nutshell
> A modern systems language that guarantees memory safety without a garbage collector.

## What it is
Rust is a programming language built for writing fast, low-level software — the kind of code that talks closely to the hardware, like operating systems, game engines, and high-performance services. What makes it special is that it catches whole classes of dangerous bugs *before* your program ever runs, while still producing code that's as fast as languages like C and C++.

Most fast languages give you raw control over [[Memory management]] — how the program reserves and frees the RAM it uses — but that freedom is where the nastiest crashes and security holes come from. Rust solves this with a clever set of rules (called the "borrow checker") that the [[Compiler]] enforces. It tracks who "owns" each piece of data and when it's safe to use, so you don't accidentally read freed memory or create data races.

Think of Rust like a strict but helpful editor reading over your shoulder. Before you publish a single word, it points out every place where you might trip yourself up — a missing reference, a contradiction — so the final piece is solid. It can feel demanding at first, but the result rarely falls apart later.

> [!tip] Why it matters
> - It delivers C-level [[Performance]] without the constant fear of memory crashes, which is why it's consistently voted one of the most loved languages by developers.
> - It's rising fast in systems programming, web backends, command-line tools, and even parts of operating systems and browsers.
> - The compiler's strictness means many bugs are impossible by design, so production code tends to be more reliable.

## Example
A common real-world use is building [[CLI]] tools and performance-critical services. A tiny Rust program:

```rust
fn main() {
    let name = "world";
    println!("Hello, {name}!");
}
```

This prints `Hello, world!` — and `cargo run` (via [[Cargo]]) compiles and runs it in one step.

> [!warning] Common pitfalls
> - Beginners fight the borrow checker constantly at first — this is normal; the errors are the language teaching you, not punishing you.
> - Rust is not a quick scripting language; for small throwaway scripts it's often overkill compared to Python or [[Bash shell scripting]].
> - "No garbage collector" doesn't mean you manage memory by hand — the compiler does it for you based on ownership rules, which is a different mental model than other languages.

## Review
How does Rust guarantee memory safety without a garbage collector?::Its compiler enforces ownership rules via the borrow checker, tracking who owns each piece of data and when it's safe to use. #flashcard
What does "fighting the borrow checker" mean and how should a beginner view it?::The compiler rejecting code over ownership/borrowing rules; the errors are the language teaching you, not punishing you. #flashcard
Does "no garbage collector" mean you manage memory by hand in Rust?::No — the compiler handles freeing memory automatically based on ownership rules, a different model from manual management. #flashcard

> [!info]- Learn more
> - [Understanding Ownership - The Rust Programming Language](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)
> - [Rust (programming language) - Wikipedia](https://en.wikipedia.org/wiki/Rust_(programming_language))

## Related concepts
- [[Memory management]] — How a program reserves and frees the RAM it uses while running.
- [[Performance]]
- [[Cargo]] — Rust's build tool and package manager combined.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
