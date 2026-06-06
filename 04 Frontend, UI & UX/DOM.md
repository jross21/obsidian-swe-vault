---
title: "DOM (Document Object Model)"
aliases: ["Document", "Document Object Model", "DOM (Document Object Model)"]
tags: ["frontend/web", "type/concept", "topic/web", "topic/ai"]
category: "Frontend, UI & UX"
sub-category: "Web"
status: new
level: intermediate
---

# DOM

> [!abstract] In a nutshell
> A live, tree-shaped representation of a web page that code can read and change.

## What it is
When a browser loads a web page, it reads the page's [[HTML]] and turns it into a structured, in-memory model called the DOM (Document Object Model). Each tag, like a heading, paragraph, button, or list item, becomes an object the browser tracks. These objects are arranged in a tree, with the whole page at the top and everything else nested underneath, the way a paragraph sits inside a section which sits inside the page.

The key word is "live." The DOM isn't just a static snapshot; it's the browser's working copy of the page. When [[JavaScript]] adds, removes, or changes objects in the DOM, the screen updates to match. That's how a page can change after it loads without fetching a brand-new page.

Think of the HTML file as a blueprint and the DOM as the actual building constructed from it. Once the building exists, you don't re-read the blueprint to add a room; you renovate the building directly. JavaScript renovates the live DOM, and you see the changes instantly.

> [!tip] Why it matters
> - It's how [[JavaScript]] dynamically updates what's on screen without reloading the whole page.
> - Every interactive web feature, like dropdowns, live search, and adding items to a cart, works by changing the DOM.
> - Understanding the DOM helps you reason about why a page looks or behaves a certain way.

## Example
```javascript
// Add a new item to a to-do list when a button is clicked
const list = document.getElementById("todos");
const item = document.createElement("li");
item.textContent = "Walk the dog";
list.appendChild(item); // the new item appears on screen immediately
```
This creates a new list-item object and attaches it to the list in the DOM, so it shows up right away.

## Diagram
```mermaid
flowchart TD
    HTML[HTML source] -->|parsed by browser| DOM[document]
    DOM --> Html[html]
    Html --> Head[head]
    Html --> Body[body]
    Body --> H1[heading]
    Body --> List[ul]
    List --> Item[li]
    JS[JavaScript] -->|read and change| DOM
    DOM -->|updates| Screen[Rendered page]
```

> [!warning] Common pitfalls
> - Confusing the [[HTML]] source file with the DOM — the file is the starting point, but the DOM is the living version the browser actually shows.
> - Trying to change the DOM before the page has finished loading, so the element you want isn't there yet.
> - Updating the DOM too often in big loops, which can make pages slow; frameworks like [[React]] exist partly to manage this efficiently.

## Review
What does it mean that the DOM is "live" rather than a static snapshot?::It is the browser's working copy of the page, so when JavaScript changes objects in the DOM, the screen updates to match without fetching a new page. #flashcard
How does the browser create the DOM?::It reads the page's HTML and turns each tag into an object, arranging them in a tree with the whole page at the top and elements nested underneath. #flashcard
Why can updating the DOM too often in big loops be a problem?::It can make pages slow; frameworks like React exist partly to manage DOM updates efficiently. #flashcard

> [!info]- Learn more
> - [Document Object Model (DOM) - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Web/API/Document_Object_Model)
> - [Document Object Model - Wikipedia](https://en.wikipedia.org/wiki/Document_Object_Model)
> - [HTML DOM (Document Object Model) - GeeksforGeeks](https://www.geeksforgeeks.org/javascript/dom-document-object-model/)

## Related concepts
- [[HTML]] — The markup language that defines the structure and content of web pages (not a programming language).
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
