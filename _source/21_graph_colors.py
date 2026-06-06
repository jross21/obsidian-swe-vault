#!/usr/bin/env python3
"""Restore the graph-view color groups in .obsidian/graph.json.

Re-applies per-category node colors (matching the tag-pill colors in
vault-theme.css) without disturbing any other graph settings the user has
tuned. Re-run anytime the graph gets reset.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
GRAPH = os.path.join(VAULT, ".obsidian", "graph.json")

GROUPS = [
    ("tag:#home", 0xE45756),
    ("tag:#moc", 0xF2CF5B),
    ("tag:#core-concepts", 0x4C78A8),
    ("tag:#programming-languages", 0xF58518),
    ("tag:#runtimes-build", 0xE45756),
    ("tag:#frontend", 0x72B7B2),
    ("tag:#backend", 0x54A24B),
    ("tag:#databases", 0xEECA3B),
    ("tag:#architecture", 0xB279A2),
    ("tag:#dev-tooling", 0xFF9DA6),
    ("tag:#sdlc", 0x9D755D),
]

cfg = json.load(open(GRAPH)) if os.path.exists(GRAPH) else {}
cfg["colorGroups"] = [{"query": q, "color": {"a": 1, "rgb": rgb}} for q, rgb in GROUPS]
json.dump(cfg, open(GRAPH, "w"), indent=2)

print(f"colorGroups restored: {len(GROUPS)} groups")
for q, rgb in GROUPS:
    print(f"  {q:34s} #{rgb:06X}")
print(f"preserved settings: scale={cfg.get('scale')}, "
      f"centerStrength={cfg.get('centerStrength')}, repelStrength={cfg.get('repelStrength')}")
