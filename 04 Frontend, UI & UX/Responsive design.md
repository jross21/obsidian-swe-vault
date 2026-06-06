---
title: "Responsive design"
aliases: []
tags: ["frontend/concept", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "Concept"
status: new
level: intermediate
---

# Responsive design

> [!abstract] In a nutshell
> Designing interfaces that adapt to any screen size, from phone to desktop.

## What it is
Responsive design is the practice of building a website or app so its layout automatically rearranges itself to fit whatever screen it's shown on. The same page might display three columns side by side on a wide laptop, but stack those columns into a single scrollable column on a narrow phone. Nothing is cut off, nothing is too tiny to tap, and the user never has to pinch and zoom.

Think of it like water poured into different glasses. Pour the same amount of water into a tall thin glass and a short wide bowl, and it takes the shape of each container while staying the same water. A responsive [[Frontend]] does the same thing: the content stays the same, but it flows into whatever shape the screen gives it.

Behind the scenes this is mostly done with [[CSS]], using flexible sizing and rules that say "when the screen is narrower than this, change the layout." The page essentially reflows on the fly as the window or device changes size.

> [!tip] Why it matters
> - Most web traffic today comes from phones, so a layout that only looks good on desktop loses a huge share of users.
> - It saves you from building and maintaining two separate sites (one mobile, one desktop).
> - Good responsive behavior is a core part of solid [[UX]] — people stay when a site is comfortable to use on their device.

## Example
A product page shows photo, title, and "Buy" button in a neat three-column row on desktop. Resize the browser narrower and those columns reflow into a single vertical stack so everything stays readable:

```css
.products { display: flex; flex-wrap: wrap; }
.product  { flex: 1 1 300px; } /* each item is at least 300px, then wraps */
```

> [!warning] Common pitfalls
> - Designing only at desktop width and forgetting to test on a real phone, where tap targets end up too small.
> - Confusing responsive (one layout that flexes) with having a totally separate "m.example.com" mobile site.
> - Hiding important content on mobile to "save space" — users expect the same information everywhere.
> - Forgetting the viewport meta tag, which makes mobile browsers shrink the whole page instead of reflowing it.

## Review
What is responsive design?::Building a site or app so its layout automatically rearranges to fit whatever screen it is shown on — nothing cut off, nothing too tiny to tap, no pinch-and-zoom. #flashcard
How is responsive behavior achieved behind the scenes?::Mostly with CSS, using flexible sizing plus rules (media queries) that change the layout when the screen is narrower or wider than a given width. #flashcard
What does forgetting the viewport meta tag cause on mobile?::Mobile browsers shrink the whole page to fit instead of reflowing it, breaking the responsive layout. #flashcard

> [!info]- Learn more
> - [Responsive web design — MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
> - [Media query fundamentals — MDN](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Media_queries)

## Related concepts
- [[CSS]] — The language that controls how web pages look: colors, layout, fonts, spacing.
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[UX]] — The overall feel and ease of using a product, end to end.

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
