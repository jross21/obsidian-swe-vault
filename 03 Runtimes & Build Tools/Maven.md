---
title: "Maven / Gradle"
aliases: ["Gradle", "Maven / Gradle"]
tags: ["runtimes-build/build-tool", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Build tool"
status: new
level: intermediate
---

# Maven

> [!abstract] In a nutshell
> Build and dependency tools for the Java/JVM world.

## What it is
Maven and Gradle are the two main "build tools" used by [[Java]] and other [[JVM]]-based projects. A build tool is a program that takes your raw source code plus a recipe of instructions and turns it into a finished, runnable product. It handles compiling your code, running your tests, fetching outside libraries you depend on, and packaging everything into a single deliverable file.

The biggest job they quietly handle is managing dependencies. Real projects rely on dozens of external libraries, and each of those relies on others. Maven and Gradle read a list of what you need, download all of it (and everything it needs) automatically, and make sure the versions fit together.

Think of it like a recipe card plus a grocery-delivery service for cooking a big meal. You write down "I need flour, eggs, and this specific brand of chocolate," and the tool goes out, gathers every ingredient, and follows your steps to produce the finished cake — without you driving to the store for each item.

> [!tip] Why it matters
> - Automates the tedious, error-prone steps of compiling, testing, and packaging so they happen the same way every time.
> - Resolves [[Dependency]] versions automatically, including the dependencies-of-dependencies you'd never want to track by hand.
> - Gives a team one shared, repeatable [[Build process]] instead of everyone doing it differently on their own machine.

## Example
Building a Spring web app: you run a single command and the tool compiles your Java, runs your tests, downloads Spring and its libraries, and produces a runnable file.

```bash
# Maven
mvn package
# Gradle
./gradlew build
```

This one line replaces dozens of manual steps and produces a deployable `.jar` or `.war`.

## Diagram
```mermaid
flowchart LR
    Src[Source code]
    POM[Build config<br/>pom or gradle]
    Tool[Maven or Gradle]
    Repo[Remote repo]
    Compile[Compile]
    Test[Run tests]
    Artifact[jar or war]
    Src --> Tool
    POM --> Tool
    Tool -->|resolve deps| Repo
    Repo --> Tool
    Tool --> Compile --> Test --> Artifact
```

> [!warning] Common pitfalls
> - Assuming Maven and Gradle are interchangeable command-for-command — they share goals but use different config files and syntax (Maven uses XML, Gradle uses a script).
> - Forgetting that a slow build is often the tool re-downloading dependencies; they cache them locally after the first time.
> - Pinning vague version ranges and getting surprised when a "latest" dependency quietly updates and breaks the build.
> - Confusing the build tool with the [[JVM]] itself — the tool prepares your app; the JVM runs it.

## Review
What is the biggest job Maven and Gradle quietly handle?::Dependency management — reading the list of libraries you need, downloading them and their transitive dependencies, and resolving compatible versions automatically. #flashcard
How do Maven and Gradle differ in configuration?::They share goals but use different config files and syntax — Maven uses XML (pom.xml) while Gradle uses a build script. #flashcard
What is the difference between a build tool and the JVM?::The build tool (Maven/Gradle) prepares your app by compiling, testing, and packaging it; the JVM is what actually runs the resulting bytecode. #flashcard

> [!info]- Learn more
> - [Managing Dependencies of JVM Projects - Gradle Docs](https://docs.gradle.org/current/userguide/dependency_management_for_java_projects.html)
> - [Building Java & JVM projects - Gradle Docs](https://docs.gradle.org/current/userguide/building_java_projects.html)

## Related concepts
- [[Java]] — A mature, statically typed language that runs on the JVM, big in enterprise and Android.
- [[JVM]] — The virtual machine that runs Java bytecode, enabling 'write once, run anywhere'.
- [[Build process]] — The steps that turn source code into a runnable/deployable product (compile, bundle, test, package).
- [[Dependency]] — External code your project relies on to work.

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
