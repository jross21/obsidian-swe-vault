---
title: "Formatter"
aliases: []
tags: ["runtimes-build/dev-tool", "type/tool", "topic/data"]
category: "Runtimes & Build Tools"
sub-category: "Dev tool"
status: new
level: intermediate
---

# Formatter

> [!abstract] In a nutshell
> A tool that automatically reformats code to a consistent style.

## What it is
A formatter is a tool that takes your code and rewrites its layout — indentation, spacing, line breaks, where quotes and brackets go — into one consistent style. It doesn't change what your code does; it only changes how it looks, so every file follows the same visual rules.

The point is to make formatting a non-decision. Instead of each developer arranging code their own way, the formatter enforces a single style automatically, usually every time you save a file. Everyone's code ends up looking like it was written by the same person.

It's like a document template that auto-applies the same font, margins, and heading styles to every report your company produces. Nobody argues over whether headings should be bold or what the margin width is — the template just does it, and everything looks uniform.

> [!tip] Why it matters
> - Ends endless team debates over spacing, quotes, and indentation — the tool decides, consistently.
> - Keeps version-control diffs clean, since changes show real edits instead of noise from reshuffled formatting.
> - Saves time: you write code however you like, hit save, and it's instantly tidy.

## Example
Prettier (for [[JavaScript]] and web code) and Black (for [[Python]]) are popular formatters. Running one rewrites files in place to the standard style:

```bash
prettier --write src/
# reformats every file: consistent indentation, quotes, and line breaks
```

> [!warning] Common pitfalls
> - Confusing a formatter with a [[Linter]] — a formatter fixes layout; a linter looks for likely bugs and bad patterns.
> - Expecting a formatter to catch errors — it never judges whether your code is correct, only how it's spaced.
> - Not enforcing it automatically (on save or in [[CI]]), so files drift back to inconsistent styles.
> - Mixing two formatters with conflicting rules, which makes them fight over the same files.

## Review
What does a formatter change about your code, and what does it leave untouched?::It rewrites layout like indentation, spacing, and quotes into a consistent style, but never changes what the code does. #flashcard
How does a formatter keep version-control diffs clean?::By enforcing one consistent style, diffs show real edits instead of noise from reshuffled formatting. #flashcard
Why should a formatter be enforced automatically (on save or in CI)?::Without automatic enforcement, files drift back into inconsistent styles over time. #flashcard

> [!info]- Learn more
> - [Prettier · Opinionated Code Formatter (official site)](https://prettier.io/)
> - [Linters vs Formatters — Static Analysis Clarified (Codeminer42)](https://blog.codeminer42.com/static-analysis-matters-to-you-linters-vs-formatters/)

## Related concepts
- [[Linter]] — A tool that scans code for likely errors, bugs, and style problems.
- [[Code style]]

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
