# 🧠 Software & Engineering Knowledge Vault

An interactive [Obsidian](https://obsidian.md) vault for learning software and computer engineering from the ground up — **553 plain-English concepts**, densely interlinked, with Mermaid diagrams, spaced-repetition flashcards, progress dashboards, visual Canvas roadmaps, comparison cheat-sheets, and an acronym glossary.

> New here? Open **`Home.md`** after setup — it's the front door to everything.

---

## ✨ What's inside
- **553 concept notes** across 9 categories (fundamentals → data structures & algorithms, OS/systems, networking, distributed systems, databases, security, architecture & design patterns, DevOps/SRE, AI/ML).
- **~1,600 flashcards** (`## Review` sections) for spaced-repetition study.
- **Mermaid diagrams** on ~390 notes, **Obsidian callouts** on every note.
- **9 dashboards** (progress, by difficulty, by topic, study-next recommender, weakest areas, …).
- **5 Canvas roadmaps** (`Roadmaps/`): a Learning Roadmap hub + DSA, Backend & Distributed, System Design, and Web paths.
- **15 comparison cheat-sheets** + a **68-entry Acronym Glossary**.
- A color-coded **Graph view** and a custom CSS theme.

---

## 🚀 Quick start (port it to your computer)

1. **Install Obsidian** (free): https://obsidian.md
2. **Get the vault:** `git clone` this repo, or download/unzip the folder.
3. **Open it in Obsidian:** *Open* → **Open folder as vault** → select this folder.
4. **Enable community plugins:** Obsidian will warn that the vault uses community plugins → click **"Trust author and enable plugins"** (or *Settings → Community plugins → Turn on community plugins*).
5. **Install the 3 plugins** (*Settings → Community plugins → Browse*): **Dataview**, **Spaced Repetition**, **Templater**. They auto-enable (they're pre-listed in `.obsidian/community-plugins.json`).
6. **Turn on Dataview JavaScript queries:** *Settings → Dataview → **Enable JavaScript Queries** → ON*. Required for the Study Next, Progress Bars, Weakest Areas, and Random Concept dashboards.
7. **Open `Home.md`** and start exploring. 🎉

> [!tip]
> The vault ships its own settings in `.obsidian/` (graph colors, CSS snippet, plugin list, Templater folder), so once the 3 plugins are installed everything just works.

---

## 🔌 Required plugins

| Plugin | Install name | Powers |
| --- | --- | --- |
| **Dataview** | `Dataview` | All dashboards in `Dashboards/`. *(Enable "JavaScript Queries" for the interactive ones.)* |
| **Spaced Repetition** | `Spaced Repetition` | The `## Review` flashcards (`Question::Answer #flashcard`). Run *Spaced Repetition: Review flashcards* from the command palette. |
| **Templater** | `Templater` | Adding new concept notes from `_templates/Concept.md` (template folder is pre-configured). |

See **[[Recommended Plugins]]** for optional extras (Excalidraw, etc.).

These work with **no plugins** (native to Obsidian): Mermaid diagrams, callouts, wikilinks, Graph view, and Canvas.

---

## ⚙️ Settings that ship with the vault
- **Graph colors** — each category is color-coded (`.obsidian/graph.json`). If they ever vanish (e.g. you reset graph settings), run `python3 _source/21_graph_colors.py` from the vault folder and reopen the Graph view.
- **CSS theme snippet** — `vault-theme` (category-colored tags, themed callouts, nicer tables). Confirm it's on under *Settings → Appearance → CSS snippets*.
- **Theme** — the vault references the community **"Things"** theme, but it's **optional**: any theme (including the default) works fine; the `vault-theme` snippet provides the colors regardless.
- **Templater** — its template folder is preset to `_templates`.

---

## 📚 How to use it
- **Browse:** start at **`Home.md`**, dip into a category Map of Content, or open a visual roadmap in `Roadmaps/` (Canvas).
- **Study:** as you learn a concept, change its `status:` from `new` → `learning` → `learned`. The **Dashboards** update automatically, and **`Dashboards/Study Next`** recommends what to learn based on prerequisites you've completed.
- **Drill:** run *Spaced Repetition: Review flashcards* to quiz yourself.
- **Visualize:** open **Graph view** to see the colored web, or the Canvas roadmaps for guided paths.
- **Extend:** add a new note with the Templater template (`_templates/Concept.md`).

---

## 🛠️ For maintainers (regenerating / extending)
The `_source/` folder holds the **reproducible build pipeline** — Python scripts that generate the vault from `Software_Engineering_Reference.xlsx`. See **`_source/README.md`** for the run order. Requires `python3` + `openpyxl`. (The external-link checker, `14_check_urls.py`, needs internet access.) If you're only here to *learn*, you can ignore `_source/` entirely.

---

## 📄 License & credits
Licensed under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)** — see [`LICENSE`](LICENSE). You're free to share and adapt it, with credit.

Concepts were generated and enriched from `Software_Engineering_Reference.xlsx`. Learn-more links were sourced from public documentation.
