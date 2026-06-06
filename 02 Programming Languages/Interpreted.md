---
title: "Interpreted"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Interpreted

> [!abstract] In a nutshell
> An interpreted language is run by another program that reads and executes your code on the fly, rather than translating the whole program into machine code ahead of time.

## What it is
When you write code, the computer's processor cannot read it directly — it only understands machine code (raw numeric instructions). There are two broad ways to bridge that gap. A compiled language is translated entirely into machine code before it runs, producing an executable file. An interpreted language skips that upfront step: a separate program called an interpreter reads your source code and carries out its instructions as it goes.

Because there is no separate build step, interpreted code runs the moment you write it — you save the file and run it. The trade-off is speed: doing the translation work during execution is generally slower than running pre-compiled machine code. Common interpreted languages include [[Python]], [[Ruby]], [[JavaScript]], and PHP. In practice many "interpreted" languages today use clever tricks like just-in-time (JIT) compilation to speed up hot code paths.

Think of a live interpreter at a meeting translating a speech sentence by sentence as the speaker talks. A compiler is more like translating a whole book in advance and handing over the finished translation. The live interpreter lets you start immediately but works a little slower in the moment.

> [!tip] Why it matters
> - Faster feedback loop: no build step means you can run and test code instantly.
> - Easier portability: the same source runs anywhere the interpreter is installed.
> - Great for scripting, quick experiments, and learning to program.
> - The trade-off is usually slower raw execution than compiled languages.

## Example
```python
# hello.py
print("Hello, world!")
```
Run it directly with `python hello.py` — no separate compile step. The Python interpreter reads the file and executes each line on the spot.

## Diagram
```mermaid
flowchart LR
    A[Source code] --> B[Interpreter reads line by line]
    B --> C[Executes each instruction now]
    C --> D[Program output]
```

> [!warning] Common pitfalls
> - Assuming "interpreted" always means slow — modern JIT interpreters can be very fast.
> - Forgetting that errors may only surface at runtime, when that line actually executes.
> - Treating the labels as absolute; many languages blur the line between compiled and interpreted.

## Review
What runs an interpreted language?::An interpreter program that reads and executes the source code on the fly. #flashcard
What is the main trade-off of interpreted vs compiled?::Faster development and portability, but generally slower raw execution. #flashcard
Name two interpreted languages.::Python and JavaScript (also Ruby, PHP). #flashcard

## Related concepts
- Compiled — the opposite approach: translate everything to machine code first.
- [[Compiler]] — the tool that does that ahead-of-time translation.
- [[Python]] — a widely used interpreted language.
- [[JavaScript]] — the interpreted language of the web.
- [[Machine Code]] — the low-level instructions an interpreter ultimately runs.

> [!info]- Learn more
> - [Interpreted vs Compiled Programming Languages | freeCodeCamp](https://www.freecodecamp.org/news/compiled-versus-interpreted-languages/)
> - [Difference between Compiled and Interpreted Language - GeeksforGeeks](https://www.geeksforgeeks.org/compiler-design/difference-between-compiled-and-interpreted-language/)
> - [Compiled vs. Interpreted Programming Languages | Baeldung](https://www.baeldung.com/cs/compiled-vs-interpreted-languages)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
