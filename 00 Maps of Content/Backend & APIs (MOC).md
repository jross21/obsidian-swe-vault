---
title: "Backend & APIs (MOC)"
tags: [moc]
category: "Backend, APIs & Servers"
---

# Backend & APIs

> Map of Content for the **Backend, APIs & Servers** category — 63 concepts.

Back to [[Home]] · Browse the others from there.

## Concept
- [[Client]] — Any program or device that requests services from a server.
- [[Endpoint]] — A specific URL/route in an API that performs an operation.
- [[Middleware]] — Code that sits between a request and response to handle cross-cutting tasks.
- [[Rate limiting]] — Capping how many requests a client can make in a time window.
- [[Server]] — A computer (or program) that provides data or services to other computers (clients) over a network.
- [[Webhook]] — An automatic HTTP callback a service sends to your app when an event happens.

## Architecture
- [[Client-server model]] — The pattern where clients request and servers respond.

## Protocol
- [[HTTP]] — The rules browsers and servers use to exchange web data; HTTPS is the encrypted, secure version.
- [[HTTP methods]] — Actions in HTTP: GET (read), POST (create), PUT/PATCH (update), DELETE (remove).
- [[Status code]] — A 3-digit number a server returns indicating the result (200 OK, 404 Not Found, 500 error).

## API style
- [[GraphQL]] — An API query language letting clients request exactly the data they need in one call.
- [[gRPC]] — A fast, contract-based way for services to call each other, using compact binary messages instead of text.
- [[REST API]] — A common style of web API using HTTP verbs and URLs to work with resources.

## Data format
- [[JSON]] — A lightweight, human-readable text format for structured data.

## Security
- [[Asymmetric encryption]] — Encryption with a public key to lock and a private key to unlock, solving the key-sharing problem.
- [[Authentication vs authorization]] — Authentication proves who you are; authorization decides what you're allowed to do.
- [[Content Security Policy]] — A browser security header that limits which scripts and resources a page may load, blocking many XSS attacks.
- [[CORS]] — Browser rules that decide whether a web page can call an API on a different domain.
- [[Cross-site scripting]] — An attack that injects malicious scripts into a web page so they run in other users' browsers.
- [[CSRF]] — An attack that tricks a logged-in user's browser into making an unwanted request to a site they trust.
- [[DDoS]] — A Distributed Denial of Service attack that floods a system with traffic from many machines to knock it offline.
- [[Digital certificate]] — A signed document that binds a public key to an identity, proving a website is who it claims to be.
- [[Firewall]] — A filter that allows or blocks network traffic based on rules, guarding a system's perimeter.
- [[JWT]] — A signed token carrying user identity/claims, used to keep someone logged in across requests.
- [[Man-in-the-middle attack]] — An attack where someone secretly intercepts and possibly alters traffic between two parties.
- [[mTLS]] — Mutual TLS: both client and server present certificates, so each proves its identity to the other.
- [[Multi-factor authentication]] — Requiring two or more kinds of proof (password plus a phone code, say) to verify identity.
- [[OAuth]] — A standard that lets you grant an app limited access without sharing your password.
- [[OWASP Top 10]] — A widely used list of the ten most critical web application security risks.
- [[Principle of least privilege]] — Giving each user or system only the minimum access it needs, and nothing more.
- [[Public key infrastructure]] — The system of certificate authorities and keys that lets us trust who we're talking to online.
- [[RBAC]] — Role-Based Access Control: granting permissions to roles, then assigning roles to users.
- [[Salting]] — Adding random data to a password before hashing it so identical passwords don't produce identical hashes.
- [[Session]] — A cookie is small data the browser stores; a session is server-side memory of a logged-in user.
- [[SQL injection]] — An attack that sneaks malicious database commands into input fields to steal or destroy data.
- [[Symmetric encryption]] — Encryption that uses the same secret key to both lock and unlock data; fast but key sharing is hard.
- [[TLS]] — The encryption that turns HTTP into HTTPS, scrambling data so it can't be read in transit.

## Framework
- [[Django]] — A full-featured Python web framework with batteries included (ORM, admin, auth).
- [[Flask]] — Lightweight Python web frameworks; FastAPI is modern and fast with built-in typing.
- [[Node.js (Express)]] — Express is a minimal web framework for building APIs and servers on Node.js.
- [[Ruby on Rails]] — An opinionated Ruby framework famous for rapid web development.
- [[Spring]] — The dominant Java framework for building enterprise backends and microservices.

## Pattern
- [[MVC]] — A way to split an app into data (model), display (view), and logic that connects them (controller).

## Tool
- [[ORM]] — A layer that lets you work with a database using your language's objects instead of raw SQL.

## Infrastructure
- [[Load balancer]] — A system that spreads incoming traffic across multiple servers.

## Networking
- [[DNS]] — The internet's phone book: it translates human-friendly domain names into numeric IP addresses.
- [[IP address]] — A numeric label that identifies a device on a network, like a postal address for computers.
- [[Latency]] — The delay between asking for something over a network and starting to get a response.
- [[Long polling]] — A trick for near-real-time updates where the client holds a request open until the server has data.
- [[NAT]] — Network Address Translation: lets many devices share one public IP address by rewriting addresses.
- [[OSI model]] — A 7-layer reference model describing how network communication is organized, from cables to applications.
- [[Packet]] — A small chunk of data with addressing info that networks route from sender to receiver.
- [[Port]] — A numbered channel on a computer that lets it run many network services at once (e.g.
- [[Reverse proxy]] — A server that sits in front of other servers, forwarding client requests and adding caching, security, or routing.
- [[Server-sent events]] — A simple one-way stream that lets a server push updates to the browser over a single HTTP connection.
- [[Socket]] — An endpoint for sending and receiving data over a network, identified by an IP address and port.
- [[Subnet]] — A logical subdivision of an IP network that groups related devices together.
- [[TCP]] — The core set of rules computers use to break data into packets and deliver them reliably across the internet.
- [[UDP]] — A fast, no-guarantees way to send data packets, used when speed matters more than perfect delivery.
- [[VPN]] — A Virtual Private Network: an encrypted tunnel that makes your traffic appear to come from elsewhere.
- [[WebSocket]] — A persistent two-way connection between browser and server for real-time updates like chat or live scores.

## More concepts
- [[Request]]
- [[Route]]

