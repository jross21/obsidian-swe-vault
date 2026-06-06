#!/usr/bin/env python3
"""Phase E: scaffold comparison / cheat-sheet notes.

Creates the "10 Comparisons & Cheat Sheets" folder + its MOC, links it from
Home, and writes comparisons_spec.json (filename, folder, frontmatter, footer,
the two concepts to compare) for the comparison-writing workflow.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
FOLDER = "10 Comparisons & Cheat Sheets"
MOC = "Comparisons & Cheat Sheets (MOC)"
MAPS = "00 Maps of Content"

# (title, left note, right note, topic tag, level)
COMPARISONS = [
    ("SQL vs NoSQL", "SQL", "NoSQL database", "data", "intermediate"),
    ("REST vs GraphQL", "REST API", "GraphQL", "web", "intermediate"),
    ("Monolith vs Microservices", "Monolith", "Microservices", "architecture", "advanced"),
    ("TCP vs UDP", "TCP", "UDP", "performance", "intermediate"),
    ("Compiled vs Interpreted", "Compiler", "Interpreter", None, "beginner"),
    ("Stack vs Queue", "Stack", "Queue", "data", "beginner"),
    ("Container vs Virtual machine", "Container", "Virtual machine", "devops", "intermediate"),
    ("Array vs Linked list", "Array", "Linked list", "data", "intermediate"),
    ("Frontend vs Backend", "Frontend", "Backend", "web", "beginner"),
    ("Library vs Framework", "Library", "Framework", None, "beginner"),
    ("Git vs GitHub", "Git", "GitHub", None, "beginner"),
    ("OOP vs Functional programming", "Object-oriented programming", "Functional programming", None, "intermediate"),
    ("Agile vs Waterfall", "Agile", "Waterfall", None, "beginner"),
    ("Relational vs NoSQL databases", "Relational database", "NoSQL database", "data", "intermediate"),
    ("Unit vs Integration testing", "Unit test", "Integration test", "testing", "intermediate"),
]

ILLEGAL = r'[\\/:*?"<>|#^\[\]]'
def clean_fs(s):
    return re.sub(r"\s+", " ", re.sub(ILLEGAL, " ", s)).strip(" .")

os.makedirs(os.path.join(VAULT, FOLDER), exist_ok=True)

spec = []
for title, left, right, topic, level in COMPARISONS:
    fn = clean_fs(title)
    tags = ["comparison", "type/comparison"] + ([f"topic/{topic}"] if topic else [])
    fm = "\n".join(["---", f'title: "{title}"',
                    f'tags: [{", ".join(chr(34)+t+chr(34) for t in tags)}]',
                    "status: new", f"level: {level}", "---"])
    footer = f"*A cheat sheet · part of [[{MOC}|Comparisons]]*"
    spec.append({"filename": fn, "folder": FOLDER, "title": title,
                 "left": left, "right": right,
                 "frontmatter": fm, "footer": footer})

json.dump(spec, open(os.path.join(HERE, "comparisons_spec.json"), "w"), indent=2, ensure_ascii=False)

# MOC
lines = ["---", f'title: "{MOC}"', "tags: [moc]", "---", "", "# ⚖️ Comparisons & Cheat Sheets", "",
         "> Side-by-side breakdowns of concepts people mix up. Great for quick review.", "",
         "Back to [[Home]].", ""]
for s in spec:
    lines.append(f"- [[{s['filename']}]] — [[{s['left']}]] vs [[{s['right']}]]")
open(os.path.join(VAULT, MAPS, f"{MOC}.md"), "w").write("\n".join(lines) + "\n")

# link from Home
home = os.path.join(VAULT, "Home.md")
if os.path.exists(home):
    txt = open(home).read()
    if MOC not in txt:
        txt = txt.replace("- [[Acronym Glossary]] — every acronym, linked.",
                          "- [[Acronym Glossary]] — every acronym, linked.\n- [[" + MOC + "|Comparisons & Cheat Sheets]] — side-by-side breakdowns.")
        open(home, "w").write(txt)

print(f"comparison specs written: {len(spec)}")
print("folder + MOC created; Home linked")
