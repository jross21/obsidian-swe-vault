---
title: "Progressive Web App (PWA)"
aliases: ["Progressive Web App (PWA)", "PWA"]
tags: ["frontend/architecture", "type/concept", "topic/web", "topic/architecture"]
category: "Frontend, UI & UX"
sub-category: "Architecture"
status: new
level: intermediate
---

# Progressive Web App

> [!abstract] In a nutshell
> A website that behaves like an installable app, with offline support.

## What it is
A Progressive Web App (PWA) is a regular website that has been given app-like superpowers. You can "install" it to your phone's home screen or your desktop so it opens in its own window with its own icon, no browser bar in sight. It can keep working when you're offline or on a flaky connection, and it can send notifications — things we usually associate with native [[Mobile]] apps downloaded from an app store.

Think of it like a food truck versus a permanent restaurant. A native app is the restaurant: you go to the app store, "build" it onto your device by installing a big download. A PWA is the food truck that can park right on your home screen — it came from the open web, but it sets up shop on your device and serves you just like the real thing, even appearing to be a fully installed app.

Under the hood, a PWA is still a [[Frontend]] built with web technology, often as a [[SPA]]. A small background helper caches files so the app can load and function without a live network connection.

> [!tip] Why it matters
> - It bridges the web and native worlds: app-like feel without forcing users through an app store.
> - One codebase can serve browser visitors and "installed" users, instead of building separate iOS and Android apps.
> - Offline support and home-screen install make it useful in spotty-connectivity situations and boost repeat engagement.

## Example
Open a site like a PWA-enabled news reader, and the browser offers "Add to Home Screen." Tap it, and an icon appears alongside your native apps. Open it later on the subway with no signal, and yesterday's articles still load from the cached copy.

## Diagram
```mermaid
flowchart TD
    Web[Web app or SPA]
    Web --> SW[Service worker]
    Web --> Manifest[App manifest]
    SW --> Cache[Cached files]
    Cache --> Offline[Works offline]
    SW --> Notify[Push notifications]
    Manifest --> Install[Add to home screen]
    Install --> AppLike[App-like window]
```

> [!warning] Common pitfalls
> - Expecting full native power — PWAs still have less access to deep device features than a true native app.
> - Forgetting to test the offline path, so the "offline support" silently fails in the real world.
> - Assuming iOS and Android support every PWA feature equally; capabilities and install prompts vary by platform.
> - Confusing a PWA with any [[SPA]] — it's the installability, offline caching, and notifications that make it "progressive."

## Review
What gives a Progressive Web App its app-like abilities?::A service worker that caches files for offline use plus an app manifest that allows installation to the home screen, enabling offline support and notifications. #flashcard
What distinguishes a PWA from an ordinary SPA?::Installability, offline caching, and push notifications — the "progressive" enhancements layered on top of a normal web app. #flashcard
What is a limitation of PWAs compared to native apps?::They have less access to deep device features, and capabilities and install prompts vary across iOS and Android. #flashcard

> [!info]- Learn more
> - [Progressive web apps (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)
> - [Making PWAs installable (MDN Web Docs)](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Guides/Making_PWAs_installable)

## Related concepts
- [[Frontend]] — The part of an application users see and interact with, running in their browser or device.
- [[SPA]] — A web app that loads once and updates content dynamically without full page reloads.
- [[Mobile]]

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
