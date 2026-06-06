---
title: "PHP"
aliases: []
tags: ["programming-languages/web", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Web"
status: new
level: intermediate
---

# PHP

> [!abstract] In a nutshell
> A widely deployed server language that powers much of the existing web.

## What it is
PHP is a programming language made specifically for building the [[Backend]] of websites — the server-side part users never see, which handles logic, talks to databases, and assembles the pages your browser displays. When you submit a form or log in to a site, code on the server processes that request, and for a huge slice of the internet that code is PHP.

PHP got popular because it was easy to drop into a web page and start producing dynamic content quickly. It quietly runs an enormous portion of the web, most famously [[WordPress]], which alone powers a large fraction of all websites in existence.

Think of PHP like the plumbing inside an old, well-established building. You don't see it, it's not glamorous, and people love to complain about it — but it's everywhere, it works, and replacing it all would be a massive undertaking.

> [!tip] Why it matters
> - It runs a huge share of real, live websites, so knowing PHP means you can work on a vast amount of existing software.
> - WordPress, online stores, and countless content sites depend on it, making PHP skills very employable for web work.
> - Modern versions (PHP 7 and 8) are dramatically faster and cleaner than the language's reputation suggests.

## Example
A concrete use is a web backend or a WordPress plugin. A snippet of PHP embedded in a page:

```php
<?php
$name = "world";
echo "Hello, $name!";
?>
```

This outputs `Hello, world!` on the server before sending the page to the [[Browser]].

> [!warning] Common pitfalls
> - Old PHP tutorials teach outdated, insecure patterns — learn modern PHP, not code from a decade ago.
> - Because PHP makes it easy to mix code and HTML, beginners often create tangled messes; frameworks like [[Laravel]] help keep things organized.
> - Security mistakes (like trusting user input directly in database queries) are a classic PHP trap; always validate and escape input.

## Review
What part of a website is PHP primarily made for, and what does that part do?::The backend (server-side) — handling logic, talking to databases, and assembling the pages the browser displays. #flashcard
What single piece of software best illustrates PHP's massive footprint on the web?::WordPress, which alone powers a large fraction of all websites in existence. #flashcard
What classic PHP security trap should developers always guard against?::Trusting user input directly in database queries — always validate and escape input. #flashcard

> [!info]- Learn more
> - [PHP Manual (official)](https://www.php.net/manual/en/index.php)
> - [PHP: The Right Way — best practices](https://phptherightway.com/)

## Related concepts
- [[Laravel]]
- [[WordPress]]
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
