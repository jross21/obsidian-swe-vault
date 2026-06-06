---
title: "Build process"
aliases: ["Build"]
tags: ["runtimes-build/concept", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Concept"
status: new
level: advanced
---

# Build process

> [!abstract] In a nutshell
> The steps that turn source code into a runnable, deployable product.

## What it is
The build process is the sequence of steps that transforms the code you write into a finished product that can actually run or be shipped. Depending on the project, those steps include compiling code, bundling files together, running tests, and packaging everything into a deliverable.

Source code on its own usually isn't ready to run. It may need to be translated by a [[Compiler]] or [[Transpiler]], stitched together by a [[Bundler]], checked by tests, and wrapped into a single output file. The build process is the recipe that runs all of these steps in the right order, the same way every time.

It's like turning raw ingredients into a packaged frozen meal. You don't hand the customer flour, raw chicken, and a stove — you cook it, portion it, seal it in a box, and label it. The build process is that assembly line for your software.

> [!tip] Why it matters
> - Automating the build prevents "works on my machine" problems — everyone produces the same output from the same code.
> - It catches errors early by running compilation and tests before anything ships.
> - It's the backbone of [[CI]] pipelines, which build and verify code automatically every time it changes.

## Example
In a typical JavaScript project, a single command kicks off the whole process — compiling, bundling, and optimizing:

```bash
npm run build
# transpiles, bundles, minifies → produces a ready-to-deploy dist/ folder
```

That one command stands in for many manual steps, and runs identically on any machine.

## Diagram
```mermaid
flowchart LR
    Src[Source code]
    Compile[Compile or transpile]
    Bundle[Bundle files]
    Test[Run tests]
    Package[Package and minify]
    Deploy[Deployable output]
    Src --> Compile --> Bundle --> Test --> Package --> Deploy
```

> [!warning] Common pitfalls
> - Confusing the build (preparing the app) with running the app — they are separate stages.
> - Relying on manual, undocumented build steps, which leads to inconsistent results across machines.
> - Skipping tests in the build to save time, only to ship broken code.
> - Assuming every language needs a build step — some interpreted languages run source directly, though they still benefit from tests and packaging.

## Review
What is the build process and what kinds of steps does it include?::The repeatable sequence that turns source code into a runnable, deployable product, including compiling, bundling, running tests, and packaging. #flashcard
How does automating the build prevent "works on my machine" problems?::Everyone produces the same output from the same code by running identical steps in the same order every time. #flashcard
Why is the build process the backbone of CI pipelines?::CI uses it to automatically build and verify code (running compilation and tests) every time the code changes. #flashcard

> [!info]- Learn more
> - [Software build - Wikipedia](https://en.wikipedia.org/wiki/Software_build)
> - [What is a Build Pipeline? Stages, Tools, and How It Works - DeployHQ](https://www.deployhq.com/blog/what-is-a-build-pipeline)
> - [Introduction to the Build Lifecycle - Apache Maven](https://maven.apache.org/guides/introduction/introduction-to-the-lifecycle.html)

## Connections
prerequisite:: [[Compiler]], [[Bundler]], [[CI]]

## Related concepts
- [[Compiler]] — A tool that translates your entire source code into machine code (or another language) before it runs.
- [[Bundler]] — A tool that combines and optimizes your source files into a few files for delivery.
- [[CI]] — Continuous Integration (auto-test merged code) and Continuous Delivery/Deployment (auto-ship it).

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
