#!/usr/bin/env python3
"""Phase B: merge new concepts + promote stubs into concepts.json.

Run AFTER 01_extract.py + 10_schema.py (it reads their concepts.json). It is
designed to run on a freshly-extracted base, so the canonical rebuild is:
    python3 01_extract.py && python3 10_schema.py && python3 11_extend.py

- Adds curated additions (additions.json) as full concept records.
- Promotes the remaining stub records into full concept records.
- Dedupes against existing concepts using ONLY the full term, the primary name,
  and acronym parentheticals (so descriptive parentheticals like
  "(data structure)" don't cause false collisions).
- Cleans aliases so none shadow another note's filename.
- Recomputes the alias map and regenerates MOCs / Home; deletes old Stubs/ files.
"""
import json
import os
import re
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
CJSON = os.path.join(HERE, "concepts.json")
data = json.load(open(CJSON))
additions = json.load(open(os.path.join(HERE, "additions.json")))["additions"]
CATS = data["categories"]
CAT_BY_SHEET = {c["sheet"]: c for c in CATS}
MAPS = "00 Maps of Content"
STUB_FOLDER = data["stub_folder"]
ILLEGAL = r'[\\/:*?"<>|#^\[\]]'

# ---- helpers ----------------------------------------------------------------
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
    if term.strip().lower() != fn.lower():
        out.add(term.strip())
    for inside in re.findall(r"\(([^)]*)\)", term):
        if acronymish(inside.strip()):
            out.add(inside.strip())
    for part in re.split(r"\s*/\s*", re.sub(r"\s*\([^)]*\)", "", term).strip()):
        part = part.strip()
        if part and part.lower() != fn.lower():
            out.add(part)
    return out

def dedup_keys(term):
    keys = {term.strip().lower(), primary_name(term).lower()}
    for inside in re.findall(r"\(([^)]*)\)", term):
        if acronymish(inside.strip()):
            keys.add(inside.strip().lower())
    return {k for k in keys if k}

def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"

ADVANCED = ["concurrency","parallel","thread","process","memory management","garbage collection","pointer","microservice","kubernetes","distributed","sharding","replication","event loop","closure","bytecode","jit","virtual machine","cap theorem","idempoten","message queue","orchestrat","dependency injection","consensus","eventual consistency","race condition","deadlock","load balanc","recursion","monad","immutab","neural network","dynamic programming","serverless","auto-scaling","observability","big-o","time complexity","space complexity"]
BEGINNER = ["stack","queue","set","port","ip address","dataset","prompt","model","dom","latency"]
def level_for(fn, subcat, cat_slug, aliases):
    hay = " ".join([fn]+list(aliases)+[subcat]).lower()
    if any(k in hay for k in ADVANCED): return "advanced"
    if cat_slug == "core-concepts" and subcat.lower() == "fundamentals": return "beginner"
    if fn.lower() in BEGINNER: return "beginner"
    return "intermediate"

TOPICS = {
    "web": ["html","css","javascript","typescript","react","vue","angular","dom","browser","frontend","http","rest","api","spa","ssr","url","web","jsx","node","accessibility","single-page","server-side"],
    "security": ["security","auth","encrypt","tls","ssl","oauth","jwt","xss","csrf","injection","firewall","vulnerab","token","secret","password","permission","privilege","salting","cors"],
    "data": ["database","sql","nosql","query","index","schema","table","relational","transaction","acid","sharding","replication","normaliz","connection pool","dataset","data structure","graph","tree","stack","queue","heap","trie","linked list"],
    "performance": ["performance","caching","latency","optimiz","scal","throughput","bandwidth","load","complexity","big-o"],
    "devops": ["docker","container","kubernetes","ci/cd","deploy","pipeline","cloud","infrastructure","terraform","serverless","observability","monitoring","logging","devops","canary","blue-green","auto-scaling","feature flag"],
    "testing": ["test","tdd","unit","integration","debug","mock","qa"],
    "ai": ["machine learning","neural","model","llm","language model","embedding","dataset","inference","training","prompt"],
    "architecture": ["architecture","microservice","monolith","event-driven","message queue","distributed","design pattern","mvc","singleton","factory","observer","strategy","pub","cap theorem","idempoten","rate limit","gateway"],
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
    sub_slug = slugify_tag(subcat) if subcat else "general"
    topics = topics_for(fn, subcat, aliases)
    tags = [f"{cat['slug']}/{sub_slug}", f"type/{cat['type']}"] + topics
    lvl = level_for(fn, subcat, cat["slug"], aliases)
    return {
        "term": term, "filename": fn, "title": term, "aliases": aliases,
        "category": sheet, "category_slug": cat["slug"], "subcategory": subcat,
        "folder": cat["folder"], "moc_file": cat["moc"], "moc_short": cat["short"],
        "tags": tags, "level": lvl, "status": "new", "topics": topics,
        "frontmatter_block": fm_for(term, fn, aliases, sheet, subcat, tags, lvl),
        "related_raw": "", "related_block": "",
        "footer": f"*Part of [[{cat['moc']}|{cat['short']}]]*",
        "seed": {"what": what, "why": "", "example": ""}, "is_new": True,
    }

# ---- existing name sets -----------------------------------------------------
existing_keys = set()
for c in data["concepts"]:
    existing_keys.add(c["filename"].lower())
    for a in c["aliases"]:
        existing_keys.add(a.lower())
used_filenames = {c["filename"].lower() for c in data["concepts"]}

stub_keys = {}
for s in data["stubs"]:
    for k in variant_forms(s["filename"]) | {a.lower() for a in s["aliases"]}:
        stub_keys[k] = s

# ---- additions --------------------------------------------------------------
new_records, replaced_stubs, skipped = [], set(), []
addition_keys = set()
for add in additions:
    dk = dedup_keys(add["term"])
    if dk & existing_keys:
        skipped.append(add["term"]); continue
    rec = build_record(add["term"], add["category"], add["subcategory"], add["what"])
    if rec["filename"].lower() in used_filenames:
        skipped.append(add["term"] + " (filename clash)"); continue
    for k in dk:
        if k in stub_keys:
            replaced_stubs.add(stub_keys[k]["filename"])
    new_records.append(rec)
    used_filenames.add(rec["filename"].lower())
    existing_keys |= dk
    addition_keys |= dk
    addition_keys.add(rec["filename"].lower())

# ---- promote remaining stubs ------------------------------------------------
def stub_oneliner(fn):
    p = os.path.join(VAULT, STUB_FOLDER, fn + ".md")
    if os.path.exists(p):
        for line in open(p):
            if line.startswith("> "):
                return line[2:].strip()
    return ""

promoted = []
for s in data["stubs"]:
    keys = variant_forms(s["filename"]) | {a.lower() for a in s["aliases"]}
    if s["filename"] in replaced_stubs or (keys & addition_keys):
        continue
    sheet = s.get("category") if s.get("category") in CAT_BY_SHEET else "Core Concepts & Terms"
    rec = build_record(s["filename"], sheet, "More concepts", stub_oneliner(s["filename"]))
    rec["aliases"] = sorted(set(rec["aliases"]) | set(s.get("aliases", [])), key=str.lower)
    promoted.append(rec)
    used_filenames.add(rec["filename"].lower())

# ---- commit -----------------------------------------------------------------
data["concepts"].extend(new_records)
data["concepts"].extend(promoted)
data["stubs"] = []

# alias shadow cleanup + frontmatter rebuild for new records
all_fn = {c["filename"] for c in data["concepts"]}
for c in data["concepts"]:
    if not c.get("is_new"):
        continue
    c["aliases"] = sorted({a for a in c["aliases"] if a not in (all_fn - {c["filename"]})}, key=str.lower)
    c["frontmatter_block"] = fm_for(c["term"], c["filename"], c["aliases"], c["category"], c["subcategory"], c["tags"], c["level"])

for i, c in enumerate(data["concepts"]):
    c["index"] = i

alias_map = {}
for c in data["concepts"]:
    for v in variant_forms(c["filename"]) | {a.lower() for a in c["aliases"]}:
        alias_map.setdefault(v, c["filename"])
data["alias_map"] = alias_map
json.dump(data, open(CJSON, "w"), indent=2, ensure_ascii=False)

# ---- delete old stub files + index ------------------------------------------
deleted = 0
if os.path.isdir(os.path.join(VAULT, STUB_FOLDER)):
    for f in os.listdir(os.path.join(VAULT, STUB_FOLDER)):
        if f.endswith(".md"):
            os.remove(os.path.join(VAULT, STUB_FOLDER, f)); deleted += 1
idx = os.path.join(VAULT, MAPS, "More Concepts (stubs).md")
if os.path.exists(idx):
    os.remove(idx)

# ---- regenerate MOCs + Home -------------------------------------------------
def first_sentence(t):
    if not t: return ""
    m = re.search(r"(.+?[.!?])(\s|$)", t.strip()); return (m.group(1) if m else t.strip()).strip()
def write(relpath, content):
    p = os.path.join(VAULT, relpath); os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(content.rstrip() + "\n")

by_cat = OrderedDict((c["sheet"], []) for c in CATS)
for c in data["concepts"]:
    by_cat[c["category"]].append(c)
for cat in CATS:
    items = by_cat[cat["sheet"]]
    groups = OrderedDict()
    for c in items:
        groups.setdefault(c["subcategory"] or "General", []).append(c)
    lines = ["---", f'title: "{cat["short"]} (MOC)"', "tags: [moc]",
             f'category: "{cat["sheet"]}"', "---", "", f"# {cat['short']}", "",
             f"> Map of Content for the **{cat['sheet']}** category — {len(items)} concepts.", "",
             "Back to [[Home]] · Browse the others from there.", ""]
    for sub, cs in groups.items():
        lines.append(f"## {sub}")
        for c in sorted(cs, key=lambda x: x["filename"].lower()):
            gloss = first_sentence(c["seed"]["what"])
            lines.append(f"- [[{c['filename']}]]" + (f" — {gloss}" if gloss else ""))
        lines.append("")
    write(os.path.join(MAPS, f"{cat['moc']}.md"), "\n".join(lines))

total = len(data["concepts"])
home = ["---", 'title: "Home"', "tags: [home]", "---", "",
        "# 🧭 Software & Engineering — Knowledge Vault", "",
        f"> A plain-English, interlinked map of **{total} concepts** across coding, building, and the SDLC. "
        "Follow the `[[links]]`, open **Graph view**, or track your progress in the [[Progress|dashboards]].", "",
        "## Start here",
        "- [[Start Here — Learning Path]] — a guided order if you're new.",
        "- [[Progress]] · [[By Difficulty]] · [[Browse by Topic]] · [[All Concepts]] — dashboards.",
        "- [[Recommended Plugins]] — unlock flashcards & dashboards.", "", "## The map"]
for cat in CATS:
    home.append(f"- [[{cat['moc']}|{cat['short']}]] · {len(by_cat[cat['sheet']])} concepts")
home += ["", "## How to use this vault",
         "- **Browse** a Map of Content, then dive into any concept.",
         "- **Follow** the *Related concepts* at the bottom of every note to wander the web.",
         "- **Study** with the `## Review` flashcards (Spaced Repetition plugin) and track `status:` in [[Progress]].",
         "- **Visualize** with Graph view — each category has its own color.", "",
         "---", "*Generated from `Software_Engineering_Reference.xlsx` (in `_source/`).*"]
write("Home.md", "\n".join(home))

print(f"additions added   : {len(new_records)}")
print(f"stubs promoted    : {len(promoted)}")
print(f"stub files deleted: {deleted}")
print(f"skipped (real dupes): {len(skipped)}")
print(f"  -> {skipped}")
print(f"TOTAL concepts now: {len(data['concepts'])}")
print(f"to GENERATE (is_new): {sum(1 for c in data['concepts'] if c.get('is_new'))}")
