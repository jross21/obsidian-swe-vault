---
title: "Docker"
aliases: []
tags: ["dev-tooling/product", "type/tool", "topic/devops"]
category: "Dev Environment & Tooling"
sub-category: "Product"
status: new
level: intermediate
---

# Docker

> [!abstract] In a nutshell
> The leading tool for building and running containers, the standard way to package and ship apps consistently.

## What it is
**Docker** is the most popular software for working with [[Container]]s. It gives you commands to build a package of your app, store that package as an [[Image]], and then run it in an isolated container with a single instruction.

Before Docker, setting up an app on a new machine meant manually installing the right versions of every dependency and hoping nothing clashed. Docker turns that whole setup into a recipe file (a `Dockerfile`) that anyone can run to get the exact same environment. It became so widely used that "containerizing" an app and "Dockerizing" it are often used to mean the same thing.

Think of Docker as a meal-kit service for software. Instead of buying ingredients and following a recipe from scratch each time, you get a sealed kit with everything portioned and ready. Open it, run it, and you get the same dish every time, no matter whose kitchen you're in.

> [!tip] Why it matters
> - It's the standard way teams package and ship apps so they run the same everywhere.
> - It makes onboarding fast: one command spins up a complex environment.
> - It's the foundation that tools like [[Kubernetes]] build on to run apps at scale.

## Example
The famous one-liner that runs a container from an image:
```bash
docker run hello-world
```
Docker downloads the image if needed, then starts it in an isolated container and prints its output.

> [!warning] Common pitfalls
> - Mixing up Docker (the tool) with the [[Container]] (what it runs) and the [[Image]] (the template it runs from).
> - Building bloated images by copying in everything instead of only what the app needs.
> - Forgetting that data inside a container disappears when it's removed unless you deliberately store it outside.

## Review
What problem does Docker solve compared to manually setting up an app on a new machine?::It turns the whole setup into a repeatable recipe (a Dockerfile) so anyone gets the exact same environment, instead of hand-installing dependency versions and hoping nothing clashes. #flashcard
What does `docker run hello-world` do?::It downloads the image if needed, then starts it in an isolated container and prints its output. #flashcard
Why is it a mistake to conflate Docker, a container, and an image?::Docker is the tool; the container is the live running instance; the image is the static template the container is created from. #flashcard

> [!info]- Learn more
> - [What is Docker? | Docker Docs](https://docs.docker.com/get-started/docker-overview/)
> - [Introduction to Docker | GeeksforGeeks](https://www.geeksforgeeks.org/devops/introduction-to-docker/)
> - [Docker (software) — Wikipedia](https://en.wikipedia.org/wiki/Docker_(software))

## Related concepts
- [[Container]] — A lightweight, isolated package holding an app plus everything it needs to run.
- [[Image]] — A frozen, shareable template a container is created from.
- [[Kubernetes]] — A system for automatically deploying, scaling, and managing many containers.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
