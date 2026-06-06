---
title: "Flutter"
aliases: []
tags: ["programming-languages/more-concepts", "type/language"]
category: "Programming Languages"
sub-category: "More concepts"
status: new
level: intermediate
---

# Flutter

> [!abstract] In a nutshell
> Flutter is Google's open-source toolkit for building apps that run on phones, web, and desktop from a single shared codebase.

## What it is
Flutter is a framework, made by Google, for building the visible parts of apps — buttons, screens, animations, and layouts. Its standout feature is that you write your app once and it can run on Android, iOS, the web, Windows, macOS, and Linux, instead of building a separate version for each.

Flutter uses a programming language called [[Dart]] (also from Google). Rather than relying on each platform's built-in interface pieces, Flutter draws every element on the screen itself, which gives developers a consistent look and smooth performance everywhere.

Imagine you're a stage designer who normally has to rebuild your entire set from scratch for every different theater. Flutter is like a portable, self-contained stage you can carry into any venue — the play looks the same no matter where it runs, and you only built it once.

> [!tip] Why it matters
> - One codebase means less work and lower cost than maintaining separate apps per platform.
> - A consistent look and feel across every device.
> - Fast development thanks to features like "hot reload," which shows code changes almost instantly.
> - One of the most popular frameworks for building mobile apps today.

## Example
```dart
import 'package:flutter/material.dart';

void main() => runApp(const MyApp());

class MyApp extends StatelessWidget {
  const MyApp({super.key});
  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: Scaffold(
        body: Center(child: Text('Hello, Flutter!')),
      ),
    );
  }
}
```
This tiny Flutter app shows centered text and would run unchanged on a phone, the web, or a desktop computer.

## Diagram
```mermaid
flowchart TD
    A[One Flutter codebase in Dart] --> B[Flutter build]
    B --> C[Android app]
    B --> D[iOS app]
    B --> E[Web app]
    B --> F[Desktop app]
```

> [!warning] Common pitfalls
> - Apps built with Flutter can have larger file sizes than fully native apps.
> - You must learn [[Dart]], which is less common than languages like JavaScript or Python.
> - Very specialized platform features sometimes still need native code written separately.
> - Because Flutter draws its own widgets, the result may not perfectly match each platform's native style unless you adjust it.

## Review
What is Flutter used for?::Building apps that run on mobile, web, and desktop from a single shared codebase. #flashcard
Which programming language does Flutter use?::Dart, a language also created by Google. #flashcard
What is the main advantage of Flutter's single codebase?::You write the app once instead of building and maintaining separate versions for each platform. #flashcard

## Related concepts
- [[Dart]] — the programming language Flutter is written in.
- [[Cross-platform]] — the idea of one codebase running on many platforms.
- [[Framework]] — Flutter is a framework for building app interfaces.
- [[Frontend]] — Flutter handles the visible, user-facing side of apps.
- [[UI]] — Flutter is fundamentally a tool for building user interfaces.

> [!info]- Learn more
> - [Flutter - official site](https://flutter.dev/)
> - [Flutter (software) - Wikipedia](https://en.wikipedia.org/wiki/Flutter_(software))
> - [What is Flutter? - AWS](https://aws.amazon.com/what-is/flutter/)

---
*Part of [[Programming Languages (MOC)|Programming Languages]]*
