---
title: "Scala"
aliases: []
tags: ["programming-languages/jvm-/-data", "type/language", "topic/data", "topic/performance"]
category: "Programming Languages"
sub-category: "JVM / data"
status: new
level: intermediate
---

# Scala

> [!abstract] In a nutshell
> A JVM language blending object-oriented and functional styles, popular in big data.

## What it is
Scala is a programming language that runs on the [[JVM]] — the same engine behind Java, which gives the "write once, run anywhere" portability. What sets Scala apart is that it blends two big styles of programming in one language: the familiar object-oriented approach, and [[Functional programming]], which builds software from pure functions that avoid changing shared state.

That mix makes Scala both flexible and powerful, especially for handling large amounts of data. Its functional side is great for transforming streams of data cleanly and safely, which is why it became the language behind [[Spark]], a hugely popular tool for processing enormous datasets across many machines at once.

Think of Scala like a vehicle that's both a comfortable sedan and a capable off-roader. You can drive it the everyday object-oriented way, or shift into the more rigorous functional gear when the terrain (like massive data pipelines) demands precision.

> [!tip] Why it matters
> - It's a leading choice for big data work, largely because Spark — the dominant large-scale data processing engine — is written in and used through Scala.
> - It runs on the JVM, so it taps into Java's massive ecosystem of libraries and tools.
> - Its functional style helps teams write concurrent, parallel data code that's easier to reason about and less crash-prone.

## Example
A concrete example is building big data pipelines. Scala can transform a list concisely:

```scala
val nums = List(1, 2, 3, 4)
val doubled = nums.map(_ * 2)   // List(2, 4, 6, 8)
```

That `map` operation — applying a function across every item — is the everyday building block of data pipelines.

> [!warning] Common pitfalls
> - Scala is a deep, feature-rich language, and its functional concepts can feel intimidating to newcomers — it has a real learning curve.
> - It's easy to write overly clever, hard-to-read Scala; clarity often beats showing off advanced features.
> - Compile times can be slow on big projects, which surprises people used to lighter languages.

## Review
What two programming styles does Scala blend in one language?::Object-oriented programming and functional programming (building software from pure functions that avoid changing shared state). #flashcard
Why is Scala especially associated with big data?::Spark, the dominant large-scale data processing engine, is written in and used through Scala, and Scala's functional side cleanly transforms data streams. #flashcard
What is a common downside teams hit with Scala on large projects?::A steep learning curve from its deep functional concepts, plus slow compile times that surprise people used to lighter languages. #flashcard

> [!info]- Learn more
> - [The Scala Programming Language (official)](https://www.scala-lang.org/)
> - [Tour of Scala | Scala Documentation](https://docs.scala-lang.org/tour/tour-of-scala.html)

## Connections
prerequisite:: [[Functional programming]]

## Related concepts
- [[JVM]] — The virtual machine that runs Java bytecode, enabling 'write once, run anywhere'.
- [[Functional programming]] — Building software from pure functions that avoid changing shared state.
- [[Spark]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
