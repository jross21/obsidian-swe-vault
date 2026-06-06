---
title: "pip"
aliases: []
tags: ["runtimes-build/package-manager", "type/tool"]
category: "Runtimes & Build Tools"
sub-category: "Package manager"
status: new
level: intermediate
---

# pip

> [!abstract] In a nutshell
> [[Python]]'s standard package installer, pulling from the [[PyPI]] registry.

## What it is
pip is the tool [[Python]] developers use to install outside libraries — bundles of ready-made code, also called [[Package|packages]] — into their projects. Instead of writing everything yourself, you ask pip to fetch what you need, and it downloads and sets it up for you.

Where does it fetch from? A big online warehouse called [[PyPI]] (the Python Package Index), which holds hundreds of thousands of freely available libraries. pip is essentially the [[Python]] world's counterpart to [[npm]] in the [[JavaScript]] world.

Think of pip like ordering ingredients for a recipe. Rather than growing your own wheat to make flour, you order it from a supplier. [[PyPI]] is the supplier's catalog, and pip is the ordering system that gets the ingredients delivered to your kitchen so you can get straight to cooking.

> [!tip] Why it matters
> - It is the standard way to add libraries to [[Python]] projects, from data tools to web frameworks.
> - It connects you to [[PyPI]], an enormous collection of reusable code, so you rarely start from zero.
> - Nearly every [[Python]] tutorial and project assumes you know how to `pip install` something.

## Example
Installing the popular data-analysis library pandas:

```bash
pip install pandas
```

pip looks up pandas on [[PyPI]], downloads it along with anything it needs, and makes it available to import in your [[Python]] code.

> [!warning] Common pitfalls
> - Installing packages globally and creating version clashes between projects — use a [[virtualenv]] to keep each project's packages separate.
> - Forgetting to record your installs (for example in a `requirements.txt` file), so others can't reproduce your setup.
> - Confusing pip (the installer) with [[PyPI]] (the registry it downloads from) — one is the tool, the other is the warehouse.

## Review
What is the difference between pip and PyPI?::pip is the installer tool; PyPI (the Python Package Index) is the registry/warehouse that pip downloads packages from. #flashcard
Why should you use a virtualenv when installing packages with pip?::Installing globally can create version clashes between projects; a virtualenv keeps each project's packages isolated. #flashcard
How do you let others reproduce your pip setup?::Record your installs (for example in a requirements.txt file) so the same packages and versions can be re-installed. #flashcard

> [!info]- Learn more
> - [pip documentation](https://pip.pypa.io/)
> - [PyPI - The Python Package Index](https://pypi.org/)
> - [Installing Packages - Python Packaging User Guide](https://packaging.python.org/tutorials/installing-packages/)

## Related concepts
- [[Python]] — A readable, beginner-friendly language used for web, data, AI, scripting, and automation.
- [[Package]] — A bundled, versioned unit of code (often a library) that can be installed and shared.
- [[PyPI]]
- [[virtualenv]]

---
*Part of [[Runtimes & Build Tools (MOC)|Runtimes & Build Tools]]*
