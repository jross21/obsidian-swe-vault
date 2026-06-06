---
title: "ESLint"
aliases: []
tags: ["runtimes-build/more-concepts", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "More concepts"
status: new
level: intermediate
---

# ESLint

> [!abstract] In a nutshell
> ESLint is a tool that scans JavaScript code without running it to flag likely bugs and enforce a consistent style.

## What it is
ESLint is a "linter" for JavaScript — a tool that reads your code and points out problems before you ever run it. This is called static analysis: it inspects the written code itself, rather than watching it execute. ESLint catches things like unused variables, missing semicolons, accidental mistakes, and style inconsistencies.

It works from a set of rules, and those rules are configurable — you can turn them on or off, adjust their strictness, or add your own. Teams often share one ESLint configuration so everyone's code looks and behaves consistently. Many of the issues ESLint finds it can also fix automatically.

Think of ESLint like a spell-checker and grammar-checker for code. As you write, it underlines the suspicious bits and suggests corrections, so problems get caught early instead of surfacing later as confusing bugs.

> [!tip] Why it matters
> - Catches bugs and typos before the code runs, saving debugging time.
> - Enforces a consistent style across a whole team's codebase.
> - Integrates into editors and [[CI/CD]] pipelines, so checks happen automatically.
> - Can auto-fix many issues, reducing tedious manual cleanup.

## Example
```javascript
function greet(name) {
  var msg = "hello"   // ESLint: 'msg' is assigned but never used
  return name;
}
```
ESLint would flag `msg` as an unused variable and the missing semicolon, helping you spot dead code and style slips instantly.

## Diagram
```mermaid
flowchart LR
    A[Your JavaScript code] --> B[ESLint reads it]
    B --> C{Matches a rule?}
    C -->|Problem found| D[Show warning or error]
    C -->|Auto-fixable| E[Fix automatically]
    C -->|Clean| F[Pass]
```

> [!warning] Common pitfalls
> - Over-configuring rules until ESLint becomes noisy and developers start ignoring it.
> - Confusing ESLint (style and likely-bug checks) with a type checker like [[TypeScript]] — they catch different things.
> - Forgetting that ESLint analyzes code statically, so it can't catch every runtime bug.
> - Letting each developer use their own config, which defeats the goal of consistency.

## Review
What is ESLint?::A static analysis tool that scans JavaScript code to find likely problems and enforce style. #flashcard
What does "static analysis" mean?::Inspecting the written code without running it. #flashcard
Why do teams share one ESLint config?::To keep everyone's code consistent in style and quality. #flashcard

## Related concepts
- [[JavaScript]] — the language ESLint primarily checks.
- [[Linter]] — the general category of tools ESLint belongs to.
- [[TypeScript]] — adds type checking that complements ESLint.
- [[CI/CD]] — pipelines often run ESLint automatically.
- Static Analysis — the technique ESLint uses.

> [!info]- Learn more
> - [ESLint - official site](https://eslint.org/)
> - [ESLint - Wikipedia](https://en.wikipedia.org/wiki/ESLint)
> - [Static analysis - web.dev](https://web.dev/learn/testing/get-started/static-analysis)

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
