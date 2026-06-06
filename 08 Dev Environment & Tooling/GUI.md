---
title: "GUI (Graphical User Interface)"
aliases: ["Graphical User Interface", "GUI (Graphical User Interface)"]
tags: ["dev-tooling/concept", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Concept"
status: new
level: intermediate
---

# GUI

> [!abstract] In a nutshell
> Interacting with a program through visual elements you click, instead of typing commands.

## What it is
A GUI, or graphical user interface, is the visual way most people use computers. Instead of typing text commands, you see windows, buttons, icons, and menus, and you interact by clicking, tapping, and dragging.

It is the everyday counterpart to a [[CLI]] (command-line interface). Where a CLI asks you to type instructions, a GUI shows you choices on screen and lets you pick them with a mouse or finger. The visual parts you actually touch and look at make up the [[UI]] (user interface).

Think of a microwave with clearly labeled buttons versus one where you'd have to type a secret code. The labeled buttons are the GUI: you can see your options and just press the one you want, no memorization required. That visibility is what makes GUIs approachable for almost everyone.

> [!tip] Why it matters
> - It is how most people use computers and phones every day, because you can see your options instead of memorizing them.
> - It lowers the barrier to entry — you can explore an app by looking around and clicking.
> - Software meant for a wide audience almost always needs a GUI to be usable by non-technical people.

## Example
Opening a photo app, clicking a "Crop" button, dragging the corners of the image, and pressing "Save" is a pure GUI workflow. You never typed a single command — you saw the controls and clicked them.

## Diagram
```mermaid
flowchart TD
    Person[Person] --> Choice{How to interact}
    Choice -->|See and click| GUI[GUI windows buttons icons]
    Choice -->|Type commands| CLI[CLI command line]
    GUI --> Program[Program runs action]
    CLI --> Program
```

> [!warning] Common pitfalls
> - Assuming a GUI is always "better" than a [[CLI]] — for repetitive or scriptable tasks, clicking can be slower.
> - Confusing GUI with [[UI]]: UI is everything a user interacts with; GUI specifically means the *graphical* kind.
> - Forgetting that GUIs hide complexity — the same action might be faster or more flexible from a command line.

## Review
What is the difference between GUI and UI?::UI is everything a user interacts with; GUI specifically means the graphical kind with windows, buttons, and icons. #flashcard
Why does a GUI lower the barrier to entry for new users?::You can see your options and explore by clicking instead of memorizing commands. #flashcard
When might a GUI be slower than a CLI?::For repetitive or scriptable tasks, where clicking through controls is slower than typing or automating commands. #flashcard

> [!info]- Learn more
> - [Graphical user interface (Wikipedia)](https://en.wikipedia.org/wiki/Graphical_user_interface)
> - [Graphical User Interface (GeeksforGeeks)](https://www.geeksforgeeks.org/computer-graphics/what-is-graphical-user-interface/)

## Related concepts
- [[CLI]] — Interacting with a program by typing text commands rather than clicking.
- [[UI]] — Everything a user interacts with: buttons, screens, layout, visuals.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
