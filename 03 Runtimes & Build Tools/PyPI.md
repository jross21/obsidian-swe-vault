---
title: "PyPI"
aliases: []
tags: ["runtimes-build/more-concepts", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "More concepts"
status: new
level: intermediate
---

# PyPI

> [!abstract] In a nutshell
> PyPI is the official online warehouse of free, reusable Python packages that anyone can download and install with pip.

## What it is
PyPI stands for the "Python Package Index." It's a giant public repository — basically an app store, but for Python code — where developers share reusable libraries (called packages) so others don't have to build everything from scratch. It hosts hundreds of thousands of projects and serves billions of downloads.

When you run a command like `pip install requests`, the [[pip]] tool reaches out to PyPI, finds that package, downloads it, and installs it on your computer along with anything else it needs to work. That's why you can add powerful features — web requests, data analysis, AI — with a single line.

Think of PyPI like a public library of pre-built LEGO kits. Instead of molding every brick yourself, you grab a finished kit (a package), snap it into your project, and keep building.

> [!tip] Why it matters
> - Lets you reuse code written by the global Python community instead of reinventing it.
> - It's the default source pip checks, so most Python tutorials assume PyPI.
> - Package authors publish here to distribute their work to millions of users.
> - Understanding PyPI helps you manage dependencies and avoid installing untrusted code.

## Example
```bash
# Download and install the "requests" library from PyPI
pip install requests
```
```python
import requests
response = requests.get("https://example.com")
print(response.status_code)
```
The first command pulls the package from PyPI; the second uses it. Without PyPI, you'd have to write all that networking code yourself.

## Diagram
```mermaid
flowchart LR
    A[Author publishes package] --> B[(PyPI repository)]
    C[You run pip install] --> B
    B --> D[Package downloaded]
    D --> E[Installed in your project]
```

> [!warning] Common pitfalls
> - Installing packages without checking them — anyone can publish to PyPI, so malicious or fake packages exist (watch for typo-squatted names).
> - Installing globally instead of inside a [[virtualenv]], which can cause version conflicts between projects.
> - Forgetting that a package name on PyPI may differ from the name you `import` in code.
> - Confusing PyPI (the package store) with pip (the tool that installs from it).

## Review
What is PyPI?::The Python Package Index, an online repository of free, reusable Python packages. #flashcard
How do you get a package from PyPI?::Use the pip tool, for example pip install package-name. #flashcard
Why be cautious installing from PyPI?::Anyone can publish packages, so some may be malicious or typo-squatted imitations. #flashcard

## Related concepts
- [[pip]] — the tool that downloads and installs packages from PyPI.
- [[Python]] — the language whose packages PyPI hosts.
- [[virtualenv]] — isolates installed packages per project.
- [[Dependency]] — the external code your project relies on.
- [[Package Manager]] — the general category PyPI and pip belong to.

> [!info]- Learn more
> - [PyPI - official site](https://pypi.org/)
> - [Python Package Index - Wikipedia](https://en.wikipedia.org/wiki/Python_Package_Index)
> - [Installing Packages - Python Packaging User Guide](https://packaging.python.org/tutorials/installing-packages/)

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
