---
title: "Browser"
aliases: []
tags: ["programming-languages/more-concepts", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Browser

> [!abstract] In a nutshell
> A web browser is the program that fetches web pages from the internet and turns their code into the pages you see and click.

## What it is
A browser is the software you use to visit websites — examples include Chrome, Safari, Firefox, and Edge. When you type a web address, the browser reaches out across the internet to a server, downloads the page's files, and displays them on your screen.

Those files are mostly written in three languages: [[HTML]] (the structure and content), [[CSS]] (the styling and layout), and [[JavaScript]] (the interactive behavior). The browser's "rendering engine" reads this code and paints the actual buttons, text, and images you see. Different browsers use different engines — Chrome uses Blink, Safari uses WebKit, Firefox uses Gecko.

Think of a browser like a restaurant kitchen. You hand over an order (the web address), the kitchen fetches the raw ingredients (HTML, CSS, JavaScript) from the pantry (the server), then cooks and plates a finished dish (the visible web page) for you.

> [!tip] Why it matters
> - The browser is the main gateway through which people use the web every day.
> - It is the runtime that web applications run inside — for many apps, the browser *is* the platform.
> - Differences between browser engines are why developers must test their sites in several browsers.
> - Browsers also handle security, privacy, and storing data like cookies and logins.

## Example
When you visit `example.com`, the browser does roughly this: requests the page, receives HTML, builds a tree of the page's structure (the DOM), applies CSS styles, runs any JavaScript, and finally draws the result on screen.
```text
URL typed --> request sent --> HTML/CSS/JS downloaded --> page rendered on screen
```
This is why a slow connection shows a blank page first, then text, then images, as each piece arrives.

## Diagram
```mermaid
sequenceDiagram
    participant U as You
    participant B as Browser
    participant S as Web Server
    U->>B: Type a web address
    B->>S: Request the page
    S-->>B: Send HTML, CSS, JavaScript
    B->>B: Render into a visible page
    B-->>U: Show the finished page
```

> [!warning] Common pitfalls
> - Assuming every browser renders a page identically — engines differ, so always test across browsers.
> - Confusing the browser with a search engine; a browser displays any site, while a search engine helps you find sites.
> - Forgetting that JavaScript runs on the user's machine inside the browser, which has security implications.
> - Heavy pages can overwhelm the browser's rendering and memory, slowing everything down.

## Review
What does a web browser do?::Fetches web page files from a server and renders them into the pages you see and interact with. #flashcard
Which three languages does a browser turn into a web page?::HTML for structure, CSS for styling, and JavaScript for behavior. #flashcard
What is a browser's rendering engine?::The part that reads HTML, CSS, and JavaScript and paints the visible page on screen. #flashcard

## Related concepts
- [[HTML]] — defines a web page's structure and content.
- [[CSS]] — controls how a web page looks.
- [[JavaScript]] — adds interactivity that runs inside the browser.
- [[DOM]] — the page structure the browser builds and updates.
- [[HTTP]] — the protocol browsers use to request pages.

> [!info]- Learn more
> - [Browser engine - Wikipedia](https://en.wikipedia.org/wiki/Browser_engine)
> - [Rendering engine - MDN Web Docs](https://developer.mozilla.org/en-US/docs/Glossary/Engine/Rendering)
> - [Understanding Browser Rendering Engines - BrowserStack](https://www.browserstack.com/guide/browser-rendering-engine)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
