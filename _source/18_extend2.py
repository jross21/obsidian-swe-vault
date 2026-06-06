#!/usr/bin/env python3
"""Phase I: merge additions2.json (round-3 concepts) into concepts.json.

Same engine as 11_extend.py but: reads additions2.json, marks new records
is_new2=True (so only these get generated), no stub promotion. Dedupes
acronym-aware against ALL existing concepts. Recomputes alias map, regenerates
MOCs / Home.
"""
import json
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
CJSON = os.path.join(HERE, "concepts.json")
data = json.load(open(CJSON))
additions = json.load(open(os.path.join(HERE, "additions2.json")))["additions"]
CATS = data["categories"]
CAT_BY_SHEET = {c["sheet"]: c for c in CATS}
MAPS = "00 Maps of Content"
ILLEGAL = r'[\\/:*?"<>|#^\[\]]'

def clean_fs(name):
    return re.sub(r"\s+", " ", re.sub(ILLEGAL, " ", name)).strip(" .")
def primary_name(term):
    t = re.split(r"\s*[\(/]", term.strip(), maxsplit=1)[0].strip()
    return clean_fs(t) or clean_fs(term)
def slugify_tag(s):
    s = s.strip().lower().replace("&", "and")
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9/]+", "-", s)).strip("-") or "general"
def variant_forms(term):
    v = set(); t = term.strip(); v.add(t.lower())
    np = re.sub(r"\s*\([^)]*\)", "", t).strip()
    if np: v.add(np.lower())
    for inside in re.findall(r"\(([^)]*)\)", t): v.add(inside.strip().lower())
    for base in (t, np):
        for part in re.split(r"\s*/\s*", base):
            if part.strip(): v.add(part.strip().lower())
    return {x for x in v if x}
def acronymish(s):
    return bool(re.match(r"^[A-Za-z0-9/+.]{1,6}$", s)) and (any(c.isupper() for c in s) or any(c.isdigit() for c in s))
def clean_aliases(term, fn):
    out = set()
    if term.strip().lower() != fn.lower(): out.add(term.strip())
    for inside in re.findall(r"\(([^)]*)\)", term):
        if acronymish(inside.strip()): out.add(inside.strip())
    for part in re.split(r"\s*/\s*", re.sub(r"\s*\([^)]*\)", "", term).strip()):
        part = part.strip()
        if part and part.lower() != fn.lower(): out.add(part)
    return out
def dedup_keys(term):
    keys = {term.strip().lower(), primary_name(term).lower()}
    for inside in re.findall(r"\(([^)]*)\)", term):
        if acronymish(inside.strip()): keys.add(inside.strip().lower())
    return {k for k in keys if k}
def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"

ADVANCED = ["concurrency","parallel","thread","mutex","semaphore","deadlock","race condition","atomic","kernel","virtual memory","paging","scheduler","consensus","raft","paxos","quorum","eventual consistency","two-phase","saga","crdt","split-brain","leader election","sharding","partition","cqrs","event sourcing","domain-driven","hexagonal","clean architecture","circuit breaker","bulkhead","service mesh","backpropagation","transformer","attention","gradient descent","reinforcement","b-tree","red-black","avl","bloom filter","skip list","dijkstra","topological","union-find","backtracking","ownership","generics","currying","isolation level","two's complement","endianness","osi model","mtls","public key","asymmetric"]
BEGINNER = ["binary number","hexadecimal","ascii","unicode","enum","struct","socket","packet","subnet"]
def level_for(fn, subcat, cat_slug, aliases):
    hay = " ".join([fn]+list(aliases)+[subcat]).lower()
    if any(k in hay for k in ADVANCED): return "advanced"
    if fn.lower() in BEGINNER: return "beginner"
    return "intermediate"

TOPICS = {
    "web": ["http","socket","osi","spa","ssr","dom","frontend","web","cors","csp"],
    "security": ["encrypt","tls","mtls","rbac","owasp","csp","ddos","certificate","pki","auth","attack","privilege","public key","asymmetric","symmetric"],
    "data": ["database","sql","oltp","olap","index","schema","table","lake","warehouse","partition","stored procedure","materialized","foreign key","denormaliz","time-series","graph database","kafka","stream","batch"],
    "performance": ["cache","latency","throughput","load","scal","complexity","backoff"],
    "devops": ["gitops","sla","slo","sli","error budget","chaos","tracing","deployment","delivery","runbook","postmortem","service mesh","sidecar"],
    "testing": ["test","bdd","mocking","coverage","regression","fuzz","property-based","pyramid"],
    "ai": ["learning","gradient","backpropagation","transformer","attention","fine-tuning","retrieval","token","overfit","underfit","feature engineering","hyperparameter","agent","hallucination","classification","regression"],
    "architecture": ["architecture","pattern","solid","cqrs","event sourcing","domain-driven","microservice","mesh","sidecar","circuit breaker","bulkhead","consensus","distributed","saga","raft","paxos","quorum","coupling","cohesion"],
}
def topics_for(fn, subcat, aliases):
    hay = " "+" ".join([fn]+list(aliases)+[subcat]).lower()+" "
    return [f"topic/{t}" for t,kws in TOPICS.items() if any(k in hay for k in kws)]

def fm_for(term, fn, aliases, sheet, subcat, tags, lvl):
    return "\n".join(["---", f'title: "{term.replace(chr(34), chr(39))}"',
                      f"aliases: {yaml_list(aliases)}", f"tags: {yaml_list(tags)}",
                      f'category: "{sheet}"', f'sub-category: "{subcat}"',
                      "status: new", f"level: {lvl}", "---"])

def build_record(term, sheet, subcat, what):
    cat = CAT_BY_SHEET[sheet]
    fn = primary_name(term)
    aliases = sorted(clean_aliases(term, fn), key=str.lower)
    topics = topics_for(fn, subcat, aliases)
    tags = [f"{cat['slug']}/{slugify_tag(subcat)}", f"type/{cat['type']}"] + topics
    lvl = level_for(fn, subcat, cat["slug"], aliases)
    return {"term": term, "filename": fn, "title": term, "aliases": aliases,
            "category": sheet, "category_slug": cat["slug"], "subcategory": subcat,
            "folder": cat["folder"], "moc_file": cat["moc"], "moc_short": cat["short"],
            "tags": tags, "level": lvl, "status": "new", "topics": topics,
            "frontmatter_block": fm_for(term, fn, aliases, sheet, subcat, tags, lvl),
            "related_raw": "", "related_block": "",
            "footer": f"*Part of [[{cat['moc']}|{cat['short']}]]*",
            "seed": {"what": what, "why": "", "example": ""}, "is_new2": True}

existing_keys = set()
for c in data["concepts"]:
    existing_keys.add(c["filename"].lower())
    for a in c["aliases"]: existing_keys.add(a.lower())
used = {c["filename"].lower() for c in data["concepts"]}

new_records, skipped, addition_keys = [], [], set()
for add in additions:
    dk = dedup_keys(add["term"])
    if dk & existing_keys or dk & addition_keys:
        skipped.append(add["term"]); continue
    rec = build_record(add["term"], add["category"], add["subcategory"], add["what"])
    if rec["filename"].lower() in used:
        skipped.append(add["term"] + " (filename clash)"); continue
    new_records.append(rec); used.add(rec["filename"].lower())
    existing_keys |= dk; addition_keys |= dk; addition_keys.add(rec["filename"].lower())

data["concepts"].extend(new_records)
# shadow-clean aliases for new records
all_fn = {c["filename"] for c in data["concepts"]}
for c in new_records:
    c["aliases"] = sorted({a for a in c["aliases"] if a not in (all_fn - {c["filename"]})}, key=str.lower)
    c["frontmatter_block"] = fm_for(c["term"], c["filename"], c["aliases"], c["category"], c["subcategory"], c["tags"], c["level"])

for i, c in enumerate(data["concepts"]): c["index"] = i
alias_map = {}
for c in data["concepts"]:
    for v in variant_forms(c["filename"]) | {a.lower() for a in c["aliases"]}:
        alias_map.setdefault(v, c["filename"])
data["alias_map"] = alias_map
json.dump(data, open(CJSON, "w"), indent=2, ensure_ascii=False)

# regenerate MOCs + Home
def first_sentence(t):
    if not t: return ""
    m = re.search(r"(.+?[.!?])(\s|$)", t.strip()); return (m.group(1) if m else t.strip()).strip()
def write(relpath, content):
    p = os.path.join(VAULT, relpath); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content.rstrip() + "\n")
by_cat = OrderedDict((c["sheet"], []) for c in CATS)
for c in data["concepts"]: by_cat[c["category"]].append(c)
for cat in CATS:
    items = by_cat[cat["sheet"]]
    groups = OrderedDict()
    for c in items: groups.setdefault(c["subcategory"] or "General", []).append(c)
    lines = ["---", f'title: "{cat["short"]} (MOC)"', "tags: [moc]", f'category: "{cat["sheet"]}"', "---", "",
             f"# {cat['short']}", "", f"> Map of Content for the **{cat['sheet']}** category — {len(items)} concepts.", "",
             "Back to [[Home]] · Browse the others from there.", ""]
    for sub, cs in groups.items():
        lines.append(f"## {sub}")
        for c in sorted(cs, key=lambda x: x["filename"].lower()):
            g = first_sentence(c["seed"]["what"])
            lines.append(f"- [[{c['filename']}]]" + (f" — {g}" if g else ""))
        lines.append("")
    write(os.path.join(MAPS, f"{cat['moc']}.md"), "\n".join(lines))

total = len(data["concepts"])
home = ["---", 'title: "Home"', "tags: [home]", "---", "", "# 🧭 Software & Engineering — Knowledge Vault", "",
        f"> A plain-English, interlinked map of **{total} concepts** across coding, building, and the SDLC. "
        "Follow the `[[links]]`, open **Graph view** or a **Canvas roadmap**, or track progress in the [[Progress|dashboards]].", "",
        "## Start here",
        "- [[Start Here — Learning Path]] — a guided order if you're new.",
        "- [[Progress]] · [[By Difficulty]] · [[Browse by Topic]] · [[All Concepts]] · [[Prerequisite Map]] · [[Study Next]] — dashboards.",
        "- [[Acronym Glossary]] — every acronym, linked.",
        "- [[Comparisons & Cheat Sheets (MOC)|Comparisons & Cheat Sheets]] — side-by-side breakdowns.",
        "- [[Recommended Plugins]] — unlock flashcards & dashboards.", "", "## The map"]
for cat in CATS:
    home.append(f"- [[{cat['moc']}|{cat['short']}]] · {len(by_cat[cat['sheet']])} concepts")
home += ["", "## How to use this vault",
         "- **Browse** a Map of Content or a **Canvas roadmap** (in `Roadmaps/`), then dive into any concept.",
         "- **Follow** the *Related concepts* and *Connections* at the bottom of every note.",
         "- **Study** with the `## Review` flashcards (Spaced Repetition) and track `status:` in [[Progress]].",
         "- **Visualize** with Graph view — each category has its own color.", "",
         "---", "*Generated from `Software_Engineering_Reference.xlsx` (in `_source/`).*"]
write("Home.md", "\n".join(home))

print(f"new concepts added: {len(new_records)}")
print(f"skipped (dupes)   : {len(skipped)} -> {skipped}")
print(f"TOTAL concepts now: {len(data['concepts'])}")
print(f"to GENERATE (is_new2): {sum(1 for c in data['concepts'] if c.get('is_new2'))}")
