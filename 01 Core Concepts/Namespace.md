---
title: "Namespace"
aliases: []
tags: ["core-concepts/code-reuse", "type/concept", "topic/web"]
category: "Core Concepts & Terms"
sub-category: "Code reuse"
status: new
level: intermediate
---

# Namespace

> [!abstract] In a nutshell
> A container that keeps names (variables, functions) from colliding with identically named ones elsewhere.

## What it is
A namespace is a labeled container for names. In a big program, two different pieces of code might both define something called "pi" or "calculate." A namespace keeps each one tucked inside its own labeled space so they don't clash, even though they share the same short name.

You reach into a namespace by using its label as a prefix. So `math.pi` means "the pi that lives in the math namespace," which is clearly different from `mymath.pi`. The full path makes it unambiguous which one you mean.

Think of two people both named "Alex" at your company. You avoid confusion by saying "Alex in Marketing" versus "Alex in Engineering." The department acts as a namespace: same first name, different container, no mix-ups. Code does the same with prefixes.

> [!tip] Why it matters
> - It prevents naming clashes in large codebases where reused common names are inevitable.
> - It lets you combine code from many [[Module|modules]] and [[Library|libraries]] without their names fighting.
> - It makes code clearer, since the prefix tells you exactly where a name comes from.

## Example
```python
import math
import numpy as np

print(math.pi)   # pi from the math namespace
print(np.pi)     # pi from the numpy namespace
```
Both define "pi," but the namespace prefix keeps them separate and unambiguous.

> [!warning] Common pitfalls
> - Dumping everything into the global namespace, which invites silent name collisions.
> - Using wildcard imports (like `from math import *`) that pull names in without their namespace, reintroducing clashes.
> - Confusing a namespace with [[Scope]]: a namespace is about avoiding name collisions, while scope is about where in the code a name is visible.

## Review
What problem does a namespace solve?::It keeps identically named things (like two `pi` values) from colliding by tucking each inside its own labeled container. #flashcard
How do you refer to a name inside a specific namespace?::You use the namespace label as a prefix, like `math.pi` versus `np.pi`, making it unambiguous which one you mean. #flashcard
How does a namespace differ from [[Scope]]?::A namespace is about avoiding name collisions; scope is about where in the code a name is visible. #flashcard

> [!info]- Learn more
> - [Namespace (Wikipedia)](https://en.wikipedia.org/wiki/Namespace)
> - [Namespace in C++ (GeeksforGeeks)](https://www.geeksforgeeks.org/cpp/namespace-in-c/)

## Related concepts
- [[Module]] — A single file or unit of code grouping related functions, kept separate for organization.
- [[Scope]] — The region of code where a given variable exists and can be used.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
