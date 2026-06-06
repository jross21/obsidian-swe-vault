#!/usr/bin/env python3
"""Phase C (part): choose which EXISTING notes should get a Mermaid diagram.

New/promoted notes already got diagrams in Phase B. This selects original
notes (is_new=False) that (a) don't already have a ## Diagram section and
(b) are the kind of concept a diagram clarifies. Writes the target list to
_source/diagram_targets.json for the diagram workflow.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))

# concepts where a picture genuinely helps: processes, structures, flows, layers
KEYWORDS = [
    "http", "request", "response", "client", "server", "rest", "api", "graphql",
    "compil", "interpret", "build", "pipeline", "ci", "cd", "deploy", "git",
    "branch", "merge", "version control", "architecture", "microservice",
    "monolith", "layer", "mvc", "event", "queue", "message", "pub", "cache",
    "load", "proxy", "dns", "network", "tcp", "protocol", "database", "sql",
    "join", "index", "normaliz", "transaction", "schema", "relational",
    "lifecycle", "sdlc", "agile", "scrum", "sprint", "waterfall", "workflow",
    "oop", "inherit", "class", "object", "polymorph", "tree", "graph", "stack",
    "queue", "list", "recursion", "thread", "process", "async", "concurren",
    "state", "dom", "render", "container", "virtual", "cloud", "scaling",
    "auth", "oauth", "token", "encryption", "tls", "handshake", "flow",
]
# concepts that are pure definitions / not diagram-worthy
SKIP = {"license", "open source", "proprietary", "readme", "documentation",
        "code style", "convention", "boilerplate", "syntax", "semantics",
        "comment", "keyword", "literal"}


def has_diagram(folder, filename):
    p = os.path.join(VAULT, folder, filename + ".md")
    if not os.path.exists(p):
        return False
    return "## Diagram" in open(p).read()


targets = []
for c in data["concepts"]:
    if c.get("is_new"):
        continue  # already has a diagram from Phase B
    fn = c["filename"]
    hay = (fn + " " + c.get("subcategory", "") + " " + " ".join(c.get("aliases", []))).lower()
    if fn.lower() in SKIP:
        continue
    if not any(k in hay for k in KEYWORDS):
        continue
    if has_diagram(c["folder"], fn):
        continue
    targets.append({"filename": fn, "folder": c["folder"]})

json.dump(targets, open(os.path.join(HERE, "diagram_targets.json"), "w"), indent=2, ensure_ascii=False)
print(f"diagram targets selected: {len(targets)}")
print("sample:", ", ".join(t["filename"] for t in targets[:25]))
