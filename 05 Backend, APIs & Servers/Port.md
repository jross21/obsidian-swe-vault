---
title: "Port"
aliases: []
tags: ["backend/networking", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Networking"
status: new
level: beginner
---

# Port

> [!abstract] In a nutshell
> A numbered channel on a computer that lets it run many network services at once (e.g. port 443 for HTTPS).

## What it is
A port is a number that lets a single computer handle many different network conversations at the same time. The computer's [[IP address]] gets data to the right machine; the port number gets it to the right program on that machine. Together, an IP address plus a port is called a socket, and it uniquely identifies one end of a connection.

Think of a large office building. The street address (the IP address) gets the mail to the building. The apartment or suite number (the port) gets it to the right office inside. Many tenants share one address, but each has their own number so deliveries don't get mixed up.

Some port numbers are standardized so software knows where to look: port 80 for plain web traffic (HTTP), port 443 for secure web traffic (HTTPS), port 22 for SSH, port 53 for DNS. You can also use custom ports, which is why you sometimes see addresses like `localhost:3000` during development.

> [!tip] Why it matters
> - Lets one server run a website, a database, and an email service simultaneously without collisions.
> - Knowing common ports (80, 443, 22) speeds up configuring and debugging services.
> - Firewalls allow or block traffic by port, so ports are central to network security.
> - Local development tools run on ports like 3000 or 8080, which you'll see constantly.

## Example
Running a development server prints the port it is listening on:
```bash
$ npm run dev
  Local:   http://localhost:3000
```
Here `3000` is the port; your browser connects to that specific channel on your own machine.

## Diagram
```mermaid
flowchart TD
    IP[Server at 93.184.216.34] --> P443[Port 443 - HTTPS site]
    IP --> P22[Port 22 - SSH access]
    IP --> P5432[Port 5432 - Database]
```

> [!warning] Common pitfalls
> - Forgetting a service is on a non-default port, so connections silently fail.
> - Trying to start two programs on the same port, causing an "address already in use" error.
> - Confusing the port with the IP address; the IP finds the machine, the port finds the program.
> - Leaving unnecessary ports open, which widens the attack surface for security threats.

## Review
What does a port number identify?::The specific program or service on a machine that should receive the data. #flashcard
What is an IP address plus a port called?::A socket. #flashcard
Which ports are standard for HTTP and HTTPS?::Port 80 for HTTP and port 443 for HTTPS. #flashcard

## Related concepts
- [[IP address]] — finds the machine; the port finds the service on it
- [[TCP/IP]] — the protocols that use ports to direct connections
- [[UDP]] — also targets a port when sending packets
- [[HTTP]] — typically served on port 80 (or 443 for HTTPS)
- [[DNS]] — usually runs on port 53

> [!info]- Learn more
> - [HTTP 80 vs HTTPS 443 - CBT Nuggets](https://www.cbtnuggets.com/blog/technology/networking/http-80-vs-https-443)
> - [Port 80 (HTTP) vs Port 443 (HTTPS): Key Differences Explained - SSL Dragon](https://www.ssldragon.com/blog/port-80-vs-port-443/)

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*
