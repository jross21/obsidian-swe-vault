---
title: "Cargo"
aliases: []
tags: ["runtimes-build/package-manager", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Package manager"
status: new
level: intermediate
---

# Cargo

> [!abstract] In a nutshell
> [[Rust]]'s build tool and [[Package manager]] combined into one.

## What it is
Cargo is the official companion tool for the [[Rust]] language. It rolls two jobs into a single tool. As a [[Package manager]], it installs and tracks the outside libraries (in [[Rust]] these are called "crates") your project depends on. As a build tool, it compiles your code, runs your tests, and produces the finished program.

In many ecosystems these are separate tools you have to wire together yourself. Cargo bundles them, so a beginner can get a [[Rust]] project compiling and running with almost no setup.

Think of Cargo like a meal-kit service. It doesn't just hand you a recipe — it gathers the exact ingredients you need (the dependencies), portions them, and gives you clear steps to cook the dish (the build). You spend your time on the actual cooking, not on shopping and measuring. That smooth, all-in-one experience is a big part of why people enjoy working in [[Rust]].

> [!tip] Why it matters
> - It makes building [[Rust]] projects and handling their dependencies almost effortless.
> - It gives every [[Rust]] project a consistent structure and set of commands, so moving between projects is easy.
> - It pulls libraries from a central registry (crates.io), so you can reuse community code with one line.

## Example
Compiling a Rust project with Cargo:

```bash
cargo build
```

Cargo reads the project's `Cargo.toml` file, downloads any crates listed there, compiles everything in the right order, and produces a runnable program.

> [!warning] Common pitfalls
> - Trying to manage [[Rust]] dependencies by hand instead of letting Cargo and the `Cargo.toml` file do it.
> - Confusing the human-edited `Cargo.toml` (what you want) with the auto-generated `Cargo.lock` (the exact versions locked in).
> - Expecting Cargo to work for other languages — it is specific to the [[Rust]] ecosystem.

## Review
What two roles does Cargo combine into one tool?::A package manager (installs and tracks crates/dependencies) and a build tool (compiles code, runs tests, and produces the program). #flashcard
What is the difference between Cargo.toml and Cargo.lock?::Cargo.toml is human-edited and declares what you want; Cargo.lock is auto-generated and records the exact versions locked in. #flashcard
What is a "crate" in the Rust ecosystem?::A crate is a Rust package or library, pulled from the central registry crates.io. #flashcard

> [!info]- Learn more
> - [The Cargo Book](https://doc.rust-lang.org/cargo/)
> - [crates.io: Rust Package Registry](https://crates.io/)

## Related concepts
- [[Rust]] — A modern systems language that guarantees memory safety without a garbage collector.
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
