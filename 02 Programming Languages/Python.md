---
title: "Python"
aliases: []
tags: ["programming-languages/general-purpose", "type/language"]
category: "Programming Languages"
sub-category: "General-purpose"
status: new
level: intermediate
---

# Python

> [!abstract] In a nutshell
> A readable, beginner-friendly language used for web, data, AI, scripting, and automation.

## What it is
Python is a general-purpose programming language famous for being easy to read. Its code looks almost like plain English, with clean indentation instead of the curly braces and semicolons that clutter many other languages. That readability is a big reason it's so often recommended as a first language.

Think of Python as a Swiss Army knife. It isn't the absolute fastest tool for any single job, but it's versatile, comfortable in the hand, and good enough for an enormous range of tasks — from building websites to crunching data to gluing systems together with quick scripts. You reach for it when you want to get something working without a lot of ceremony.

Python is an [[Interpreted]] language, meaning your code runs through an interpreter rather than being compiled to a standalone program first. It also uses [[Static vs dynamic typing|dynamic typing]], so you don't have to declare what type each variable holds — Python figures it out as the program runs.

> [!tip] Why it matters
> - It has a huge ecosystem of ready-made libraries, so you rarely have to build things from scratch.
> - It's the default language for data science, machine learning, and AI — tools like [[Pandas]] make it a powerhouse for working with data.
> - It's excellent for quick automation and scripting, and it's a great first language thanks to its gentle learning curve.

## Example
```python
# A tiny script that greets each name in a list
names = ["Ada", "Linus", "Grace"]
for name in names:
    print(f"Hello, {name}!")
```
Notice there's no type declarations and no semicolons — just readable, indented code that does exactly what it says.

> [!warning] Common pitfalls
> - **Indentation is part of the syntax.** Mismatched spaces or tabs will break your program, unlike in many other languages.
> - It's slower than compiled languages, so it's not ideal for performance-critical tasks like high-end game engines.
> - Mixing Python 2 and Python 3 code; Python 2 is long obsolete, so always use Python 3.

## Review
Why is Python often recommended as a first language?::Its code is highly readable — almost like plain English with clean indentation — giving it a gentle learning curve. #flashcard
What does it mean that Python is interpreted and dynamically typed?::Code runs through an interpreter rather than being compiled first, and you don't declare variable types — Python figures them out as the program runs. #flashcard
Why is indentation especially important in Python?::Indentation is part of the syntax, so mismatched spaces or tabs will break the program. #flashcard

> [!info]- Learn more
> - [The Python Tutorial (docs.python.org)](https://docs.python.org/3/tutorial/index.html)
> - [Python documentation index (python.org)](https://www.python.org/doc/)

## Related concepts
- [[Interpreted]]
- [[Static vs dynamic typing]] — Static: types are checked before running (compile time).
- [[Pandas]]
- [[Django]] — A full-featured Python web framework with batteries included (ORM, admin, auth).

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
