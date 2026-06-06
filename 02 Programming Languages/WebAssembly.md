---
title: "WebAssembly (Wasm)"
aliases: ["Wasm", "WebAssembly (Wasm)"]
tags: ["programming-languages/web-low-level", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web (low-level)"
status: new
level: intermediate
---

# WebAssembly

> [!abstract] In a nutshell
> A binary format that runs near-native-speed code in the browser, compiled from C/Rust/etc.

## What it is
WebAssembly (often shortened to Wasm) is a special low-level format that web browsers can run extremely fast — close to the speed of a program installed directly on your computer. It isn't a language you write by hand; instead, you write code in a language like C, C++, or [[Rust]], and a [[Compiler]] translates it into this compact binary Wasm format that the [[Browser]] can execute.

For a long time, [[JavaScript]] was the only language that ran in browsers, and while great for many things, it isn't ideal for heavy number-crunching like games, video editing, or 3D graphics. WebAssembly fills that gap. It runs alongside JavaScript, handling the performance-intensive parts, while JavaScript still manages the page and the user interface.

Think of WebAssembly like bringing a professional power tool onto a job site that previously only had hand tools. The hand tools (JavaScript) are flexible and fine for most tasks, but when you hit something that needs raw muscle, you plug in the power tool to get it done fast.

> [!tip] Why it matters
> - It brings high-performance computing — and entire other languages — to the web, enabling things that were too slow for JavaScript alone.
> - It lets developers reuse existing code written in C, C++, or Rust inside a browser without rewriting it.
> - It runs in a secure sandbox, so this fast code still can't freely access your machine, keeping the web safe.

## Example
A concrete example is running games or heavy apps directly in the browser — full 3D games, photo editors, and even desktop software (like CAD tools) now run in a tab with no install. Under the hood, performance-critical code compiled to Wasm does the heavy lifting while JavaScript ties it into the page.

> [!warning] Common pitfalls
> - WebAssembly doesn't replace JavaScript — they work together, with JavaScript handling the page and Wasm handling the heavy compute.
> - It's not something most web developers write directly; you compile to it from another language.
> - It can't directly touch the page's elements on its own; it relies on JavaScript to interact with the browser's user interface.

## Review
Do you write WebAssembly by hand?::No — you write code in a language like C, C++, or Rust, and a compiler translates it into the compact binary Wasm format. #flashcard
Why was WebAssembly created when JavaScript already existed?::JavaScript isn't ideal for heavy number-crunching (games, video editing, 3D); Wasm runs those performance-intensive parts at near-native speed. #flashcard
Can WebAssembly directly manipulate page elements?::No — it relies on JavaScript to interact with the browser's user interface. #flashcard

> [!info]- Learn more
> - [WebAssembly - MDN Web Docs](https://developer.mozilla.org/en-US/docs/WebAssembly)
> - [WebAssembly concepts - MDN](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Concepts)
> - [WebAssembly official site](https://webassembly.org/)

## Related concepts
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Browser]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
