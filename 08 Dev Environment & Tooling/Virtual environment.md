---
title: "Virtual environment"
aliases: []
tags: ["dev-tooling/tool", "type/tool"]
category: "Dev Environment & Tooling"
sub-category: "Tool"
status: new
level: intermediate
---

# Virtual environment

> [!abstract] In a nutshell
> An isolated workspace that holds one project's specific dependencies separately from everything else, especially common in Python.

## What it is
A **virtual environment** is a private, self-contained space for a single project's libraries. Instead of installing every package system-wide where all projects share them, you create a sandbox per project so each one keeps its own set of [[Dependency|dependencies]] at its own versions.

This matters because different projects often need different, sometimes conflicting, versions of the same library. One project might need version 1 of a tool while another needs version 3. Without isolation, installing one would break the other. A virtual environment gives each project its own bubble so they never step on each other's toes.

Think of it like separate kitchens for separate chefs. Each chef stocks their own pantry with the exact ingredients and brands their dishes need. Nobody grabs the wrong jar, and one chef restocking doesn't mess up another's recipe.

> [!tip] Why it matters
> - Stops different projects' libraries from conflicting with each other.
> - Keeps your global system clean and your projects reproducible.
> - Makes it easy to record exactly which packages a project needs so others can recreate it.

## Example
Creating and activating a Python virtual environment:
```bash
python3 -m venv .venv     # create an isolated environment in .venv
source .venv/bin/activate # switch into it
pip install requests      # installs only inside this environment
```
Now packages installed with [[pip]] land in this project's bubble, not system-wide.

## Diagram
```mermaid
flowchart TD
    System[System Python] --> EnvA[venv Project A]
    System --> EnvB[venv Project B]
    EnvA --> LibA[requests 1.0]
    EnvB --> LibB[requests 3.0]
    LibA --> AppA[Project A runs isolated]
    LibB --> AppB[Project B runs isolated]
```

> [!warning] Common pitfalls
> - Forgetting to activate the environment, so packages install globally instead of in the project.
> - Confusing it with a [[Container]] or [[Virtual machine]] — a virtual environment isolates libraries, not the whole operating system.
> - Committing the environment folder itself to version control instead of just a list of required packages.

## Review
What problem does a virtual environment solve for projects with conflicting library versions?::It gives each project its own isolated set of dependencies, so one project needing version 1 of a tool won't break another needing version 3. #flashcard
How does a virtual environment differ from a container or virtual machine?::A virtual environment isolates only a project's libraries, not the whole operating system. #flashcard
What happens if you `pip install` a package without activating your virtual environment first?::The package installs globally (system-wide) instead of into the project's isolated environment. #flashcard

> [!info]- Learn more
> - [venv — Creation of virtual environments | Python Docs](https://docs.python.org/3/library/venv.html)
> - [Python Virtual Environments: A Primer | Real Python](https://realpython.com/python-virtual-environments-a-primer/)

## Related concepts
- [[Package manager]] — A tool that installs, updates, and tracks the packages your project depends on.
- [[pip]] — Python's standard package installer, pulling from the PyPI registry.
- [[Dependency]] — External code your project relies on to work.

---
*Part of [[Dev Environment & Tooling (MOC)|Dev Environment & Tooling]]*
