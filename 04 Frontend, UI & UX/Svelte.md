---
title: "Svelte"
aliases: []
tags: ["frontend/framework", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Framework"
status: new
level: intermediate
---

# Svelte

> [!abstract] In a nutshell
> A frontend framework that compiles components away for very lean, fast output.

## What it is
Svelte is a [[JavaScript]] framework for building the [[Frontend]] of web apps from reusable [[Component|components]], much like [[React]] or [[Vue.js]]. Its big difference is how it works behind the scenes. Most frameworks ship a chunk of their own code to the browser, which runs alongside your app and updates the page as data changes. Svelte takes a different path: it does that work ahead of time, during a build step, using a [[Bundler]]-style [[Compiler]].

In other words, Svelte "compiles itself away." When you build your app, Svelte converts your components into small, plain JavaScript that directly updates the page. The browser doesn't have to download and run a big framework, so the final result is leaner and often faster.

Think of it like meal prep versus cooking from scratch at dinnertime. Most frameworks bring the whole kitchen along and cook live in the browser. Svelte does the chopping and prepping in advance, so at "dinnertime" there's far less work left to do and the meal arrives quickly.

> [!tip] Why it matters
> - It produces less code and faster apps, since there's no large framework to download at runtime.
> - Its syntax is concise, so you often write fewer lines to achieve the same thing.
> - It's growing in popularity, making it an increasingly practical choice for new projects.

## Example
```svelte
<script>
  let count = 0;
</script>

<button on:click={() => count++}>
  Clicked {count} times
</button>
```
Svelte compiles this into lean JavaScript that updates the button text directly whenever `count` changes.

> [!warning] Common pitfalls
> - Expecting a giant ecosystem like [[React]]'s — Svelte's is smaller, though growing, so you may find fewer ready-made libraries.
> - Forgetting that the "magic" happens at build time, so a [[Bundler]] or build step is part of how Svelte works.
> - Underestimating the learning shift if you're used to other frameworks; Svelte's reactivity model looks deceptively simple but works differently.

## Review
What makes Svelte fundamentally different from frameworks like React or Vue?::Svelte does its work ahead of time during a build-step compile, converting components into lean plain JavaScript, instead of shipping a large framework that runs in the browser at runtime. #flashcard
Why do Svelte apps tend to be leaner and faster?::Because there is no big framework to download and run at runtime — the compiler outputs small JavaScript that updates the page directly. #flashcard
When does Svelte's "magic" actually happen?::At build time, which is why a bundler or build step is an essential part of how Svelte works. #flashcard

> [!info]- Learn more
> - [Svelte — official site and docs](https://svelte.dev/)
> - [Getting started with Svelte — MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Frameworks_libraries/Svelte_getting_started)
> - [Svelte — Wikipedia](https://en.wikipedia.org/wiki/Svelte)

## Related concepts
- [[Component]] — A self-contained, reusable piece of UI with its own logic and look.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[Bundler]] — A tool that combines and optimizes your source files into a few files for delivery.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
