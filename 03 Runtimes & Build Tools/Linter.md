---
title: "Linter"
aliases: []
tags: ["runtimes-build/dev-tool", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Dev tool"
status: new
level: intermediate
---

# Linter

> [!abstract] In a nutshell
> A tool that scans code for likely errors, bugs, and style problems.

## What it is
A linter is a tool that reads through your code without running it and flags things that look wrong: probable [[Bug]]s, suspicious patterns, unused variables, and style inconsistencies. It acts as an automated reviewer that points out problems before your code ever runs.

Crucially, a linter analyzes code statically — it inspects the text of your program rather than executing it. That means it can warn you about a mistake the moment you write it, instead of waiting for it to blow up later. Many editors run a linter live, underlining issues as you type.

It's like a spell-checker and grammar-checker for code. Just as a writing assistant catches a misspelled word or a sentence that doesn't quite parse, a linter catches a [[Variable]] you forgot to use or a comparison that's almost certainly a typo.

> [!tip] Why it matters
> - Catches mistakes early, before they become real bugs in production.
> - Keeps a whole team's code consistent, since everyone's work is checked against the same rules.
> - Reduces nitpicking in code review by automating the boring style checks, freeing reviewers to focus on logic.

## Example
ESLint (for [[JavaScript]]) and Pylint (for [[Python]]) are common linters. Running one points out issues with the exact file and line:

```bash
eslint src/
# src/app.js:12  'count' is assigned a value but never used  no-unused-vars
```

You get a clear, actionable warning before the code ever runs.

> [!warning] Common pitfalls
> - Confusing a linter with a [[Formatter]] — a linter finds problems and may suggest fixes; a formatter just reshapes layout like spacing and quotes.
> - Ignoring or blanket-disabling warnings instead of fixing them, which slowly makes the linter useless.
> - Assuming a clean lint means bug-free code — linters catch likely mistakes, not all logic errors.
> - Adopting overly strict rules that flood the team with noise and get tuned out.

## Review
What does it mean that a linter analyzes code "statically"?::It inspects the text of your program without running it, so it can warn about likely mistakes the moment you write them. #flashcard
How does a linter differ from a formatter?::A linter finds likely bugs and bad patterns; a formatter only reshapes layout like spacing and quotes. #flashcard
Why does a clean lint not guarantee bug-free code?::Linters only catch likely mistakes and suspicious patterns, not all logic errors in your program. #flashcard

> [!info]- Learn more
> - [ESLint - Find and fix problems in your JavaScript code](https://eslint.org/)
> - [Lint (software) - Wikipedia](https://en.wikipedia.org/wiki/Lint_(software))
> - [Linters vs Formatters — Static Analysis Clarified (Codeminer42)](https://blog.codeminer42.com/static-analysis-matters-to-you-linters-vs-formatters/)

## Related concepts
- [[Formatter]] — A tool that automatically reformats code to a consistent style.
- [[Code style]]
- [[ESLint]]

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
