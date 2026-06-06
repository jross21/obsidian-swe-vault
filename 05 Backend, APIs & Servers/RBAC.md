---
title: "RBAC"
aliases: []
tags: ["backend/security", "type/concept", "topic/security"]
category: "Backend, APIs & Servers"
sub-category: "Security"
status: new
level: intermediate
---

# RBAC

> [!abstract] In a nutshell
> Role-Based Access Control: granting permissions to roles, then assigning roles to users.

## What it is
RBAC, short for Role-Based Access Control, is a way to decide who is allowed to do what in a system. Instead of giving every individual person their own custom list of permissions, you create a handful of *roles*, attach permissions to each role, and then assign people to roles. A person inherits whatever the role allows.

So you might have an "Editor" role that can create and update articles, and a "Viewer" role that can only read them. When a new editor joins, you simply give them the Editor role; you don't hand-pick dozens of individual permissions. When they leave or change jobs, you swap their role, and all their access changes at once.

Think of it like keycards in an office building. The building doesn't program a unique door list for every employee. It defines roles such as "Engineer" or "Facilities" and decides which doors each role opens. HR just hands you the card for your role, and the right doors unlock. RBAC is that idea applied to software permissions.

> [!tip] Why it matters
> - It scales: managing ten roles is far easier than managing ten thousand individual permission sets.
> - It reduces mistakes: permissions are defined once per role, not re-typed for each person.
> - It enforces least privilege: a sales rep can see customer accounts but can't touch firewall settings.
> - It simplifies audits and offboarding: change or remove a role and access updates instantly.

## Example
A simplified RBAC check in code:

```python
roles = {
    "editor": {"read_article", "write_article"},
    "viewer": {"read_article"},
}
user_role = "viewer"

def can(action):
    return action in roles[user_role]

can("read_article")   # True
can("write_article")  # False  -> viewers can't edit
```

The permission lives on the *role*, and the user simply points at a role.

## Diagram
```mermaid
flowchart LR
    U1[User: Alice] --> R1[Role: Editor]
    U2[User: Bob] --> R2[Role: Viewer]
    U3[User: Carol] --> R1
    R1 --> P1[Permission: read]
    R1 --> P2[Permission: write]
    R2 --> P1
```

> [!warning] Common pitfalls
> - "Role explosion": creating a separate role for every tiny variation defeats the purpose; keep roles broad and reusable.
> - Giving roles more permission than needed violates least privilege and widens the blast radius if an account is compromised.
> - RBAC handles *what* a verified user can do, not *whether* they are who they claim; pair it with [[Authentication]].
> - Forgetting to remove a leaver's role leaves orphaned access; tie role changes to your offboarding process.

## Review
In RBAC, what do you assign permissions to?::To roles, and then you assign roles to users. #flashcard
What problem does RBAC solve compared with per-user permissions?::It avoids managing permissions individually, making access scalable and less error-prone. #flashcard
What is the difference between authentication and RBAC?::Authentication proves who you are; RBAC (authorization) decides what you're allowed to do. #flashcard

## Related concepts
- [[Authentication]] — proving identity, the step before RBAC's authorization
- [[Authorization]] — the broader idea of deciding what's allowed
- [[Principle of least privilege]] — giving only the access actually needed
- [[OAuth]] — often carries roles or scopes used for authorization
- [[mTLS]] — proves identity for services; RBAC then decides their permissions

> [!info]- Learn more
> - [What Is Role-Based Access Control (RBAC)? — IBM](https://www.ibm.com/think/topics/rbac)
> - [Role-based access control — Wikipedia](https://en.wikipedia.org/wiki/Role-based_access_control)
> - [Role-Based Access Control — Auth0 Docs](https://auth0.com/docs/manage-users/access-control/rbac)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
