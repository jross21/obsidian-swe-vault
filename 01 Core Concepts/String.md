---
title: "String"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# String

> [!abstract] In a nutshell
> A string is a piece of text — a sequence of characters like letters, numbers, spaces, and symbols — that a program treats as data.

## What it is
Computers handle two big kinds of basic data: numbers you can do math on, and text. A string is the text kind. It's a sequence of characters — anything from a single letter to a whole paragraph — bundled together as one value. Names, messages, file paths, and web addresses are all stored as strings.

In code, strings are written inside quotes, like `"hello"` or `'June 5'`. The quotes tell the language "treat what's between us as text, not as a command or a number." Strings come with lots of handy operations: joining them together, finding their length, searching inside them, swapping pieces out, or changing their case.

Think of a string as beads threaded on a wire. Each bead is one character, and the order matters — `"dog"` and `"god"` are different strings even though they use the same beads. The wire holds them in sequence as a single necklace you can pass around.

> [!tip] Why it matters
> - Almost every program deals with text: user input, labels, messages, and data formats.
> - Strings are how programs communicate with people in readable form.
> - Knowing string operations (search, replace, split, format) is everyday programming work.

## Example
```python
name = "Ada"
greeting = "Hello, " + name + "!"   # joining strings
print(greeting)                     # Hello, Ada!
print(len(name))                    # 3  -> number of characters
print(name.upper())                 # ADA
```
The text values live in quotes; the operations join, measure, and transform them.

## Diagram
```mermaid
flowchart LR
    A["String: hello"] --> B[h]
    A --> C[e]
    A --> D[l]
    A --> E[l]
    A --> F[o]
```

> [!warning] Common pitfalls
> - Confusing the string `"42"` with the number `42` — you can't do math on text until you convert it.
> - Forgetting quotes, which makes the language read your text as code and error out.
> - Off-by-one mistakes when counting positions; most languages start counting characters at 0.

## Review
What is a string?::A sequence of characters, like letters and symbols, that a program treats as text data. #flashcard
Is "42" the same as the number 42?::No; "42" is text and must be converted before you can do math on it. #flashcard

## Connections
prerequisite:: [[Variable]], [[Data type]], [[Array]]

## Related concepts
- [[Variable]] — strings are commonly stored in variables.
- [[Data type]] — string is one of the basic data types.
- Integer — the numeric counterpart you can do math on.
- [[Array]] — a string behaves like an ordered sequence, much like an array of characters.

> [!info]- Learn more
> - [String (computer science) - Wikipedia](https://en.wikipedia.org/wiki/String_(computer_science))
> - [String Definition - TechTerms](https://techterms.com/definition/string)
> - [Strings in C - GeeksforGeeks](https://www.geeksforgeeks.org/c/strings-in-c/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
