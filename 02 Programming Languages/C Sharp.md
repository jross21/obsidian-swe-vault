---
title: "C#"
aliases: ["C#", "C-Sharp"]
tags: ["programming-languages/general-purpose", "type/language"]
category: "Programming Languages"
sub-category: "General-purpose"
status: new
level: intermediate
---

# C#

> [!abstract] In a nutshell
> Microsoft's modern, statically typed language, strong for Windows, games (Unity), and web.

## What it is
C# (pronounced "C-sharp") is a modern, general-purpose language created by Microsoft. It's *statically typed* — you declare what kind of value each thing holds and the [[Compiler]] checks it before running — which makes large programs more reliable. It feels clean and productive, sitting comfortably between the strictness of [[Java]] and the convenience of higher-level languages.

C# runs on [[NET]], Microsoft's runtime and platform, which handles things like [[Memory management]] for you and lets the same code run across Windows, Mac, and Linux. It's heavily built around [[Object-oriented programming]], organizing code into objects that bundle data and behavior together.

Think of C# like a well-stocked, modern workshop from a single brand: the tools (the language), the workbench (the runtime), and the parts catalog (the libraries) are all designed to fit together smoothly, so you spend less time fighting your tools.

> [!tip] Why it matters
> - It's dominant in the Microsoft/.NET world, powering countless enterprise and desktop applications.
> - It's the language of [[Unity]], one of the most popular game engines, making it a top choice for game development.
> - It's versatile: the same skills cover web backends, desktop apps, mobile, and games.

## Example
```csharp
Console.WriteLine("Hello, world!");
```
A modern C# program can be as short as one line — the runtime and compiler handle the rest of the setup behind the scenes.

> [!warning] Common pitfalls
> - Don't confuse C# with [[C (Programming)]] or [[C++]] — despite the family name, C# is much higher-level and managed.
> - Beginners forget that C# is strongly tied to the .NET ecosystem; learning the language and the platform go hand in hand.
> - Null values are a frequent source of crashes; modern C# has features to help, but you have to use them.

## Review
What runtime does C# run on, and what does it handle for you?::It runs on .NET, which handles things like memory management and lets the same code run across Windows, Mac, and Linux. #flashcard
Why shouldn't you confuse C# with C or C++?::Despite the shared family name, C# is much higher-level and managed, whereas C/C++ give low-level manual control. #flashcard
What is a frequent source of crashes in C# that you must actively guard against?::Null values; modern C# has features to help but you have to use them. #flashcard

> [!info]- Learn more
> - [C# Guide - .NET managed language | Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/csharp/)
> - [C# - a modern, open-source programming language | .NET](https://dotnet.microsoft.com/en-us/languages/csharp)

## Related concepts
- [[NET]] — Microsoft's runtime and platform for running C# and related languages.
- [[Unity]]
- [[Object-oriented programming]] — Organizing code around objects that combine data and behavior.
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
