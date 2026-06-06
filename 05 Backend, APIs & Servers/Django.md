---
title: "Django"
aliases: []
tags: ["backend/framework", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Framework"
status: new
level: intermediate
---

# Django

> [!abstract] In a nutshell
> A full-featured Python web framework that comes "batteries included" with an ORM, admin panel, and auth built in.

## What it is
Django is a large, mature framework for building web apps in [[Python]]. Its motto is "batteries included," meaning it ships with most of the parts you'd otherwise have to bolt on yourself: a database layer (an [[ORM]]), user [[Authentication vs authorization|authentication]], form handling, security protections, and even a ready-made admin interface for managing your data.

Because so much is provided and conventions are clear, you spend less time choosing tools and wiring them together, and more time building actual features. Django leans toward doing things "the Django way," which keeps large projects consistent and helps new developers find their footing. It loosely follows the [[MVC]] pattern (Django calls it model-template-view).

Think of Django like a fully furnished apartment. The kitchen, plumbing, and furniture are already installed — you just move in and start living. Compare that to an empty shell where you'd buy and install everything yourself; Django saves you that setup work.

> [!tip] Why it matters
> - It lets you build secure, complex web apps quickly, which is why it's extremely popular.
> - The free admin panel alone saves enormous time for content-heavy sites.
> - Built-in protections against common attacks make it a sensible default for security-conscious teams.

## Example
You define a data model in a few lines and Django automatically gives you database tables and an admin screen to manage them:

```python
from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    published = models.DateTimeField(auto_now_add=True)
```

Register it, and editors can create and edit articles through the auto-generated admin — no extra code.

> [!warning] Common pitfalls
> - It can feel heavy or "magical" for tiny projects — a lighter tool like [[Flask]] may fit a small API better.
> - Fighting "the Django way" instead of following its conventions leads to frustration and messy code.
> - Beginners sometimes lean on the admin panel as a real user interface; it's meant for internal staff.
> - The [[ORM]] makes database queries easy to write but also easy to write inefficiently.

## Review
What does Django's "batteries included" philosophy mean?::It ships with most parts you'd otherwise bolt on yourself — an ORM, authentication, form handling, security protections, and a ready-made admin interface. #flashcard
Which architectural pattern does Django loosely follow, and what does it call it?::It loosely follows MVC, which Django calls model-template-view (MTV). #flashcard
Why is Django's auto-generated admin panel valuable, and what is it NOT meant for?::It saves enormous time for content-heavy sites by giving editors a ready interface; it is meant for internal staff, not as a real end-user UI. #flashcard

> [!info]- Learn more
> - [Django documentation (official)](https://docs.djangoproject.com/en/6.0/)
> - [Django introduction (MDN)](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Server-side/Django/Introduction)

## Related concepts
- [[Python]] — A readable, beginner-friendly language used for web, data, AI, scripting, and automation.
- [[ORM]] — A layer that lets you work with a database using your language's objects instead of raw SQL.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[MVC]] — A way to split an app into data (model), display (view), and logic that connects them (controller).

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*