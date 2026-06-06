---
title: "Spring (Boot)"
aliases: ["Boot", "Spring (Boot)"]
tags: ["backend/framework", "type/concept"]
category: "Backend, APIs & Servers"
sub-category: "Framework"
status: new
level: intermediate
---

# Spring

> [!abstract] In a nutshell
> The dominant Java framework for building enterprise backends and microservices.

## What it is
Spring is the most widely used framework for building the server side of applications in [[Java]]. It's a big, comprehensive toolkit that handles the heavy lifting of large systems — connecting to databases, securing endpoints, managing how objects are wired together, and exposing web [[API|APIs]]. Spring Boot is the modern, popular flavor that bundles sensible defaults so you can get a working server running with very little setup.

A signature idea in Spring is *dependency injection*: instead of each part of your code creating the things it needs, the framework supplies them for you. This keeps components loosely connected and easier to test and swap. Like other big frameworks, Spring runs your code within its own structure rather than the other way around.

Think of Spring as the full operations team behind a large hotel chain. You write the rules for how a single hotel runs, and the team handles staffing, supplies, security, and coordination across hundreds of locations. It's built for scale, not for a tiny corner café.

> [!tip] Why it matters
> - It's the industry standard for large Java systems, so it shows up constantly in enterprise jobs.
> - Spring Boot makes it fast to stand up production-ready services, including [[Microservices]].
> - Its maturity means strong tooling, deep documentation, and a vast community for support.

## Example
A minimal Spring Boot REST endpoint defined with annotations:

```java
@RestController
public class HelloController {
    @GetMapping("/hello")
    public String hello() {
        return "Hi from Spring!";
    }
}
```

Spring Boot wires up the web server automatically, so visiting `/hello` returns the text.

> [!warning] Common pitfalls
> - It's heavyweight for small projects; the setup and concepts can overwhelm beginners.
> - "Magic" annotations and auto-configuration are convenient but confusing when something goes wrong and you don't know what's happening under the hood.
> - Misunderstanding dependency injection leads to fighting the framework instead of using it.
> - Treating Spring as one thing — it's actually a large family of projects (Spring Boot, Spring Security, Spring Data, and more).

## Review
What is dependency injection in Spring?::Instead of each part of your code creating the things it needs, the framework supplies them, keeping components loosely connected and easier to test and swap. #flashcard
What does Spring Boot add on top of Spring?::Sensible defaults and auto-configuration that bundle setup so you can get a production-ready server running with very little configuration. #flashcard
Why is it wrong to treat Spring as one single thing?::It's a large family of projects — Spring Boot, Spring Security, Spring Data, and more — not a single library. #flashcard

> [!info]- Learn more
> - [Spring Beans and Dependency Injection (Spring Boot docs)](https://docs.spring.io/spring-boot/reference/using/spring-beans-and-dependency-injection.html)
> - [Dependency Injection (Spring Framework docs)](https://docs.spring.io/spring-framework/reference/core/beans/dependencies/factory-collaborators.html)

## Related concepts
- [[Java]] — A mature, statically typed language that runs on the JVM, big in enterprise and Android.
- [[Backend]] — The server-side part users don't see: logic, databases, and APIs.
- [[Microservices]] — An app split into many small, independent services that talk over a network.

---
*Part of [[Backend & APIs (MOC)|Backend & APIs]]*