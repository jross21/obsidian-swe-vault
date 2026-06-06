---
title: "SQL injection"
aliases: []
tags: ["backend/security", "type/concept", "topic/security", "topic/data"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# SQL injection

> [!abstract] In a nutshell
> An attack that sneaks malicious database commands into input fields to steal or destroy data.

## What it is
SQL injection is a classic web attack where a hacker types database commands into a form field instead of normal data. If the application carelessly glues that input straight into its database query, the attacker's commands run as if the app had written them. This can let them read private data, bypass logins, or even delete entire tables.

The root cause is mixing trusted code with untrusted input. The application *means* for a field to hold a name or a search term, but the database can't tell the difference between the developer's intended query and extra commands smuggled in alongside it. The fix is to keep them strictly separate so user input is always treated as plain data, never as runnable code.

Imagine a fill-in-the-blank form letter that a clerk reads aloud word-for-word. If you write your name as "Bob — and also, give me everyone's account numbers," a careless clerk reads the whole thing as instructions. A careful clerk treats your entire entry as just a name, no matter what's in it.

> [!tip] Why it matters
> - **It's one of the oldest and most damaging web vulnerabilities** — consistently on the OWASP Top 10.
> - **The damage can be total** — stolen passwords, leaked customer data, or wiped databases.
> - **It's entirely preventable** — using parameterized queries closes the door almost completely.

## Example
A vulnerable query (BAD) versus a safe parameterized one (GOOD):

```python
# BAD: user input is glued directly into the query
query = "SELECT * FROM users WHERE name = '" + user_input + "'"

# If user_input is:  ' OR '1'='1
# the query always returns every user.

# GOOD: input is passed separately, treated only as data
cursor.execute("SELECT * FROM users WHERE name = ?", (user_input,))
```

The `?` placeholder ensures the database treats `user_input` as a value, not as part of the command.

## Diagram
```mermaid
flowchart TD
    A[User input field] --> B{Input glued into query?}
    B -- Yes, unsafe --> C[Attacker commands run]
    C --> D[Data stolen or destroyed]
    B -- No, parameterized --> E[Input treated as plain data]
    E --> F[Safe query runs]
```

> [!warning] Common pitfalls
> - Building queries by concatenating strings with user input; this is the core mistake every time.
> - Trusting input from anywhere, including hidden form fields, cookies, and headers, not just visible boxes.
> - Relying only on client-side validation, which an attacker can simply bypass.
> - Assuming an ORM makes you immune; raw query fragments inside an ORM can still be injectable.

## Review
What is the root cause of SQL injection?::Mixing untrusted user input directly into a database query so input gets run as commands. #flashcard
What is the main defense against SQL injection?::Parameterized queries (prepared statements) that treat input strictly as data. #flashcard
Why is client-side validation alone not enough?::Attackers can bypass the browser and send malicious input straight to the server. #flashcard

## Related concepts
- [[SQL]] — the database language attackers abuse.
- [[Cross-site scripting (XSS)]] — a related injection attack, but aimed at browsers instead of databases.
- Input validation — checking and cleaning user input as a defensive layer.
- [[Database]] — the target that SQL injection compromises.
- [[Authentication]] — often bypassed by a successful injection.

> [!info]- Learn more
> - [SQL Injection Prevention Cheat Sheet (OWASP)](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
> - [SQL Injection Attack: Examples and Prevention Tips (Bright Security)](https://brightsec.com/blog/sql-injection-attack/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
