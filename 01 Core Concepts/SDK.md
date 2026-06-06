---
title: "SDK (Software Development Kit)"
aliases: ["SDK (Software Development Kit)", "Software Development Kit"]
tags: ["core-concepts/interfaces", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Interfaces"
status: new
level: intermediate
---

# SDK

> [!abstract] In a nutshell
> A bundle of tools, libraries, docs, and code samples for building on a specific platform.

## What it is
An SDK is a complete starter kit for developing software on a particular system. Instead of hunting down everything you need piece by piece, you get one package containing helper code, tools, documentation, and working examples that all fit together.

An SDK usually includes one or more [[Library|libraries]] you can call, plus extras like command-line tools, a debugger, sample projects, and guides. Often it wraps a raw [[API]] in friendlier code so you write less boilerplate and make fewer mistakes.

Think of a model-airplane kit. Everything you need to build the plane comes in the box: the parts, the glue, the tools, and an instruction booklet. An SDK is that box for building software on a platform.

> [!tip] Why it matters
> - It gives you everything required to develop for a system in one place, so you start faster.
> - It hides low-level details behind ready-made tools and libraries.
> - Platform owners (Apple, AWS, etc.) ship SDKs so developers can build on them consistently and correctly.

## Example
Using the AWS SDK to upload a file, instead of crafting raw HTTP requests by hand:
```python
import boto3                     # part of the AWS SDK for Python
s3 = boto3.client("s3")
s3.upload_file("photo.jpg", "my-bucket", "photo.jpg")
```
The SDK turns a complex web [[API]] call into one readable line.

> [!warning] Common pitfalls
> - Confusing an SDK with an [[API]]: the API is the contract for talking to a service; the SDK is the kit of tools and code you use to do it more easily.
> - Mixing up an SDK with a [[Library]]: a library is one collection of code, while an SDK is a broader bundle that often contains several libraries plus tools and docs.
> - Picking the wrong SDK version for your platform or language, which leads to confusing errors.

## Review
What is the difference between an SDK and an API?::An API is the contract for talking to a service, while an SDK is a broader kit of tools, libraries, docs, and samples that makes building on a platform easier (and often wraps an API). #flashcard
How does an SDK differ from a single library?::A library is one collection of code, whereas an SDK is a broader bundle that often contains several libraries plus tools, a debugger, samples, and documentation. #flashcard
What does an SDK typically include beyond code libraries?::Command-line tools, a debugger, sample projects, and documentation/guides that all fit together for a specific platform. #flashcard

> [!info]- Learn more
> - [SDK vs. API: What's the Difference? - IBM](https://www.ibm.com/think/topics/api-vs-sdk)
> - [SDK vs API - AWS](https://aws.amazon.com/compare/the-difference-between-sdk-and-api/)
> - [SDK Vs API - GeeksforGeeks](https://www.geeksforgeeks.org/software-engineering/sdk-vs-api-difference-between-sdk-and-api-in-software-development/)

## Related concepts
- [[API]] — A defined set of requests one piece of software can make to another, and the responses it gets back.
- [[Library]] — A collection of prewritten code you call when you need it; you stay in control of the flow.
- [[Framework]] — A larger, opinionated structure that runs your code within its rules ('inversion of control').

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
