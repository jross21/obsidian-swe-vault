---
title: "FaaS"
aliases: []
tags: ["architecture/more-concepts", "type/concept"]
category: "Architecture & Systems"
sub-category: "More concepts"
status: new
level: intermediate
---

# FaaS

> [!abstract] In a nutshell
> FaaS (Function as a Service) lets you run small pieces of code in the cloud that fire only when an event happens, with the provider handling all the servers for you.

## What it is
FaaS, short for Function as a Service, is a way to run code in the cloud without ever managing a server yourself. You write one small function, upload it, and the cloud provider runs it whenever a chosen event occurs, such as a web request, a file upload, or a scheduled timer.

The big shift is that you are not paying for a server that sits running all day waiting for work. The function only wakes up when needed, runs for a fraction of a second, and then goes back to sleep. You are billed only for the exact time your code actually ran.

Think of it like the lights in a modern office bathroom. They are off by default and switch on only when someone walks in, then turn off again automatically. You are not paying to keep the lights on 24/7, just for the moments they are actually used. FaaS treats your code the same way.

> [!tip] Why it matters
> - You skip server setup, patching, and scaling entirely; the provider does it for you.
> - It scales automatically from zero to thousands of runs and back down on its own.
> - You pay only for actual execution time, so idle code costs nothing.
> - It is a perfect fit for event-driven, bursty, or glue-code tasks.

## Example
A function that creates a thumbnail every time someone uploads an image. It only runs when an upload happens.

```python
# AWS Lambda style function
def handler(event, context):
    image = download(event["file_url"])
    thumb = resize(image, width=200)
    save(thumb)
    return {"status": "thumbnail created"}
```

## Diagram
```mermaid
flowchart LR
    A[Event: file uploaded] --> B[Cloud triggers function]
    B --> C[Function runs briefly]
    C --> D[Result saved]
    C --> E[Function shuts down]
    E --> F[Billed only for run time]
```

> [!warning] Common pitfalls
> - Cold starts: a function that has been idle can be slow on its first call while it spins up.
> - Functions are short-lived and stateless, so they cannot hold data in memory between runs.
> - Hard execution time limits mean FaaS is a poor fit for long-running jobs.
> - Lots of tiny functions can become hard to track and debug across a whole system.

## Review
What does FaaS stand for?::Function as a Service. #flashcard
When does a FaaS function actually run?::Only when a trigger event happens, then it shuts down again. #flashcard
What is a cold start?::The delay when an idle function has to spin up before handling its first request. #flashcard

## Related concepts
- [[Serverless]] — the broader category that FaaS is the best-known part of.
- [[Microservices]] — an architecture style that pairs well with small functions.
- [[Cloud Computing]] — the on-demand infrastructure FaaS runs on.
- [[Event-Driven Architecture]] — the trigger-based model FaaS depends on.
- [[API]] — functions are often exposed and called through one.

> [!info]- Learn more
> - [What is Function as a Service (FaaS)? (Cloudflare)](https://www.cloudflare.com/learning/serverless/glossary/function-as-a-service-faas/)
> - [What Is Function as a Service (FaaS)? (IBM)](https://www.ibm.com/think/topics/faas)
> - [What is Function as a Service (FaaS)? (Google Cloud)](https://cloud.google.com/discover/what-is-function-as-a-service-faas)

---
*Part of [[Architecture & Systems (MOC)|Architecture & Systems]]*
