---
title: "Vue.js"
aliases: []
tags: ["frontend/framework", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "Framework"
status: new
level: intermediate
---

# Vue.js

> [!abstract] In a nutshell
> A progressive, approachable JavaScript framework for building user interfaces.

## What it is
Vue.js (usually just "Vue") is a [[JavaScript]] framework for building the [[Frontend]] of web apps. Like [[React]], it lets you build interfaces out of reusable [[Component|components]] and automatically keeps the screen in sync with your data, so when the data changes, the page updates itself.

Vue is often described as "progressive," meaning you can adopt it gradually. You can sprinkle a little Vue onto a single page of an existing site, or use it to build a large, complex app from scratch. It's known for being approachable: its templates look a lot like ordinary [[HTML]] with some extra sprinkles, which many beginners find easier to grasp than other tools.

Think of Vue like a modular furniture system you can ease into. You might start by adding one shelf to a room you already have, and later, if you like it, build out a whole fitted wall unit. You're not forced to commit to the full system on day one.

> [!tip] Why it matters
> - It offers an easier on-ramp than [[React]] for many newcomers, with templates close to familiar [[HTML]].
> - It has a strong, friendly community and good official documentation.
> - Its "progressive" nature lets you add it bit by bit instead of rewriting an existing site all at once.

## Example
```html
<template>
  <button @click="count++">Clicked {{ count }} times</button>
</template>
<script setup>
import { ref } from 'vue'
const count = ref(0)
</script>
```
Clicking the button increases `count`, and Vue automatically updates the text on screen to match.

> [!warning] Common pitfalls
> - Assuming skills transfer one-to-one from [[React]] — the core ideas are similar, but the syntax and conventions differ.
> - Mixing up Vue versions (Vue 2 vs Vue 3); older tutorials may use patterns that no longer apply.
> - Reaching for Vue on a tiny static page where plain [[HTML]] and a dash of [[JavaScript]] would do.

## Review
What does it mean that Vue is "progressive"?::You can adopt it gradually, from sprinkling a little Vue onto one page of an existing site to building a large app from scratch. #flashcard
Why do many beginners find Vue approachable?::Its templates look a lot like ordinary HTML with some extra sprinkles, which many find easier to grasp than other tools. #flashcard
What common pitfall arises from mixing up Vue versions?::Older tutorials for Vue 2 may use patterns that no longer apply in Vue 3, leading to confusion. #flashcard

> [!info]- Learn more
> - [Vue.js - The Progressive JavaScript Framework](https://vuejs.org/)
> - [Introduction - Vue.js Guide](https://vuejs.org/guide/introduction.html)
> - [Vue.js - Wikipedia](https://en.wikipedia.org/wiki/Vue.js)

## Related concepts
- [[React]] — A popular JavaScript library for building user interfaces from reusable components.
- [[Component]] — A self-contained, reusable piece of UI with its own logic and look.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
