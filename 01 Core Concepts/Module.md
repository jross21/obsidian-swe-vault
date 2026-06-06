---
title: "Module"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Module

> [!abstract] In a nutshell
> A single file or unit of code grouping related functions, kept separate for organization.

## What it is
A module is one self-contained chunk of code, often just a single file, that groups related things together. Instead of dumping every function into one giant file, you split your program into modules where each one handles a specific topic, like math helpers, user logins, or date formatting.

Other parts of your program then "import" a module to use what's inside it. This keeps each file focused and small, and it lets you pull in only the pieces you actually need rather than everything at once.

Think of chapters in a book. Each chapter covers one topic and stays separate from the others, but they all belong to the same book. You can flip straight to the chapter you need. Modules are the chapters of your codebase.

> [!tip] Why it matters
> - They keep codebases tidy by grouping related code instead of one massive file.
> - They let you import only what you need, which keeps things lean and clear.
> - They make code easier to reuse, test, and understand one piece at a time.

## Example
```python
# file: geometry.py  (a module)
def area_of_circle(r):
    return 3.14159 * r * r

# file: main.py
from geometry import area_of_circle   # import just what you need
print(area_of_circle(5))
```
The geometry module holds related functions; another file imports one of them.

> [!warning] Common pitfalls
> - Confusing a module with a [[Package]]: a module is usually one file, while a package is a larger, distributable bundle that can contain many modules.
> - Cramming unrelated code into one module, which defeats the purpose of organizing.
> - Creating circular imports, where two modules import each other and cause errors. A clear [[Namespace]] and good structure help avoid this.

## Review
What is a module and how is it typically organized?::A self-contained chunk of code, often a single file, that groups related functions, classes, and variables around one topic. #flashcard
How does a module differ from a [[Package]]?::A module is usually one file, while a package is a larger distributable bundle that can contain many modules. #flashcard
What is a circular import and why is it a problem?::When two modules import each other; it creates a dependency loop that can cause errors and is avoided with clear structure. #flashcard

> [!info]- Learn more
> - [Modules (Python 3 documentation)](https://docs.python.org/3/tutorial/modules.html)
> - [Python Modules (Programiz)](https://www.programiz.com/python-programming/modules)

## Related concepts
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[Namespace]] — A container that keeps names (variables, functions) from colliding with identically named ones elsewhere.
- [[Import]]

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
