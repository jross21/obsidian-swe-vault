#!/usr/bin/env python3
"""Phase E (part): build an Acronym Glossary from concepts.json.

Collects every acronym (from terms like "API (Application Programming
Interface)" and acronym aliases) and links it to its note. Also links the
glossary from Home.
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))
MAPS = "00 Maps of Content"


def acronymish(s):
    core = s.strip()
    if not (1 <= len(core) <= 7) or not re.match(r"^[A-Za-z0-9/+.\-]+$", core):
        return False
    alpha = [c for c in core if c.isalpha()]
    if any(c.isdigit() for c in core) and alpha:      # a11y, i18n, S3, P2P
        return True
    return len(alpha) >= 2 and all(c.isupper() for c in alpha)  # API, AWS, TCP/IP, .NET


rows = {}  # acronym -> (expansion, filename)
for c in data["concepts"]:
    term, fn = c["term"], c["filename"]
    # acronym inside parentheses with an expansion
    for inside in re.findall(r"\(([^)]*)\)", term):
        inside = inside.strip()
        if acronymish(inside):
            expansion = re.sub(r"\s*\([^)]*\)", "", term).strip()
            rows.setdefault(inside, (expansion, fn))
    # filename itself an acronym (e.g. API, HTTP, DNS, JWT)
    if acronymish(fn):
        rows.setdefault(fn, ("", fn))
    # acronym aliases
    for a in c["aliases"]:
        if acronymish(a):
            expansion = c["term"] if a.lower() != c["term"].lower() else ""
            expansion = re.sub(r"\s*\([^)]*\)", "", expansion).strip()
            rows.setdefault(a, (expansion, fn))

lines = ["---", 'title: "Acronym Glossary"', "tags: [moc]", "---", "",
         "# 🔤 Acronym Glossary", "",
         f"> {len(rows)} acronyms used across the vault, each linked to its full note.", "",
         "Back to [[Home]].", "",
         "| Acronym | Stands for | Note |",
         "| --- | --- | --- |"]
for ac in sorted(rows, key=str.lower):
    expansion, fn = rows[ac]
    link = f"[[{fn}]]"
    lines.append(f"| **{ac}** | {expansion or '—'} | {link} |")

out = os.path.join(VAULT, MAPS, "Acronym Glossary.md")
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, "w").write("\n".join(lines) + "\n")

# link from Home (insert under the dashboards bullet if not already present)
home_path = os.path.join(VAULT, "Home.md")
if os.path.exists(home_path):
    txt = open(home_path).read()
    if "Acronym Glossary" not in txt:
        txt = txt.replace(
            "- [[Recommended Plugins]] — unlock flashcards & dashboards.",
            "- [[Recommended Plugins]] — unlock flashcards & dashboards.\n- [[Acronym Glossary]] — every acronym, linked.",
        )
        open(home_path, "w").write(txt)

print(f"acronym glossary written: {len(rows)} entries")
print("sample:", ", ".join(list(sorted(rows))[:12]))
