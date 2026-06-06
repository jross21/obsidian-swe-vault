---
title: "File system"
aliases: []
tags: ["core-concepts/systems-and-os", "type/concept"]
category: "Core Concepts & Terms"
sub-category: "Systems & OS"
status: new
level: intermediate
---

# File system

> [!abstract] In a nutshell
> The way an operating system organizes, names, and stores files and directories on a disk.

## What it is
A disk is really just a huge sequence of numbered storage blocks; on its own it has no concept of a "file" or a "folder." A **file system** is the layer of software that imposes order on that raw space, deciding how data is grouped into files, how those files are named, where each one lives, and how to find it again later.

It also tracks **metadata**: each file's name, size, creation date, permissions, and the list of blocks that hold its contents. Most file systems arrange everything in a tree-shaped **directory** hierarchy, starting from a single root and branching into folders and subfolders. Examples you may have heard of include NTFS (Windows), APFS (macOS), and ext4 (Linux).

Think of a giant warehouse full of identical numbered bins. The bins themselves do not know what is inside them. The file system is the warehouse's catalog and labeling scheme: it says "the file `report.pdf` lives in bins 412, 413, and 980," and groups labels into aisles (folders) so you can navigate by name instead of memorizing bin numbers.

> [!tip] Why it matters
> - Without a file system, you would have to track raw disk locations yourself; it lets you work with friendly names and folders.
> - It enforces **permissions**, controlling who can read or modify each file.
> - Different file systems make different tradeoffs around speed, reliability (crash recovery), and maximum file size, which matters when choosing storage for a system.

## Example
A typical hierarchical path describes a file's location by walking down the tree:

```text
/                     <- root directory
└── home/
    └── julian/
        └── notes/
            └── todo.txt   <- the file, reached via /home/julian/notes/todo.txt
```
The path `/home/julian/notes/todo.txt` is just a route through the directory tree to one specific file.

## Diagram
```mermaid
flowchart TD
    Root["/ root"] --> Home[home]
    Root --> Etc[etc]
    Home --> User[julian]
    User --> Notes[notes folder]
    Notes --> File1[todo.txt]
    Notes --> File2[ideas.md]
```

> [!warning] Common pitfalls
> - Assuming file paths and rules are the same everywhere; separators, case sensitivity, and reserved names differ across systems.
> - Forgetting that deleting a file often just removes its catalog entry, leaving the data recoverable until overwritten.
> - Confusing the logical file system with the physical disk; one file can be scattered across many non-contiguous blocks (fragmentation).

## Review
What is a file system?::The OS layer that organizes, names, and stores files and directories on a disk. #flashcard
What is file metadata?::Information about a file such as its name, size, dates, permissions, and which blocks hold its data. #flashcard
What shape do most file systems use to organize files?::A tree-like directory hierarchy starting from a single root. #flashcard

## Related concepts
- Operating system — provides and manages the file system
- Directory — the folders that structure a file system
- Path — the route through directories that names a file
- Permissions — the access rules a file system enforces
- Disk — the physical storage a file system sits on top of

> [!info]- Learn more
> - [File system - Wikipedia](https://en.wikipedia.org/wiki/File_system)
> - [File Systems in Operating System (GeeksforGeeks)](https://www.geeksforgeeks.org/operating-systems/file-systems-in-operating-system/)
> - [What Is a File System? Explained with Examples (freeCodeCamp)](https://www.freecodecamp.org/news/file-systems-architecture-explained/)

---
*Part of [[Core Concepts (MOC)|Core Concepts]]*
