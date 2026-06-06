---
title: "Swift"
aliases: []
tags: ["programming-languages/mobile", "type/language"]
category: "Programming Languages"
sub-category: "Mobile"
status: new
level: intermediate
---

# Swift

> [!abstract] In a nutshell
> Apple's modern language for building iOS, iPadOS, and macOS apps.

## What it is
Swift is the programming language Apple created for building apps across its devices — iPhones ([[iOS]]), iPads, Macs, Apple Watches, and Apple TVs. It replaced the older language (Objective-C) with something cleaner, safer, and friendlier to read and write, while still being fast enough for polished, professional apps.

Swift is designed to prevent common mistakes before they cause crashes. For example, it forces you to be explicit about whether a value might be missing, which catches a whole category of "nothing was there" bugs early. You typically write Swift inside [[Xcode]], Apple's development tool, using the official [[SDK]] — a bundle of tools, libraries, docs, and code samples for building on Apple platforms.

Think of Swift like a purpose-built tool that only fits Apple's hardware, the way a charger is shaped exactly for one kind of socket. Within that ecosystem it's the smooth, native, first-class way to build — but it's tied closely to Apple's world.

> [!tip] Why it matters
> - It's the standard, modern way to build native Apple apps, so anyone targeting the iPhone or Mac will reach for it.
> - Native Swift apps feel fast and integrate deeply with Apple features that cross-platform tools can't always match.
> - Apple actively develops and promotes it, so it's a stable, future-proof skill for the Apple ecosystem.

## Example
A concrete example is writing an iPhone app. A small piece of Swift:

```swift
let name = "world"
print("Hello, \(name)!")
```

This prints `Hello, world!` — and inside Xcode you'd build the actual app's screens around logic like this.

> [!warning] Common pitfalls
> - Swift mainly targets Apple platforms, so it's not the tool for building Android or general cross-platform apps on its own.
> - Beginners often get stuck on "optionals" (Swift's way of handling values that might be missing) — it's a core concept worth learning early.
> - You generally need a Mac and Xcode to develop and ship Swift apps, which is a real cost barrier for some.

## Review
Why did Apple create Swift, and what did it replace?::To provide a cleaner, safer, friendlier language than the older Objective-C while staying fast enough for professional apps. #flashcard
How does Swift help prevent a whole category of crashes before they happen?::It forces you to be explicit about whether a value might be missing (optionals), catching "nothing was there" bugs early. #flashcard
What is the main limitation of choosing Swift for a project?::It mainly targets Apple platforms, so it isn't the tool for building Android or general cross-platform apps on its own. #flashcard

> [!info]- Learn more
> - [Swift | Apple Developer Documentation](https://developer.apple.com/documentation/swift/)
> - [The Swift Programming Language (book)](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/)

## Related concepts
- [[iOS]]
- [[SDK]] — A bundle of tools, libraries, docs, and code samples for building on a specific platform.
- [[Xcode]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
