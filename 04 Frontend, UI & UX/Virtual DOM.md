---
title: "Virtual DOM"
aliases: []
tags: ["frontend/web-fundamentals", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "Web fundamentals"
status: new
level: intermediate
---

# Virtual DOM

> [!abstract] In a nutshell
> An in-memory copy of the page that UI frameworks diff against to update only what changed, efficiently.

## What it is
The real [[DOM]] (Document Object Model) is the live structure of a web page that the browser draws. Changing it directly is relatively slow, and changing lots of it repeatedly can make a page feel sluggish. The Virtual DOM is a lightweight copy of that structure kept in memory as plain JavaScript objects.

When your data changes, the framework (like React) builds a fresh Virtual DOM tree describing what the page should now look like. It then compares ("diffs") this new tree against the previous one to figure out exactly what changed. Finally, it makes only those minimal updates to the real DOM, instead of rebuilding the whole page.

Think of it like editing a document with track changes. Instead of reprinting the entire book every time you fix a word, you compare the new draft to the old one, find the few sentences that differ, and only reprint those pages.

> [!tip] Why it matters
> - **Performance:** updating only what changed avoids expensive full-page re-renders.
> - **Simpler code:** you describe what the UI *should* look like and let the framework work out the changes.
> - **Predictability:** the declarative model means the same data always produces the same UI.
> - It underpins how frameworks like React keep complex UIs fast and maintainable.

## Example
```jsx
// You declare the desired UI for the current count
function Counter({ count }) {
  return <p>Clicks: {count}</p>;
}
// When count goes 3 -> 4, React diffs the trees and updates
// only the text node "3" to "4" in the real DOM.
```
You never touch the real DOM yourself; the framework computes the smallest change for you.

## Diagram
```mermaid
flowchart LR
  S[State changes] --> V[Build new Virtual DOM]
  V --> D{Diff vs old Virtual DOM}
  D --> P[Minimal patch]
  P --> R[Update real DOM]
```

> [!warning] Common pitfalls
> - **Thinking it is always faster:** the Virtual DOM adds overhead; for tiny updates direct DOM edits can be quicker.
> - **Confusing it with the real DOM:** it is only an in-memory model, not what the browser renders.
> - **Ignoring keys in lists:** without stable keys, the diffing algorithm can update the wrong elements.
> - Assuming it removes the need to think about performance entirely.

## Review
What is the Virtual DOM?::A lightweight in-memory copy of the page structure that frameworks diff to find the minimal real-DOM changes. #flashcard
What is "diffing" in the context of the Virtual DOM?::Comparing the new Virtual DOM tree to the previous one to identify exactly which elements changed. #flashcard
Why use a Virtual DOM instead of editing the real DOM directly?::Direct DOM updates are slow; diffing lets the framework apply only the minimal necessary changes. #flashcard

## Related concepts
- [[DOM]] — the real page structure the Virtual DOM mirrors.
- [[React]] — the framework that popularized the Virtual DOM.
- Rendering — turning data and markup into what users see.
- [[Component]] — the reusable building blocks that produce Virtual DOM trees.
- [[Performance]] — the core reason the Virtual DOM exists.

> [!info]- Learn more
> - [Virtual DOM and Internals (React docs)](https://legacy.reactjs.org/docs/faq-internals.html)
> - [What is the Virtual DOM in React? (freeCodeCamp)](https://www.freecodecamp.org/news/what-is-the-virtual-dom-in-react/)
> - [ReactJS Virtual DOM (GeeksforGeeks)](https://www.geeksforgeeks.org/reactjs/reactjs-virtual-dom/)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
