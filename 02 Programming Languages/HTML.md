---
title: "HTML"
aliases: ["HTML/CSS/JS"]
tags: ["programming-languages/web-markup", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web (markup)"
status: new
level: intermediate
---

# HTML

> [!abstract] In a nutshell
> The markup language that defines the structure and content of web pages (not a programming language).

## What it is
HTML (HyperText Markup Language) is how you tell a browser what's on a web page and how it's organized: this is a heading, this is a paragraph, this is an image, this is a link. You write it by wrapping content in "tags" — little labels in angle brackets — so the browser knows what each piece is.

It's worth stressing that HTML is a *markup* language, not a programming language. It doesn't make decisions, loop, or do math. It just describes structure and content. The decisions come from [[JavaScript]], and the styling comes from [[CSS]].

Think of HTML as the framing of a house: the walls, doorways, and rooms. It defines where everything goes, but it's not the paint ([[CSS]]) or the electricity that makes the lights turn on ([[JavaScript]]).

> [!tip] Why it matters
> - Every single web page is built on HTML — it's the skeleton everything else hangs on.
> - Browsers turn your HTML into the [[DOM]], the live structure that code and styles work against.
> - Writing clean, well-labeled HTML is the foundation of accessibility and good search ranking.

## Example
```html
<h1>Title</h1>
<p>A short paragraph of text.</p>
<a href="https://example.com">A link</a>
```
The tags label each piece — a top heading, a paragraph, and a clickable link — so the browser can display them correctly.

> [!warning] Common pitfalls
> - Beginners assume HTML is "coding" in the logic sense; it only describes structure, it can't make decisions.
> - Forgetting to close a tag (e.g. leaving out `</p>`) can quietly break the whole page layout.
> - Using tags for how they *look* instead of what they *mean* hurts accessibility — pick tags by meaning.

## Review
Why is HTML a markup language rather than a programming language?::It only describes structure and content — it can't make decisions, loop, or do math; logic comes from JavaScript and styling from CSS. #flashcard
What does a browser turn your HTML into so that code and styles can work against it?::The DOM — a live, tree-shaped structure of the page. #flashcard
Why should you choose HTML tags by meaning rather than how they look?::Using tags for their appearance instead of their meaning hurts accessibility and search ranking. #flashcard

> [!info]- Learn more
> - [HTML: HyperText Markup Language (MDN)](https://developer.mozilla.org/en-US/docs/Web/HTML)
> - [Structuring content with HTML (MDN)](https://developer.mozilla.org/en-US/docs/Learn/HTML/Introduction_to_HTML)

## Related concepts
- [[CSS]] — The language that controls how web pages look: colors, layout, fonts, spacing.
- [[JavaScript]] — The language of the web browser; also runs servers via Node.js.
- [[DOM]] — A live, tree-shaped representation of a web page that code can read and change.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
