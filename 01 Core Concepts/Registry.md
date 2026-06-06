---
title: "Registry"
aliases: []
tags: ["core-concepts/more-concepts", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "More concepts"
status: new
level: intermediate
---

# Registry

> [!abstract] In a nutshell
> A registry is a central, searchable database where reusable software packages are published, stored, and downloaded from by name and version.

## What it is
A registry is the shared warehouse of the software world. When developers write a useful library, they "publish" it to a registry. When other developers want to use it, their [[Package manager]] looks it up in the registry by name and version, downloads it, and adds it to their project. The registry stores both the package's files and metadata about it.

The most famous example is the [[npm]] registry, the world's largest software registry, holding over three million JavaScript packages. Each language ecosystem has its own: PyPI for Python, Maven Central for Java, Docker Hub for container images, and so on. Most are public, but companies also run private registries for their internal code.

Think of a registry like a giant public library combined with a catalog. Every book (package) has a unique title and edition number (name and version). You ask the librarian (your package manager) for a specific edition, and it fetches the exact copy. Anyone can also donate a new book for others to borrow.

> [!tip] Why it matters
> - **Code reuse** — you grab battle-tested libraries instead of reinventing them, which is the foundation of fast modern development.
> - **Versioning** — registries store many versions of each package so projects can request exactly the one they need.
> - **Distribution** — publishing once makes your code instantly available to the whole world.

## Example
```bash
# Your package manager talks to a registry behind the scenes:
npm install lodash      # fetches the 'lodash' package from the npm registry
pip install requests    # fetches 'requests' from the PyPI registry
```
You never visit the registry by hand; the tool resolves the name and version, downloads the files, and installs them.

## Diagram
```mermaid
sequenceDiagram
    participant Dev as Developer
    participant PM as Package manager
    participant Reg as Registry
    Dev->>PM: install lodash
    PM->>Reg: request lodash, latest version
    Reg-->>PM: package files plus metadata
    PM-->>Dev: installed into project
```

> [!warning] Common pitfalls
> - Trusting any package blindly — malicious or abandoned packages do get published, so check popularity and maintenance.
> - Confusing a registry (the central store) with a [[Repository]] (a single project's code home) or the Windows Registry (an unrelated OS settings database).
> - Forgetting that public registries can have outages or remove packages, which can break builds.
> - Not realizing private registries exist for sharing code securely within a company.

## Review
What is a software registry?::A central, searchable database where reusable packages are published, stored, and downloaded by name and version. #flashcard
Name a well-known registry and its ecosystem.::The npm registry for JavaScript packages (others include PyPI for Python and Docker Hub for containers). #flashcard
How does a package manager use a registry?::It looks up a package by name and version in the registry, then downloads and installs it into your project. #flashcard

## Related concepts
- [[Package manager]] — the tool that fetches packages from a registry
- [[npm]] — the largest registry, for JavaScript
- Dependencies — the packages a registry stores and serves
- [[Repository]] — a single project's code store, not to be confused with a registry
- [[Library]] — the reusable code that gets published to registries

> [!info]- Learn more
> - [Registry | npm Docs](https://docs.npmjs.com/cli/v11/using-npm/registry/)
> - [About the public npm registry | npm Docs](https://docs.npmjs.com/about-the-public-npm-registry/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
