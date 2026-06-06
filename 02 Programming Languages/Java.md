---
title: "Java"
aliases: []
tags: ["programming-languages/general-purpose", "type/language"]
category: "Programming Languages"
sub-category: "General-purpose"
status: new
level: intermediate
---

# Java

> [!abstract] In a nutshell
> A mature, statically typed language that runs on the JVM, big in enterprise and Android.

## What it is
Java is a long-established, general-purpose programming language known for being reliable, predictable, and well-suited to big systems. It's *statically typed*, meaning you declare what kind of value each thing holds and the [[Compiler]] checks it before the program runs, catching many mistakes early.

Java's signature trick is the [[JVM]] (Java Virtual Machine). Your code is compiled into [[Bytecode]] — a portable intermediate form — and the JVM runs that bytecode on any machine that has a JVM installed. This is the famous "write once, run anywhere" promise: the same compiled program works on Windows, Mac, Linux, and more.

Think of the JVM like a universal power adapter. You build one plug (your bytecode), and as long as the destination has the adapter (a JVM), it works in any country's socket without rewiring.

> [!tip] Why it matters
> - It powers huge enterprise systems — banks, insurance, government — where stability matters more than novelty.
> - It's the foundation of native Android app development.
> - It's extremely employable: decades of code and the [[Spring]] framework mean steady, long-term demand.

## Example
```java
public class Hello {
  public static void main(String[] args) {
    System.out.println("Hello, world!");
  }
}
```
Even a simple greeting shows Java's structured, explicit style — everything lives inside a [[Class]], and types are spelled out.

> [!warning] Common pitfalls
> - Java is verbose; beginners are surprised how much boilerplate a simple task needs compared to lighter languages.
> - Confusing Java with [[JavaScript]] — despite the name, they are completely different languages.
> - Forgetting that objects are handled by reference can lead to surprises when two variables point at the same thing.

## Review
What does Java's "write once, run anywhere" promise actually rely on?::Code compiles to portable bytecode that the JVM can run on any machine that has a JVM installed. #flashcard
What does it mean that Java is statically typed?::You declare the type of each value and the compiler checks types before the program runs, catching many mistakes early. #flashcard
Why is confusing Java with JavaScript a mistake?::Despite the similar name, they are completely different languages with different designs and use cases. #flashcard

> [!info]- Learn more
> - [JVM bytecode - Wikipedia](https://en.wikipedia.org/wiki/JVM_bytecode)
> - [Byte Code in Java - GeeksforGeeks](https://www.geeksforgeeks.org/java/byte-code-in-java/)

## Related concepts
- [[JVM]] — The virtual machine that runs Java bytecode, enabling 'write once, run anywhere'.
- [[Bytecode]] — A compact, intermediate form of code that's between source and machine code, run by a virtual machine.
- [[Spring]] — The dominant Java framework for building enterprise backends and microservices.
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
