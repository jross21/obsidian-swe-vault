---
title: "WordPress"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# WordPress

> [!abstract] In a nutshell
> A free, open-source content management system that lets people build and run websites without writing code from scratch.

## What it is
WordPress is a *content management system* (CMS): software whose job is to store your website's words, images, and pages and then display them to visitors. You log into a dashboard, type your content, click publish, and WordPress turns it into a live web page.

Under the hood it is written in the [[PHP]] programming language and stores everything in a [[Database]] (usually MySQL). But the whole point is that you rarely touch that code. You customize the look with "themes" and add features with "plugins," like installing apps on a phone.

Imagine a restaurant where the kitchen, menus, and seating are already set up. You just decide what to serve and how to decorate. WordPress is that ready-made restaurant for websites; you bring the content and style, it handles the machinery.

> [!tip] Why it matters
> - Powers a huge share of the world's websites, from personal blogs to large company sites and online stores.
> - Lets non-programmers create and update sites, lowering the barrier to having a web presence.
> - A massive ecosystem of free and paid plugins and themes means most features already exist.
> - Being open-source means it is free to use and you are not locked into one company.

## Example
A real-world setup: a bakery installs WordPress, picks a clean theme, adds a "contact form" plugin, and writes pages for its menu and hours. Within an afternoon it has a working website, no [[HTML]] or [[CSS]] required.

## Diagram
```mermaid
flowchart TD
    A[Author writes post in dashboard] --> B[WordPress saves to database]
    C[Visitor opens the site] --> D[WordPress fetches content]
    D --> B
    B --> E[Theme formats it into a page]
    E --> F[Visitor sees the web page]
```

> [!warning] Common pitfalls
> - Confusing WordPress.com (a hosted service) with WordPress.org (the self-hosted software); they have different costs and freedoms.
> - Installing too many plugins, which can slow the site down or cause conflicts.
> - Forgetting updates, since outdated WordPress and plugins are a common security risk.
> - Assuming "no code" means "no maintenance"; sites still need backups and care.

## Review
What kind of software is WordPress?::A content management system (CMS) for building and running websites. #flashcard
What language is WordPress written in?::PHP, paired with a database such as MySQL. #flashcard
How do you add new features to a WordPress site without coding?::By installing plugins (and changing the look with themes). #flashcard

## Related concepts
- [[PHP]] — the language WordPress is built in
- [[Database]] — where WordPress stores all content
- [[HTML]] — the page format WordPress generates for visitors
- [[CSS]] — controls the visual styling, often set through themes
- [[Open source]] — WordPress is free and openly licensed

> [!info]- Learn more
> - [WordPress.org official site](https://wordpress.org/)
> - [WordPress entry on Wikipedia](https://en.wikipedia.org/wiki/WordPress)
> - [What is a CMS? Beginner's Guide (WPBeginner)](https://www.wpbeginner.com/glossary/content-management-system-cms/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
