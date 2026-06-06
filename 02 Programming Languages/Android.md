---
title: "Android"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Android

> [!abstract] In a nutshell
> Google's open-source mobile operating system that runs most of the world's smartphones and tablets.

## What it is
Android is the *operating system* found on most smartphones outside of Apple's. An operating system is the core software that runs a device: it manages the screen, apps, storage, and hardware. When you swipe, open an app, or get a notification on a non-iPhone, Android is doing the work behind the scenes.

Android is built on a modified version of the Linux kernel and is largely *open source*, meaning its underlying code is publicly available and free to use. That openness lets many different companies (Samsung, Google, and others) put Android on their own phones and customize it, which is why Android devices vary so much.

Think of Android like a public set of building blueprints anyone can use. Unlike Apple's tightly controlled private city, Android is more like an open standard that many builders adopt and modify, leading to huge variety but less uniformity.

> [!tip] Why it matters
> - It is the most widely used operating system on smartphones, so building for Android reaches the largest mobile audience.
> - Its open-source base lets manufacturers and developers customize it freely.
> - Apps are usually written in [[Kotlin]] or [[Java]] and distributed mainly through the Google Play Store.
> - The variety of Android devices means developers must test across many screen sizes and versions.

## Example
A new phone maker can download the Android Open Source Project code, adapt it to their hardware, add their own look, and ship a phone, without writing an operating system from scratch. This is why so many brands run Android.

## Diagram
```mermaid
flowchart TD
    A[Linux kernel base] --> B[Android Open Source Project]
    B --> C[Phone maker customizes Android]
    C --> D[Phone ships to users]
    D --> E[Apps from Google Play run on it]
```

> [!warning] Common pitfalls
> - Thinking Android is fully open; many devices ship with proprietary Google apps and services on top.
> - Confusing Android (the system) with [[Java]] or [[Kotlin]] (the languages used to build its apps).
> - Underestimating "fragmentation": apps must work across many device makers, screen sizes, and OS versions.
> - Assuming all Android phones behave identically; manufacturer customizations differ widely.

## Review
What is Android?::Google's open-source mobile operating system that runs most smartphones. #flashcard
What is Android built on top of?::A modified version of the Linux kernel. #flashcard
What languages are Android apps usually written in?::Kotlin and Java. #flashcard

## Related concepts
- [[iOS]] — Apple's competing mobile operating system
- Linux — the kernel Android is built upon
- [[Kotlin]] — a primary modern language for Android apps
- [[Java]] — long-standing language for Android development
- [[Open source]] — the licensing model behind Android's core

> [!info]- Learn more
> - [Android Open Source Project](https://source.android.com/)
> - [Android (operating system) on Wikipedia](https://en.wikipedia.org/wiki/Android_(operating_system))
> - [AOSP explained (Android Authority)](https://www.androidauthority.com/aosp-explained-1093505/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
