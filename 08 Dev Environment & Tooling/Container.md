---
title: "Container"
aliases: []
tags: ["dev-tooling/tool", "type/tool", "topic/devops"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# Container

> [!abstract] In a nutshell
> A lightweight, isolated package that holds an app along with everything it needs to run, so it behaves the same on any machine.

## What it is
A **container** bundles your application together with all its supporting pieces — the right libraries, settings, and system tools — into one self-contained unit. When you run that unit, the app inside has its own little world and doesn't depend on whatever happens to be installed on the host computer.

This solves the classic headache where code runs fine on a developer's laptop but breaks on the server because something was a slightly different version. Because the container carries its dependencies with it, it runs the same everywhere: your machine, a teammate's machine, or production.

Think of a shipping container. It doesn't matter whether it's loaded onto a truck, a train, or a ship — the contents stay packed exactly the same way and arrive intact. A software container does the same for an app: pack it once, and it runs identically wherever you ship it.

> [!tip] Why it matters
> - Solves the "works on my machine" problem by making environments consistent.
> - Starts up fast and uses fewer resources than a full [[Virtual machine]].
> - Makes it easy to run many isolated apps side by side on the same server.

## Example
Running a container with [[Docker]]:
```bash
docker run -d -p 8080:80 nginx
```
This downloads a self-contained nginx web server and runs it in isolation — no manual install of nginx on your machine required.

## Diagram
```mermaid
flowchart LR
    Image[Image template] -->|docker run| C1[Container 1]
    Image -->|docker run| C2[Container 2]
    Image -->|docker run| C3[Container 3]
    C1 --> Host[Shared host OS kernel]
    C2 --> Host
    C3 --> Host
```

> [!warning] Common pitfalls
> - Confusing a container with an [[Image]]: the image is the frozen template, the container is a running instance of it.
> - Assuming a container is a full [[Virtual machine]] — containers share the host's operating system and are much lighter.
> - Storing important data inside a container that gets thrown away; containers are meant to be disposable, so data should live outside them.

## Review
How does a container solve the "works on my machine" problem?::It bundles the app with all its dependencies into one self-contained unit, so it runs identically on any machine regardless of what is installed on the host. #flashcard
What is the difference between a container and an image?::An image is the frozen template; a container is a running instance of that image. #flashcard
Why are containers lighter than virtual machines?::Containers share the host's operating system kernel rather than emulating a whole computer, so they start fast and use fewer resources. #flashcard

> [!info]- Learn more
> - [What is a container? — Docker Docs](https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/)
> - [Docker (software) — Wikipedia](https://en.wikipedia.org/wiki/Docker_(software))
> - [Introduction to Docker — GeeksforGeeks](https://www.geeksforgeeks.org/devops/introduction-to-docker/)

## Connections
contrast:: [[Virtual machine]]

## Related concepts
- [[Docker]] — The leading tool for building and running containers.
- [[Kubernetes]] — A system for automatically deploying, scaling, and managing many containers.
- [[Virtual machine]] — A software layer that emulates a computer, letting code run in a controlled, portable way.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
