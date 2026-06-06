---
title: "Dart"
aliases: []
tags: ["programming-languages/mobile-/-web", "type/language", "topic/web"]
category: "Programming Languages"
sub-category: "Mobile / web"
status: new
level: intermediate
---

# Dart

> [!abstract] In a nutshell
> Google's language used with the Flutter framework for cross-platform apps.

## What it is
Dart is a programming language created by Google. On its own it's a clean, modern, general-purpose language, but its real claim to fame is being the language behind [[Flutter]] — Google's toolkit for building apps that run on many platforms from a single codebase.

The big idea is [[Cross-platform]] development: instead of writing one app in Swift for the iPhone and a completely separate app in Kotlin for Android (and yet another for the web), you write it once in Dart with Flutter, and it runs everywhere. Dart was tuned to make this smooth, including a "hot reload" feature that updates your running app the instant you change the code, so you see results immediately.

Think of Dart and Flutter like a single master key cut to open several different doors. Rather than carrying a separate key for every door (each platform), you build one key that fits them all — saving you from making and maintaining duplicates.

> [!tip] Why it matters
> - It lets you build for iOS, Android, and the web from one codebase, which dramatically cuts development time and cost.
> - Combined with Flutter, it produces fast apps with consistent looks across platforms.
> - Its hot-reload workflow makes building and tweaking interfaces feel quick and interactive.

## Example
A concrete example is a cross-platform mobile app. Plain Dart looks approachable:

```dart
void main() {
  var name = 'world';
  print('Hello, $name!');
}
```

This prints `Hello, world!` — and with Flutter, the same language builds the actual app screens.

> [!warning] Common pitfalls
> - Dart is closely tied to Flutter; outside that ecosystem it's not widely used, so people often learn the two together.
> - "One codebase for everything" still needs platform-specific tweaks for things like permissions and native features — it's not entirely free.
> - Beginners sometimes confuse Dart (the language) with Flutter (the framework built on it); they're separate but usually used as a pair.

## Review
What is Dart's main claim to fame?::Being the language behind Flutter, Google's toolkit for building cross-platform apps from one codebase. #flashcard
What does Dart's "hot reload" feature do?::It updates your running app the instant you change the code, so you see results immediately. #flashcard
What is the difference between Dart and Flutter?::Dart is the programming language; Flutter is the framework built on top of it — they're separate but usually used together. #flashcard

> [!info]- Learn more
> - [Dart documentation](https://dart.dev/docs)
> - [Introduction to Dart](https://dart.dev/language)
> - [Flutter documentation](https://docs.flutter.dev/)

## Related concepts
- [[Flutter]]
- [[Cross-platform]]

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
