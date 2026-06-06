---
title: "Transpiler (source-to-source compiler)"
aliases: ["source-to-source compiler", "Transpiler (source-to-source compiler)"]
tags: ["core-concepts/translation", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Translation"
status: new
level: intermediate
---

# Transpiler

> [!abstract] In a nutshell
> A compiler that converts one high-level language into another high-level language.

## What it is
A transpiler is a special kind of [[Compiler]] that translates code from one human-friendly language into another human-friendly language, rather than down to low-level [[Machine code]]. Both the input and the output are languages a programmer could read and write.

Think of translating a document from British English into American English. You're not converting it into a completely different form like braille or audio; you're rewriting it in another version of roughly the same kind of language so a different audience can read it comfortably. A transpiler does the same: it rewrites your code in a sibling language.

The most common reason to do this is to write in a newer or nicer language and then convert it to one that's widely supported. For example, [[TypeScript]] gets transpiled into JavaScript so it can run in any browser, and [[Babel]] converts modern JavaScript into older JavaScript that older browsers understand.

> [!tip] Why it matters
> - Lets you write in a newer or nicer language and run it where only the old one is supported.
> - Helps you adopt modern features today while still supporting older environments.
> - Keeps your code readable in both forms, since the output is still a high-level language you can inspect.

## Example
```bash
tsc app.ts          # transpiles TypeScript into plain JavaScript (app.js)
```
The TypeScript file becomes a JavaScript file that browsers can run; [[Babel]] does a similar job for modern-to-older JavaScript.

## Diagram
```mermaid
flowchart LR
    A[TypeScript source] --> B[Transpiler]
    B --> C[JavaScript source]
    C --> D[Runtime or browser]
    D --> E[Program runs]
```

> [!warning] Common pitfalls
> - Thinking transpiling makes code faster; it changes the language, not usually the performance.
> - Forgetting the output still needs a [[Runtime]] or environment to actually run; transpiling alone doesn't execute anything.
> - Confusing it with a regular [[Compiler]] that targets machine code; a transpiler stays at the high-level language layer.

## Review
How does a transpiler differ from a regular compiler?::A transpiler converts one high-level language into another high-level language, instead of targeting low-level machine code. #flashcard
Why would you transpile TypeScript to JavaScript?::So code written in a newer or nicer language can run where only the older, widely-supported language is available. #flashcard
Does transpiling make code faster?::No; it changes the language, not usually the performance, and the output still needs a runtime to execute. #flashcard

> [!info]- Learn more
> - [TypeScript: Documentation - Using Babel with TypeScript](https://www.typescriptlang.org/docs/handbook/babel-with-typescript.html)
> - [@babel/preset-typescript · Babel](https://babeljs.io/docs/babel-preset-typescript)

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[TypeScript]] — JavaScript with added static types that catch errors before running.
- [[Babel]] — A tool that converts modern JavaScript into versions older browsers understand.

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
