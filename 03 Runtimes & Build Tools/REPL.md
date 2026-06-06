---
title: "REPL"
aliases: []
tags: ["runtimes-build/dev-tool", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Dev tool"
status: new
level: intermediate
---

# REPL

> [!abstract] In a nutshell
> An interactive prompt that runs code one line at a time and shows results immediately.

## What it is
A REPL is an interactive environment where you type a line of code, press enter, and instantly see the result. The name stands for Read–Eval–Print Loop: it Reads what you type, Evaluates it, Prints the answer, and Loops back to wait for your next line.

Unlike running a whole program file, a REPL lets you poke at code piece by piece. You can define a [[Variable]], call a function, check a value, and adjust on the fly — all in a live conversation with the language. It's powered by the language's [[Interpreter]], which executes each line on the spot.

It's like a pocket calculator for code. You punch in an expression, get the answer right away, then try the next one. There's no "compile, run, wait" cycle — just immediate back-and-forth.

> [!tip] Why it matters
> - Great for experimenting and learning a language quickly, since feedback is instant.
> - Perfect for testing a small idea or checking how a function behaves without writing a full program.
> - Handy for debugging — you can paste in a snippet and inspect exactly what it produces.

## Example
Opening the [[Python]] or [[Node.js]] shell and typing expressions one at a time:

```python
>>> 2 + 3
5
>>> name = "Ada"
>>> f"Hello, {name}"
'Hello, Ada'
```

Each line runs immediately and prints its result, no file or build step needed.

> [!warning] Common pitfalls
> - Forgetting that work in a REPL is temporary — close it and your variables and definitions are gone unless you saved them to a file.
> - Mistaking the REPL for the whole program — it's a scratchpad for trying things, not where you build the finished app.
> - Confusing it with a plain [[Terminal]]; the terminal runs system commands, while a REPL runs a specific language's code.

## Review
What do the four letters in REPL stand for?::Read, Eval, Print, Loop — it reads what you type, evaluates it, prints the result, and loops back for the next line. #flashcard
How does a REPL differ from running a whole program file?::A REPL lets you run code piece by piece in a live conversation with the language, instead of executing an entire file at once. #flashcard
How is a REPL different from a plain terminal?::A terminal runs system commands, while a REPL runs a specific language's code via its interpreter. #flashcard

> [!info]- Learn more
> - [Read–eval–print loop - Wikipedia](https://en.wikipedia.org/wiki/Read%E2%80%93eval%E2%80%93print_loop)
> - [What Is REPL? - DigitalOcean](https://www.digitalocean.com/community/tutorials/what-is-repl)
> - [NodeJS REPL (READ, EVAL, PRINT, LOOP) - GeeksforGeeks](https://www.geeksforgeeks.org/node-js/node-js-repl-read-eval-print-loop/)

## Related concepts
- [[Interpreter]] — A tool that reads and executes source code line by line at runtime, without a separate compile step.
- [[Terminal]] — A text window where you type commands to control your computer directly.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
