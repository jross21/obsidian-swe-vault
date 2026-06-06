---
title: "Import"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Import

> [!abstract] In a nutshell
> An `import` statement pulls code that lives in another file or library into your current file so you can use it.

## What it is
Most programs are split across many files, and a lot of useful code is written by other people and shared as libraries. An `import` statement is how you say "I want to use the code from over there, right here." Once you import it, the functions, classes, and values from that other file become available in your file as if you'd written them yourself.

When the program runs, the language finds the named file or [[Library]], loads its code, and makes its contents available under a name you can reference. You usually import only what you need, which keeps your file focused and readable.

Think of a kitchen. You don't grow every ingredient yourself; you go to the pantry and bring in flour, sugar, and eggs when a recipe calls for them. An `import` is reaching into the pantry of existing code and bringing the exact ingredients you need onto your counter.

> [!tip] Why it matters
> - It lets you reuse code instead of rewriting it, which is the whole point of [[Library|libraries]] and [[Module|modules]].
> - It keeps files small and organized, since related code can live in separate files.
> - It makes [[Dependency|dependencies]] explicit, so anyone reading the top of a file can see what it relies on.

## Example
```python
# Bring in the whole math module
import math
print(math.sqrt(16))   # 4.0

# Bring in just one function from a module
from datetime import date
print(date.today())     # 2026-06-05
```
The first line imports an entire module and you reach into it with a dot; the second pulls one specific name directly into your file.

## Diagram
```mermaid
flowchart LR
    A[Your file] -->|import| B[math module]
    A -->|from import| C[datetime module]
    B --> D[sqrt, pi, ...]
    C --> E[date]
    D --> A
    E --> A
```

> [!warning] Common pitfalls
> - Importing a name that doesn't exist or a library you haven't installed causes an error before your code even runs.
> - Wildcard imports (like `from module import *`) dump everything into your file and can cause confusing name clashes.
> - Circular imports — two files that import each other — can fail or behave oddly.

## Review
What does an import statement do?::It brings code from another file or library into your current file so you can use it. #flashcard
Why prefer importing only what you need instead of everything?::It keeps the file readable and avoids name clashes. #flashcard

## Connections
prerequisite:: [[Function]]

## Related concepts
- [[Module]] — a single file of reusable code that you import from.
- [[Library]] — a published collection of code you import into projects.
- [[Dependency]] — external code your program relies on, made available via imports.
- [[Function]] — one of the things you commonly import and call.

> [!info]- Learn more
> - [import - JavaScript - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/import)
> - [Python Modules Tutorial](https://docs.python.org/3/tutorial/modules.html)
> - [Import module in Python - GeeksforGeeks](https://www.geeksforgeeks.org/python/import-module-python/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
