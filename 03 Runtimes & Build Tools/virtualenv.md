---
title: "virtualenv"
aliases: []
tags: ["runtimes-build/more-concepts", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "More concepts"
status: new
level: intermediate
---

# virtualenv

> [!abstract] In a nutshell
> virtualenv creates an isolated, self-contained Python environment so each project can have its own packages without clashing with others.

## What it is
A virtual environment is a private, walled-off copy of Python for a single project. Inside it, you can install whatever packages and versions that project needs, and those installations stay separate from your system's Python and from your other projects.

Why does this matter? Different projects often need different versions of the same library. Project A might need version 2.0 of a tool while Project B needs version 3.0. Without isolation, installing one version overwrites the other and breaks something. A virtual environment gives each project its own sandbox so they never step on each other. `virtualenv` is a popular tool for creating these; Python also ships a built-in version called `venv`.

Think of it like giving each project its own kitchen. One chef's spices and tools never get mixed up with another's, even though they're all cooking Python.

> [!tip] Why it matters
> - Prevents version conflicts between projects sharing the same machine.
> - Keeps your system Python clean and untouched.
> - Makes projects reproducible — you can record exactly which packages a project uses.
> - Standard practice in nearly every professional Python workflow.

## Example
```bash
# Create a virtual environment in a folder named "venv"
python -m venv venv

# Activate it (Mac/Linux)
source venv/bin/activate

# Now pip installs only into this isolated environment
pip install requests
```
After activating, anything you install with [[pip]] lives only inside this project, leaving the rest of your system unaffected.

## Diagram
```mermaid
flowchart TD
    A[System Python] --> B[Project A virtualenv]
    A --> C[Project B virtualenv]
    B --> D[requests 2.0]
    C --> E[requests 3.0]
```

> [!warning] Common pitfalls
> - Forgetting to activate the environment, so packages install globally instead.
> - Committing the large environment folder into [[Git]] instead of recording dependencies in a requirements file.
> - Confusing virtualenv (isolation per project) with PyPI (where packages come from).
> - Creating one giant shared environment for all projects, which defeats the purpose.

## Review
What does a virtual environment do?::Gives a project its own isolated set of Python packages, separate from other projects and the system. #flashcard
Why are virtual environments needed?::Different projects may need different versions of the same package, which would otherwise conflict. #flashcard
What built-in tool creates virtual environments in modern Python?::The venv module, used as python -m venv. #flashcard

## Related concepts
- [[pip]] — installs packages into the active virtual environment.
- [[PyPI]] — the source those packages are downloaded from.
- [[Python]] — the language virtual environments isolate.
- [[Dependency]] — the per-project packages an environment manages.
- [[Package Manager]] — the broader tooling category this fits into.

> [!info]- Learn more
> - [venv - Python documentation](https://docs.python.org/3/library/venv.html)
> - [Python Virtual Environments: A Primer - Real Python](https://realpython.com/python-virtual-environments-a-primer/)
> - [Python Virtual Environment - GeeksforGeeks](https://www.geeksforgeeks.org/python/python-virtual-environment/)

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
