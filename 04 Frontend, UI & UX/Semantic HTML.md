---
title: "Semantic HTML"
aliases: []
tags: ["frontend/more-concepts", "type/concept", "topic/web"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Semantic HTML

> [!abstract] In a nutshell
> Semantic HTML means using HTML tags that describe what content *is* — like nav, article, or header — rather than generic boxes, so the meaning of a page is clear to browsers, assistive tools, and search engines.

## What it is
HTML is the language that structures web pages. You *could* build an entire page out of plain `<div>` and `<span>` tags — generic containers that mean nothing on their own — and style them to look right. Semantic HTML instead uses tags whose names describe the role of the content: `<nav>` for navigation, `<header>` for a page or section header, `<article>` for a self-contained piece, `<footer>` for the footer, `<button>` for a real button.

The visual result can look identical either way. The difference is meaning. A `<nav>` tells the browser, a screen reader, and Google "this is the navigation," while a `<div class="nav">` only tells humans reading the code.

Think of it like labeling moving boxes. You can stack a dozen identical brown boxes (all `<div>`s) and only you know what's inside. Or you can label them "Kitchen," "Books," "Fragile" (semantic tags). When someone else — or a machine — needs to find something, the labels make it instantly clear.

> [!tip] Why it matters
> - **Accessibility:** screen readers can announce regions and let users jump between them, which generic divs can't support.
> - **SEO:** clear structure helps search engines understand and rank your content; see [[SEO]].
> - **Maintainability:** other developers (and future you) read the markup faster when tags describe intent.
> - **Built-in behavior:** real elements like `<button>` come with keyboard support and focus for free.

## Example
```html
<!-- Non-semantic: everything is a generic div -->
<div class="header">...</div>
<div class="nav">...</div>
<div class="main">...</div>

<!-- Semantic: tags describe the content's role -->
<header>...</header>
<nav>...</nav>
<main>...</main>
```
Both can look the same on screen, but the semantic version is far clearer to browsers, assistive tech, and crawlers.

## Diagram
```mermaid
flowchart TD
  H[header] --> P[Page]
  N[nav] --> P
  M[main] --> P
  M --> A[article]
  F[footer] --> P
```

> [!warning] Common pitfalls
> - **Div soup.** Wrapping everything in `<div>`s loses all meaning and hurts accessibility and SEO.
> - **Fake buttons.** A clickable `<div>` skips the keyboard support and focus a real `<button>` gives you.
> - **Using tags for looks.** Don't pick `<h2>` because it's a nice size — use [[CSS]] for styling and tags for meaning.
> - **Overusing one element.** Multiple `<main>` elements or random `<article>`s confuse the structure.

## Review
What is semantic HTML?::Using HTML tags that describe the meaning or role of content rather than generic containers. #flashcard
Give two benefits of semantic HTML.::Better accessibility for screen readers and better SEO; also clearer, more maintainable code. #flashcard
Why is a real button better than a clickable div?::A real button comes with keyboard support and focus handling built in. #flashcard

## Related concepts
- [[Accessibility]] — semantic tags are foundational to accessible pages
- [[SEO]] — clear structure helps search engines understand content
- [[CSS]] — handles appearance so tags can be chosen for meaning
- [[Usability]] — well-structured pages are easier and clearer to use
- [[Utility classes]] — about styling, a separate concern from meaning

> [!info]- Learn more
> - [Semantic HTML – web.dev](https://web.dev/learn/html/semantic-html)
> - [Semantics – MDN Web Docs Glossary](https://developer.mozilla.org/en-US/docs/Glossary/Semantics)
> - [What is Semantic HTML and Why Is It Important for Accessibility? – Codecademy](https://www.codecademy.com/resources/blog/semantic-html)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
