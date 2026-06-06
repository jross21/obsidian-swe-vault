---
title: "Reverse proxy"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: intermediate
---

# Reverse proxy

> [!abstract] In a nutshell
> A server that sits in front of other servers, forwarding client requests and adding caching, security, or routing.

## What it is
A reverse proxy is a server that takes requests from the outside world and passes them along to one or more "real" servers hidden behind it. The visitor only ever talks to the reverse proxy; it never knows which machine actually did the work. The proxy then collects the answer and hands it back, as if it had produced the response itself.

Because everything flows through this one front door, the reverse proxy is a great place to add extra jobs: spreading traffic across several servers, caching popular responses so they don't have to be recomputed, handling encryption, or blocking bad requests before they reach anything important.

Think of it like the receptionist at a big office building. You don't walk straight to the person you need; you tell the receptionist, and they route you to the right office. They can also turn away suspicious visitors, hold a stack of common answers at the desk, and make sure no single office gets overwhelmed.

> [!tip] Why it matters
> - **Load balancing** — share incoming traffic across many backend servers so none gets overloaded.
> - **Caching** — store frequent responses at the front door for faster replies and less backend work.
> - **Security** — hide internal servers, terminate HTTPS, and filter malicious traffic in one place.
> - **Flexibility** — route different URLs to different services without exposing that complexity to users.

## Example
A typical Nginx reverse proxy config forwarding requests to an app running on port 3000:

```nginx
server {
    listen 80;
    server_name example.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
    }
}
```

Visitors hit `example.com` on port 80, but Nginx quietly forwards the request to the app on port 3000 and returns its response.

## Diagram
```mermaid
flowchart LR
    A[Client] --> B[Reverse proxy]
    B --> C[App server 1]
    B --> D[App server 2]
    B --> E[App server 3]
    C --> B
    D --> B
    E --> B
    B --> A
```

> [!warning] Common pitfalls
> - Confusing a reverse proxy with a forward proxy: a forward proxy sits in front of clients to reach the internet, while a reverse proxy sits in front of servers.
> - Forgetting to forward the original client's IP or `Host` header, so the backend sees the proxy instead of the real visitor.
> - Caching responses that should be personal or private, leaking one user's data to another.
> - Treating it as only a load balancer; it does that, but also caching, TLS, and routing.

## Review
What does a reverse proxy hide from the client?::The real backend servers behind it; the client only talks to the proxy. #flashcard
Name two extra jobs a reverse proxy commonly handles besides forwarding.::Caching and load balancing (also TLS termination and security filtering). #flashcard
How does a reverse proxy differ from a forward proxy?::A reverse proxy sits in front of servers; a forward proxy sits in front of clients. #flashcard

## Connections
prerequisite:: [[Latency]]

## Related concepts
- [[Load balancer]] — a common job a reverse proxy performs, spreading traffic across servers.
- [[Caching]] — storing responses so they can be served fast without recomputing.
- Nginx — a popular web server often configured as a reverse proxy.
- [[API gateway]] — a specialized reverse proxy for managing API traffic.
- [[Latency]] — caching at the proxy can reduce the delay users experience.

> [!info]- Learn more
> - [Understanding Nginx HTTP Proxying, Load Balancing, Buffering, and Caching (DigitalOcean)](https://www.digitalocean.com/community/tutorials/understanding-nginx-http-proxying-load-balancing-buffering-and-caching)
> - [What Is a Reverse Proxy? (F5/NGINX)](https://www.nginx.com/resources/glossary/reverse-proxy-vs-load-balancer/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
