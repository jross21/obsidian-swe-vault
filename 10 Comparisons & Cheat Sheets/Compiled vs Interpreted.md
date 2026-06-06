---
title: "Compiled vs Interpreted"
tags: ["comparison", "type/comparison"]
status: new
level: beginner
---

# Compiled vs Interpreted

> A [[Compiler]] translates your whole program into machine code ahead of time, while an [[Interpreter]] reads and runs your code line by line at runtime.

## TL;DR
Reach for a [[Compiler]] when you want maximum speed and an upfront check that the program is well-formed; reach for an [[Interpreter]] when you want fast feedback, easy experimentation, and portability across machines.

## Side by side
| Aspect | [[Compiler]] | [[Interpreter]] |
| --- | --- | --- |
| When translation happens | Once, before running | Each time, while running |
| Output | Standalone machine code | No separate artifact |
| Startup vs runtime speed | Slow build, fast execution | Instant start, slower execution |
| Error reporting | Many errors caught at build time | Errors surface only when a line runs |
| Portability | Rebuild per target platform | Same code runs anywhere the interpreter exists |
| Typical languages | C, Rust, Go | Python, Ruby, JavaScript |
| Debugging feel | Edit, rebuild, rerun | Edit and rerun immediately |

## When to use which
- **Choose [[Compiler]] when** … you need top runtime performance, you ship a self-contained binary, or you want type and syntax errors caught before release.
- **Choose [[Interpreter]] when** … you value a tight edit-run loop, you script or prototype quickly, or you want one codebase to run unchanged across platforms.

## Related
- [[Compiler]]
- [[Interpreter]]
- [[Bytecode]]
- Just-in-time compilation

---
*A cheat sheet · part of [[Comparisons & Cheat Sheets (MOC)|Comparisons]]*
