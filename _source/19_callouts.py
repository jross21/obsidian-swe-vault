#!/usr/bin/env python3
"""Phase J: restyle concept notes with Obsidian callouts (native, no plugin).

Converts the one-liner and the prose/list sections into callouts, leaving
What-it-is, Example (code), Diagram (mermaid), Related concepts, and
Connections as plain markdown. Idempotent: once a heading is converted to a
callout the heading is gone, so re-runs are no-ops.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))

# heading -> (callout type, collapsed?, title)
# NOTE: '## Review' is intentionally NOT converted — flashcards must stay plain
# so the Spaced Repetition plugin parses 'Question::Answer #flashcard' correctly.
TARGET = {
    "## Why it matters": ("tip", False, "Why it matters"),
    "## Common pitfalls": ("warning", False, "Common pitfalls"),
    "## Learn more": ("info", True, "Learn more"),
}
STOP = ("## ", "---")


def convert(text):
    lines = text.split("\n")
    out = []
    i, n = 0, len(lines)
    seen_heading = False
    oneliner_done = False
    changed = False
    while i < n:
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("## "):
            seen_heading = True
        # already-converted one-liner callout: mark done so its body isn't re-wrapped
        if (not oneliner_done and not seen_heading and line.startswith("> [!")):
            oneliner_done = True
            out.append(line)
            i += 1
            continue
        # one-liner: first '> ' before any heading, not already a callout
        if (not oneliner_done and not seen_heading and line.startswith("> ")
                and not line.startswith("> [!")):
            out.append("> [!abstract] In a nutshell")
            out.append("> " + line[2:])
            oneliner_done = True
            changed = True
            i += 1
            continue
        if stripped in TARGET:
            typ, fold, title = TARGET[stripped]
            out.append(f"> [!{typ}]{'-' if fold else ''} {title}")
            changed = True
            i += 1
            body = []
            while i < n:
                b = lines[i]
                bs = b.strip()
                if bs.startswith("## ") or bs == "---":
                    break
                body.append(b)
                i += 1
            # drop trailing blank lines inside the section, then prefix
            while body and body[-1].strip() == "":
                body.pop()
            for b in body:
                out.append(">" if b.strip() == "" else "> " + b)
            out.append("")  # separator after callout
            continue
        out.append(line)
        i += 1
    return "\n".join(out), changed


converted = 0
for c in data["concepts"]:
    path = os.path.join(VAULT, c["folder"], c["filename"] + ".md")
    if not os.path.exists(path):
        continue
    text = open(path).read()
    new, changed = convert(text)
    if changed and new != text:
        open(path, "w").write(new)
        converted += 1

print(f"notes restyled with callouts: {converted}")
