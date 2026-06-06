---
title: "Mobile"
aliases: []
tags: ["frontend/more-concepts", "type/concept"]
category: "Frontend, UI & UX"
sub-category: "More concepts"
status: new
level: intermediate
---

# Mobile

> [!abstract] In a nutshell
> "Mobile" refers to building software for phones and tablets — whether as installable native apps or as websites that adapt to small touch screens.

## What it is
A huge share of people use the internet primarily on phones, so "mobile" is a central concern in frontend work. It covers everything about delivering a good experience on small, touch-driven, often slower-connected devices: smaller screens, fingers instead of a mouse, limited battery, and varying network quality.

There are two main routes to reach mobile users. A **native app** is built specifically for a platform like iOS or Android, installed from an app store, and can tap into device features like the camera, GPS, and push notifications. A **responsive website** is a single site that adapts its layout to any screen and is accessed through the browser — cheaper to build and instantly updatable, but with less access to deep device features.

Think of it like choosing between a tailored suit and good off-the-rack clothing. The native app is the tailored suit: a perfect fit for one platform, more effort and cost. The responsive site is well-chosen off-the-rack: it works for almost everyone, costs less, and is quicker to change.

> [!tip] Why it matters
> - Most web traffic now comes from mobile, so ignoring it means losing most of your audience.
> - Mobile demands different choices: larger tap targets, simpler layouts, and attention to performance.
> - The native-vs-web decision shapes cost, speed of updates, and which device features you can use.
> - Search engines favor mobile-friendly sites, so it ties directly into [[SEO]].

## Example
```css
/* A responsive rule: stack columns on phones, show side-by-side on wider screens */
.layout { display: flex; flex-direction: column; }

@media (min-width: 768px) {
  .layout { flex-direction: row; }
}
```
On a narrow phone the content stacks vertically; on a tablet or desktop it sits side by side — one site, adapting to the device.

## Diagram
```mermaid
flowchart TD
  M[Reaching mobile users] --> N[Native app]
  M --> W[Responsive website]
  N --> D[Installed, full device access]
  W --> B[Runs in browser, one codebase]
```

> [!warning] Common pitfalls
> - **Treating mobile as an afterthought.** Designing desktop-first and shrinking it often produces a cramped experience; consider mobile-first.
> - **Tiny tap targets.** Buttons sized for a mouse pointer are hard to hit with a finger.
> - **Ignoring performance.** Mobile networks and CPUs are slower; heavy pages frustrate users.
> - **Assuming native is always better.** For many products a responsive site is faster, cheaper, and good enough.

## Review
What does "mobile" mean in frontend work?::Building software for phones and tablets, as native apps or as websites that adapt to small touch screens. #flashcard
What is the difference between a native app and a responsive website?::A native app is installed per platform with deep device access; a responsive website runs in the browser from one codebase. #flashcard
Why is mobile a central concern today?::Most web traffic comes from mobile devices, and search engines favor mobile-friendly sites. #flashcard

## Related concepts
- [[Responsive Design]] — making one site adapt to any screen size
- [[SEO]] — mobile-friendliness is a search ranking factor
- [[Usability]] — touch input and small screens raise unique usability needs
- [[Design]] — mobile constraints shape layout and interaction choices
- [[SPA|Single Page Application]] — a common architecture for mobile web apps

> [!info]- Learn more
> - [Responsive Web App vs. Native Mobile App – Bugsee](https://bugsee.com/blog/responsive-web-app-vs-native-mobile-app-a-comprehensive-guide/)
> - [Mobile App vs. Responsive Design: 10 Questions – TXI](https://txidigital.com/insights/mobile-app-vs-responsive-design)
> - [Responsive Web Apps vs. Native Mobile Apps – Povio](https://povio.com/blog/pros-and-cons-of-responsive-web-apps-vs-native-mobile-apps)

---
*Part of [[Frontend & UX (MOC)|Frontend & UX]]*
