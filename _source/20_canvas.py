#!/usr/bin/env python3
"""Phase K: generate Obsidian Canvas (.canvas) learning roadmaps.

Each path is a curated, ordered sequence of notes laid out in a grid with
arrows connecting consecutive steps — a visual guided path. Plus a top-level
roadmap linking Home + the category MOCs + the path canvases.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
data = json.load(open(os.path.join(HERE, "concepts.json")))
CATS = data["categories"]
ROADMAPS = "Roadmaps"
os.makedirs(os.path.join(VAULT, ROADMAPS), exist_ok=True)

# filename -> relative path; alias resolver
path_of = {c["filename"]: f"{c['folder']}/{c['filename']}.md" for c in data["concepts"]}
resolve = {c["filename"].lower(): c["filename"] for c in data["concepts"]}
for c in data["concepts"]:
    for a in c["aliases"]:
        resolve.setdefault(a.lower(), c["filename"])
for k, v in data["alias_map"].items():
    resolve.setdefault(k.lower(), v)

def fpath(name):
    fn = resolve.get(name.lower())
    return (fn, path_of[fn]) if fn in path_of else (None, None)

CARD_W, CARD_H, GAP_X, GAP_Y, COLS = 250, 110, 90, 70, 4

def grid_canvas(title, ordered_names):
    nodes, edges = [], []
    nodes.append({"id": "title", "type": "text", "text": f"# {title}",
                  "x": 0, "y": -120, "width": 420, "height": 60})
    prev = None
    placed = 0
    for name in ordered_names:
        fn, p = fpath(name)
        if not fn:
            continue
        col = placed % COLS
        row = placed // COLS
        # serpentine so the path reads left→right then right→left
        x = (COLS - 1 - col if row % 2 else col) * (CARD_W + GAP_X)
        y = row * (CARD_H + GAP_Y)
        nid = f"n{placed}"
        nodes.append({"id": nid, "type": "file", "file": p,
                      "x": x, "y": y, "width": CARD_W, "height": CARD_H})
        if prev is not None:
            edges.append({"id": f"e{placed}", "fromNode": prev, "toNode": nid,
                          "fromSide": "right" if row % 2 == 0 else "left",
                          "toSide": "left" if row % 2 == 0 else "right"})
        prev = nid
        placed += 1
    out = {"nodes": nodes, "edges": edges}
    open(os.path.join(VAULT, ROADMAPS, f"{title}.canvas"), "w").write(json.dumps(out, indent=2))
    return placed

PATHS = {
    "DSA Path": ["Variable", "Data type", "Data structure", "Array", "Linked list", "Stack",
        "Queue", "Deque", "Hash map", "Hash set", "Tree", "Binary tree", "Heap",
        "Priority queue", "Graph", "Big-O notation", "Time complexity", "Space complexity",
        "Binary search", "Sorting algorithm", "Quicksort", "Merge sort", "Recursion",
        "Backtracking", "Divide and conquer", "Dynamic programming", "Memoization",
        "Breadth-first search", "Depth-first search", "Dijkstra's algorithm",
        "Topological sort", "Union-Find"],
    "Backend & Distributed Path": ["Client-server model", "HTTP", "REST API", "JSON", "Server",
        "IP address", "Port", "DNS", "TCP", "UDP", "Socket", "OSI model", "Load balancer",
        "Reverse proxy", "Caching", "Database", "SQL", "Replication", "Sharding", "Partitioning",
        "CAP theorem", "Consistency", "Eventual consistency", "Consensus algorithm", "Raft",
        "Quorum", "Message queue", "Event-driven architecture", "Microservices"],
    "System Design Path": ["Scalability", "Horizontal vs vertical scaling", "Load balancer",
        "Caching", "CDN", "Database", "Replication", "Sharding", "Message queue",
        "Event-driven architecture", "Monolith", "Microservices", "API gateway", "Rate limiting",
        "Circuit breaker", "CAP theorem", "Consistency", "High availability",
        "Single point of failure", "Observability", "Distributed tracing"],
    "Web Path": ["HTML", "CSS", "JavaScript", "DOM", "Browser", "HTTP", "Frontend", "Backend",
        "Full-stack", "Component", "React", "Props", "State management", "Virtual DOM", "SPA",
        "SSR", "Routing", "REST API", "Responsive design", "Accessibility", "Progressive Web App"],
}

summary = {}
for title, names in PATHS.items():
    summary[title] = grid_canvas(title, names)

# ---- top-level Learning Roadmap (Home + MOCs + path canvases) ----------------
nodes, edges = [], []
nodes.append({"id": "home", "type": "file", "file": "Home.md",
              "x": 0, "y": 0, "width": 280, "height": 130})
y = -((len(CATS) - 1) * (CARD_H + 30)) // 2
for i, cat in enumerate(CATS):
    nid = f"moc{i}"
    nodes.append({"id": nid, "type": "file", "file": f"00 Maps of Content/{cat['moc']}.md",
                  "x": 460, "y": y + i * (CARD_H + 30), "width": 280, "height": CARD_H})
    edges.append({"id": f"em{i}", "fromNode": "home", "toNode": nid, "fromSide": "right", "toSide": "left"})
for j, title in enumerate(PATHS):
    nid = f"path{j}"
    nodes.append({"id": nid, "type": "file", "file": f"{ROADMAPS}/{title}.canvas",
                  "x": -360, "y": -150 + j * (CARD_H + 30), "width": 300, "height": CARD_H})
    edges.append({"id": f"ep{j}", "fromNode": nid, "toNode": "home", "fromSide": "right", "toSide": "left"})
open(os.path.join(VAULT, ROADMAPS, "Learning Roadmap.canvas"), "w").write(json.dumps({"nodes": nodes, "edges": edges}, indent=2))

# ---- link roadmaps from Home -------------------------------------------------
home = os.path.join(VAULT, "Home.md")
txt = open(home).read()
if "Learning Roadmap.canvas" not in txt:
    link_line = ("- [[Roadmaps/Learning Roadmap.canvas|Learning Roadmap]] (Canvas) · "
                 "[[Roadmaps/DSA Path.canvas|DSA]] · [[Roadmaps/Backend & Distributed Path.canvas|Backend]] · "
                 "[[Roadmaps/System Design Path.canvas|System Design]] · [[Roadmaps/Web Path.canvas|Web]] — visual roadmaps.")
    txt = txt.replace("- [[Recommended Plugins]] — unlock flashcards & dashboards.",
                      "- [[Recommended Plugins]] — unlock flashcards & dashboards.\n" + link_line)
    open(home, "w").write(txt)

print("canvas roadmaps written:")
for t, n in summary.items():
    print(f"  {t}: {n} nodes")
print("  Learning Roadmap: hub + MOCs + paths")
