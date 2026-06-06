---
title: "Code style"
aliases: []
tags: ["runtimes-build/more-concepts", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "More concepts"
status: new
level: intermediate
---

# Code style

> [!abstract] In a nutshell
> Code style is the agreed-upon set of formatting and naming conventions that make a codebase look consistent, indentation, spacing, quotes, naming, so everyone's code reads the same way.

## What it is
Code style is about how code looks, not what it does. It covers choices like how many spaces to indent, whether to use single or double quotes, how to name variables, and where to put curly braces. None of these change the program's behavior, but they hugely affect how easy the code is to read and review.

Teams usually adopt a shared style guide (like Python's PEP 8 or a company standard) so that code written by ten different people still looks like it came from one author. To avoid arguing about every detail, teams lean on tools: a formatter automatically rewrites your code to match the agreed style, and a linter flags style violations and risky patterns. Running these tools means consistency happens automatically instead of by nagging in code review.

Imagine a newspaper where every reporter used their own font, margins, and headline size. It would be exhausting to read. A house style guide makes every article look uniform, so readers focus on the content. Code style does the same for a codebase.

> [!tip] Why it matters
> - Consistent style makes code far easier to read, review, and onboard new people into.
> - Automated formatters end "tabs vs. spaces" debates and free reviewers to focus on logic, not layout.
> - Uniform style reduces noisy diffs in version control, so real changes stand out.

## Example
The same code, before and after a formatter like Prettier or Black:
```javascript
// Before: inconsistent spacing and quotes
const user ={name:'Ada',age :36}

// After: formatter applies the agreed style
const user = { name: "Ada", age: 36 };
```
The behavior is identical; only the formatting changed to match the project's style rules.

## Diagram
```mermaid
flowchart LR
    A[Developer writes code] --> B[Formatter applies style]
    B --> C[Linter checks remaining rules]
    C -- Violations --> D[Fix issues]
    D --> B
    C -- Clean --> E[Consistent code committed]
```

> [!warning] Common pitfalls
> - Treating style as more important than substance; consistency helps, but it's not a substitute for good logic.
> - Not automating it, relying on humans to format by hand leads to drift and review friction.
> - Mixing several styles in one codebase, which is harder to read than any single consistent style.

## Review
Does code style change what a program does?::No, it changes how the code looks (formatting, naming), not its behavior. #flashcard
What is the difference between a formatter and a linter?::A formatter rewrites layout to match a style; a linter flags style violations and risky patterns. #flashcard
What is a style guide?::A shared set of conventions (like PEP 8) that defines how a team's code should be formatted and named. #flashcard

## Related concepts
- [[Linter]] — a tool that flags style violations and suspicious code
- [[Formatter]] — a tool that automatically rewrites code to match a style
- Clean code — readable, maintainable code that consistent style supports
- [[Code review]] — where style consistency keeps reviewers focused on logic
- Convention over configuration — favoring shared defaults, much like a style guide

> [!info]- Learn more
> - [How to Use Linters and Code Formatters in Your Projects - freeCodeCamp](https://www.freecodecamp.org/news/using-prettier-and-jslint/)
> - [Formatters, linters, and compilers: Oh my! - GitHub](https://github.com/readme/guides/formatters-linters-compilers)
> - [What's the difference between code linters and formatters? - Nono Martínez Alonso](https://nono.ma/linter-vs-formatter)

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
