---
title: "Kotlin"
aliases: []
tags: ["programming-languages/mobile-/-jvm", "type/language"]
category: "Programming Languages"
sub-category: "Mobile / JVM"
status: new
level: intermediate
---

# Kotlin

> [!abstract] In a nutshell
> A modern, concise JVM language; Google's preferred language for Android.

## What it is
Kotlin is a programming language that runs on the [[JVM]] (the Java Virtual Machine) — the same engine that runs [[Java]] and powers the "write once, run anywhere" idea. Kotlin was created to be a cleaner, more modern alternative to Java: it does the same things with far less boilerplate code, and it heads off common bugs (like the dreaded "null" crash) before they happen.

A key feature is that Kotlin is fully interoperable with Java. You can mix Kotlin and Java in the same project, call one from the other, and use all the existing Java libraries. That made it easy for companies to adopt gradually instead of rewriting everything. Google has since made Kotlin the default, preferred language for building [[Android]] apps.

Think of Kotlin like switching from a clunky old manual transmission to a smooth automatic that drives on the exact same roads. The destination and the infrastructure are identical — the journey is just a lot more comfortable.

> [!tip] Why it matters
> - It's the default for new Android apps, so it's the go-to choice for modern mobile development on Google's platform.
> - It's noticeably more concise and safer than Java while keeping full access to Java's massive ecosystem.
> - Because it's interoperable, teams can adopt it incrementally without throwing away existing code — a huge practical advantage.

## Example
A concrete example is an Android app or a server-side backend. Compare how compact Kotlin is:

```kotlin
fun main() {
    val name = "world"
    println("Hello, $name!")
}
```

This prints `Hello, world!` — and does it with less ceremony than the Java equivalent.

> [!warning] Common pitfalls
> - Don't expect Kotlin to magically be faster than Java — it runs on the same JVM, so performance is comparable; the win is in safety and readability.
> - Beginners coming from Java sometimes keep writing verbose Java-style code in Kotlin instead of using its concise features.
> - Kotlin can also target the web and native platforms, but its sweet spot today is Android and JVM backends.

## Review
What feature let companies adopt Kotlin gradually rather than rewriting everything?::Full interoperability with Java — you can mix both in one project, call one from the other, and use all existing Java libraries. #flashcard
Should you expect Kotlin to run faster than Java, and why?::No — it runs on the same JVM, so performance is comparable; Kotlin's wins are in safety and readability, not speed. #flashcard
What is Kotlin's role in Android development today?::Google has made it the default, preferred language for building Android apps. #flashcard
<!--SR:!2026-06-06,1,230-->

> [!info]- Learn more
> - [Kotlin Programming Language (official)](https://kotlinlang.org/)
> - [Kotlin and Android | Android Developers](https://developer.android.com/kotlin)

## Related concepts
- [[Java]] — A mature, statically typed language that runs on the JVM, big in enterprise and Android.
- [[JVM]] — The virtual machine that runs Java bytecode, enabling 'write once, run anywhere'.
- [[Android]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
