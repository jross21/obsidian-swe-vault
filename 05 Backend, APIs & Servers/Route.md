---
title: "Route"
aliases: []
tags: ["backend/more-concepts", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "More concepts"
status: new
level: intermediate
---

# Route

> [!abstract] In a nutshell
> A rule that maps an incoming web address to the specific piece of code that should handle it.

## What it is
A route connects a URL pattern to a handler — the chunk of code that does the work for that address. When a request arrives, the server looks at the path (like `/users/42` or `/about`) and checks its list of routes to find the one that matches, then runs the matching handler.

Routes can be exact, like `/about`, or contain placeholders, like `/users/:id`, where `:id` stands for any user number. This lets one route serve many similar pages without writing a separate rule for each.

Think of routing like a switchboard operator in an old telephone exchange. A call comes in asking for a certain extension (the URL). The operator looks at the board, finds the matching plug (the route), and connects the caller to the right department (the handler). If no plug matches, the caller gets a "wrong number" — on the web, that's the famous 404.

> [!tip] Why it matters
> - Routing is how a web app decides what to show or do for each address.
> - Clean routes make an app's structure easy to understand at a glance.
> - Placeholder routes let you handle endless variations (every user, every product) with one rule.
> - When a route is missing or misordered, you get 404s or the wrong page loads.

## Example
```javascript
// Express.js routes: pattern -> handler
app.get('/about', (req, res) => {
  res.send('About page');
});

app.get('/users/:id', (req, res) => {
  res.send('Profile for user ' + req.params.id);
});
```
The first route matches one exact path; the second matches any user id and reads it from the URL.

## Diagram
```mermaid
flowchart TD
  R[Request for /users/42] --> M{Match a route?}
  M -->|/about| A[About handler]
  M -->|/users/:id| U[User profile handler]
  M -->|no match| E[404 Not Found]
```

> [!warning] Common pitfalls
> - Ordering routes wrong, so a broad pattern catches requests meant for a specific one.
> - Forgetting a route, which sends users to a 404 page.
> - Mixing up the route path with the actual file or function name.
> - Not handling unknown routes gracefully with a clear "not found" page.

## Review
What does a route do?::It maps a URL pattern to the handler code that should respond to it. #flashcard
What is a placeholder in a route like /users/:id?::A wildcard that matches any value in that spot, so one route can serve many similar URLs. #flashcard
What happens when no route matches a request?::The server returns a 404 Not Found response. #flashcard

## Related concepts
- [[Endpoint]] — the addressable target a route exposes
- [[Request]] — what arrives and gets matched against routes
- [[API]] — often organized as a collection of routes
- URL — the address a route pattern matches against
- Controller — where route handler logic often lives

> [!info]- Learn more
> - [Routing to controller actions in ASP.NET Core - Microsoft Learn](https://learn.microsoft.com/en-us/aspnet/core/mvc/controllers/routing)
> - [Mastering URL Routing in a Lightweight Python Web Framework - DEV Community](https://dev.to/hexshift/mastering-url-routing-in-a-lightweight-python-web-framework-2i99)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
