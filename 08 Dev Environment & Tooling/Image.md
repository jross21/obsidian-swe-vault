---
title: "Image (container)"
aliases: ["container", "Image (container)"]
tags: ["dev-tooling/concept", "type/tool", "topic/devops"]
category: "Dev Environment & Tooling"
sub-category: "Concept"
status: new
level: intermediate
---

# Image

> [!abstract] In a nutshell
> A frozen, shareable template that a container is created from.

## What it is
A container **image** is a read-only snapshot of an app and everything it needs to run, packaged as a single file you can store and share. It's the blueprint; a [[Container]] is a live, running copy made from that blueprint.

Because an image is frozen and never changes once built, anyone who runs it gets the exact same starting point. You build the image once — bundling the code, libraries, and settings — then ship that one artifact, and it produces identical containers wherever it runs. This is why people say "build once, run anywhere."

Think of an image like a cookie cutter and the containers like the cookies. The cutter is fixed and defines the shape; you can stamp out as many identical cookies as you want from it. Update the cutter (build a new image) and every future cookie reflects the change.

> [!tip] Why it matters
> - It's the unit you actually ship and version: tag it, store it, roll back to it.
> - "Build once, run anywhere" — the same image runs the same on every machine.
> - It's produced by your [[Build process]], turning source code into a deployable artifact.

## Example
Building an image and tagging it with [[Docker]]:
```bash
docker build -t my-app:1.0 .
```
This packages your project into an image named `my-app` version `1.0`, ready to run as a container or push to a registry for others to use.

## Diagram
```mermaid
flowchart LR
    Src[Source code plus deps] -->|docker build| Image[Image my-app 1.0]
    Image -->|push| Registry[Registry]
    Registry -->|pull| Image2[Same image elsewhere]
    Image2 -->|docker run| Container[Running container]
```

> [!warning] Common pitfalls
> - Mixing up image and [[Container]]: the image is the static template; the container is a running instance of it.
> - Not tagging image versions, so you can't tell which one is deployed or roll back cleanly.
> - Forgetting that images are layered — small changes can rebuild large layers and bloat the result if you're not careful.

## Review
What is the relationship between an image and a container?::An image is the read-only, frozen template (the blueprint); a container is a live, running copy created from that image. #flashcard
Why does an image being frozen enable "build once, run anywhere"?::Because it never changes after it's built, anyone who runs it gets the exact same starting point, producing identical containers on every machine. #flashcard
What does `docker build -t my-app:1.0 .` produce?::An image named `my-app` tagged version `1.0`, ready to run as a container or push to a registry. #flashcard

> [!info]- Learn more
> - [Docker Image vs Container | AWS](https://aws.amazon.com/compare/the-difference-between-docker-images-and-containers/)
> - [What is a Docker image? | TechTarget](https://www.techtarget.com/searchitoperations/definition/Docker-image)

## Related concepts
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.
- [[Docker]] — The leading tool for building and running containers.
- [[Build process]] — The steps that turn source code into a runnable/deployable product (compile, bundle, test, package).

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
