#!/usr/bin/env python3
"""Stage 1: read the SWE reference xlsx and compute all per-note metadata.

Outputs _source/concepts.json with everything later stages need:
  - concepts[]  : 258 full concept records (frontmatter + related block + seed)
  - stubs[]     : referenced-but-undefined concepts that get short notes
  - categories[]: sheet -> folder / slug / color / type mapping
  - alias_map   : lowercased variant -> canonical filename (for diagnostics)

Deterministic. No network, no LLM.
"""
import json
import re
import os
from collections import Counter, defaultdict

import openpyxl

HERE = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(HERE)
XLSX_CANDIDATES = [
    os.path.join(VAULT, "Software_Engineering_Reference.xlsx"),
    os.path.join(HERE, "Software_Engineering_Reference.xlsx"),
]
XLSX = next(p for p in XLSX_CANDIDATES if os.path.exists(p))

# ---- category mapping: sheet -> folder / slug / type / graph color -----------
CATEGORIES = [
    {"sheet": "Core Concepts & Terms",     "folder": "01 Core Concepts",            "slug": "core-concepts",        "type": "concept",  "color": 0x4C78A8, "moc": "Core Concepts (MOC)",            "short": "Core Concepts"},
    {"sheet": "Programming Languages",     "folder": "02 Programming Languages",    "slug": "programming-languages","type": "language", "color": 0xF58518, "moc": "Programming Languages (MOC)",    "short": "Programming Languages"},
    {"sheet": "Runtimes & Build Tools",    "folder": "03 Runtimes & Build Tools",   "slug": "runtimes-build",       "type": "tool",     "color": 0xE45756, "moc": "Runtimes & Build Tools (MOC)",   "short": "Runtimes & Build Tools"},
    {"sheet": "Frontend, UI & UX",         "folder": "04 Frontend, UI & UX",        "slug": "frontend",             "type": "concept",  "color": 0x72B7B2, "moc": "Frontend & UX (MOC)",            "short": "Frontend & UX"},
    {"sheet": "Backend, APIs & Servers",   "folder": "05 Backend, APIs & Servers",  "slug": "backend",              "type": "concept",  "color": 0x54A24B, "moc": "Backend & APIs (MOC)",           "short": "Backend & APIs"},
    {"sheet": "Databases & Data",          "folder": "06 Databases & Data",         "slug": "databases",            "type": "concept",  "color": 0xEECA3B, "moc": "Databases & Data (MOC)",         "short": "Databases & Data"},
    {"sheet": "Architecture & Systems",    "folder": "07 Architecture & Systems",   "slug": "architecture",         "type": "concept",  "color": 0xB279A2, "moc": "Architecture & Systems (MOC)",   "short": "Architecture & Systems"},
    {"sheet": "Dev Environment & Tooling", "folder": "08 Dev Environment & Tooling","slug": "dev-tooling",          "type": "tool",     "color": 0xFF9DA6, "moc": "Dev Environment & Tooling (MOC)","short": "Dev Environment & Tooling"},
    {"sheet": "SDLC & Practices",          "folder": "09 SDLC & Practices",         "slug": "sdlc",                 "type": "practice", "color": 0x9D755D, "moc": "SDLC & Practices (MOC)",         "short": "SDLC & Practices"},
]
CAT_BY_SHEET = {c["sheet"]: c for c in CATEGORIES}
STUB_FOLDER = "Stubs"

ILLEGAL = r'[\\/:*?"<>|#^\[\]]'  # filename-illegal on common FS + Obsidian-special

# -----------------------------------------------------------------------------
def clean_fs(name: str) -> str:
    """Make a string safe as a markdown filename (no extension)."""
    name = re.sub(ILLEGAL, " ", name)
    name = re.sub(r"\s+", " ", name).strip(" .")
    return name


def primary_name(term: str) -> str:
    """The short, graph-friendly name: text before the first '(' or '/'."""
    t = term.strip()
    t = re.split(r"\s*[\(/]", t, maxsplit=1)[0].strip()
    return clean_fs(t) or clean_fs(term)


def slugify_tag(s: str) -> str:
    s = s.strip().lower()
    s = s.replace("&", "and")
    s = re.sub(r"[^a-z0-9/]+", "-", s)
    s = re.sub(r"-+", "-", s).strip("-")
    return s or "general"


def tokens(s: str):
    return set(re.findall(r"[a-z0-9]+", s.lower()))


def variant_forms(term: str):
    """All textual ways this term might be referenced (lowercased)."""
    v = set()
    t = term.strip()
    v.add(t.lower())
    no_paren = re.sub(r"\s*\([^)]*\)", "", t).strip()
    if no_paren:
        v.add(no_paren.lower())
    for inside in re.findall(r"\(([^)]*)\)", t):
        v.add(inside.strip().lower())
    for base in (t, no_paren):
        for part in re.split(r"\s*/\s*", base):
            part = part.strip()
            if part:
                v.add(part.lower())
    return {x for x in v if x}


def first_sentence(text: str) -> str:
    if not text:
        return ""
    text = str(text).strip()
    m = re.search(r"(.+?[.!?])(\s|$)", text)
    s = m.group(1) if m else text
    return s.strip()


# ---- 1. load all rows --------------------------------------------------------
wb = openpyxl.load_workbook(XLSX, read_only=True, data_only=True)
raw = []  # list of dicts in workbook order
for cat in CATEGORIES:
    ws = wb[cat["sheet"]]
    rows = list(ws.iter_rows(values_only=True))
    for r in rows[1:]:
        if not r or len(r) < 1 or r[0] is None or not str(r[0]).strip():
            continue
        def g(i):
            return (str(r[i]).strip() if len(r) > i and r[i] is not None else "")
        raw.append({
            "term": str(r[0]).strip(),
            "subcategory": g(1),
            "what": g(2),
            "why": g(3),
            "related_raw": g(4),
            "example": g(5),
            "sheet": cat["sheet"],
        })

# ---- 2. assign filenames (resolve collisions) --------------------------------
wanted = defaultdict(list)
for rec in raw:
    wanted[primary_name(rec["term"])].append(rec)

filename_of = {}  # term -> filename
used = set()
for pname, recs in wanted.items():
    if len(recs) == 1:
        fn = pname if pname not in used else clean_fs(recs[0]["term"])
        filename_of[recs[0]["term"]] = fn
        used.add(fn)
    else:
        # collision on primary name: fall back to the full cleaned term
        for rec in recs:
            fn = clean_fs(rec["term"])
            i = 2
            base = fn
            while fn in used:
                fn = f"{base} ({rec['sheet'].split()[0]})" if i == 2 else f"{base} {i}"
                i += 1
            filename_of[rec["term"]] = fn
            used.add(fn)

all_filenames = set(filename_of.values())

# ---- 3. build alias map (variant -> canonical filename) ----------------------
alias_map = {}            # lowercased variant -> filename
soft_aliases = defaultdict(set)  # filename -> {extra alias display names}

for rec in raw:
    fn = filename_of[rec["term"]]
    for v in variant_forms(rec["term"]):
        alias_map.setdefault(v, fn)

# token-index of concept terms for soft (subset) matching
term_token_index = [(rec["term"], filename_of[rec["term"]], tokens(rec["term"])) for rec in raw]


def resolve_ref(ref: str):
    """Return (filename, kind) where kind in {exact, soft, stub}."""
    key = ref.strip().lower()
    if key in alias_map:
        return alias_map[key], "exact"
    rt = tokens(ref)
    if rt:
        supersets = [(t, fn, tt) for (t, fn, tt) in term_token_index if rt <= tt]
        if len(supersets) == 1:  # unambiguous -> treat as alias of that concept
            return supersets[0][1], "soft"
    return None, "stub"


# ---- 4. first pass: collect glosses + decide stubs ---------------------------
def_first = {}  # filename -> first sentence of its definition
for rec in raw:
    def_first[filename_of[rec["term"]]] = first_sentence(rec["what"])

stub_refs = Counter()          # stub display name -> count
stub_category_votes = defaultdict(Counter)  # stub key -> Counter(sheet)

for rec in raw:
    if not rec["related_raw"]:
        continue
    for ref in [p.strip() for p in rec["related_raw"].replace(";", ",").split(",") if p.strip()]:
        fn, kind = resolve_ref(ref)
        if kind == "soft":
            soft_aliases[fn].add(ref.strip())
        elif kind == "stub":
            stub_refs[ref.strip()] += 1
            stub_category_votes[ref.strip().lower()][rec["sheet"]] += 1

# de-duplicate stub display names that map to the same primary filename
stub_records = {}  # stub filename -> record
for disp, cnt in stub_refs.items():
    fn = primary_name(disp)
    fn = clean_fs(fn)
    if not fn:
        continue
    # if this name is actually a variant of an existing concept, skip (shouldn't happen)
    if disp.strip().lower() in alias_map:
        continue
    if fn in all_filenames:
        # collides with a real concept's filename -> alias it instead
        soft_aliases[fn].add(disp.strip())
        alias_map.setdefault(disp.strip().lower(), fn)
        continue
    rec = stub_records.setdefault(fn, {"filename": fn, "names": set(), "count": 0, "votes": Counter()})
    rec["names"].add(disp.strip())
    rec["count"] += cnt
    rec["votes"].update(stub_category_votes.get(disp.strip().lower(), {}))

# register stub filenames + their variants into the alias map
for fn, rec in stub_records.items():
    for disp in list(rec["names"]) + [fn]:
        for v in variant_forms(disp):
            alias_map.setdefault(v, fn)
    all_filenames.add(fn)

# ---- 5. assemble concept records --------------------------------------------
def build_aliases(term, fn):
    al = set()
    for v in variant_forms(term):
        al.add(v)
    al.discard(fn.lower())
    # add nicely-cased display variants
    out = set()
    no_paren = re.sub(r"\s*\([^)]*\)", "", term).strip()
    candidates = {term.strip(), no_paren}
    for inside in re.findall(r"\(([^)]*)\)", term):
        candidates.add(inside.strip())
    for part in re.split(r"\s*/\s*", term):
        candidates.add(part.strip())
    for part in re.split(r"\s*/\s*", no_paren):
        candidates.add(part.strip())
    for c in candidates:
        c = c.strip()
        if c and c != fn and c.lower() != fn.lower():
            out.add(c)
    # soft aliases assigned to this filename
    for extra in soft_aliases.get(fn, set()):
        if extra and extra != fn:
            out.add(extra)
    # never let an alias shadow a *different* note's filename
    out = {a for a in out if a not in (all_filenames - {fn})}
    return sorted(out, key=str.lower)


def yaml_list(items):
    return "[" + ", ".join('"' + i.replace('"', "'") + '"' for i in items) + "]"


concepts = []
for idx, rec in enumerate(raw):
    cat = CAT_BY_SHEET[rec["sheet"]]
    fn = filename_of[rec["term"]]
    aliases = build_aliases(rec["term"], fn)
    sub_slug = slugify_tag(rec["subcategory"]) if rec["subcategory"] else "general"
    tags = [f"{cat['slug']}/{sub_slug}", f"type/{cat['type']}"]

    # related block (resolved links + gloss)
    related_items = []
    seen_targets = set()
    for ref in [p.strip() for p in rec["related_raw"].replace(";", ",").split(",") if p.strip()]:
        target, kind = resolve_ref(ref)
        if target is None:
            target = primary_name(ref)
        if target == fn or target in seen_targets:
            continue
        seen_targets.add(target)
        gloss = def_first.get(target, "")
        line = f"- [[{target}]]" + (f" — {gloss}" if gloss else "")
        related_items.append(line)
    related_block = ""
    if related_items:
        related_block = "## Related concepts\n" + "\n".join(related_items) + "\n"

    fm = "\n".join([
        "---",
        f'title: "{rec["term"].replace(chr(34), chr(39))}"',
        f"aliases: {yaml_list(aliases)}",
        f"tags: {yaml_list(tags)}",
        f'category: "{rec["sheet"]}"',
        f'sub-category: "{rec["subcategory"]}"' if rec["subcategory"] else "sub-category: \"\"",
        "---",
    ])

    footer = f"*Part of [[{cat['moc']}|{cat['short']}]]*"
    concepts.append({
        "index": idx,
        "term": rec["term"],
        "filename": fn,
        "title": rec["term"],
        "aliases": aliases,
        "category": rec["sheet"],
        "category_slug": cat["slug"],
        "subcategory": rec["subcategory"],
        "folder": cat["folder"],
        "moc_file": cat["moc"],
        "moc_short": cat["short"],
        "tags": tags,
        "frontmatter_block": fm,
        "related_raw": rec["related_raw"],
        "related_block": related_block,
        "footer": footer,
        "seed": {"what": rec["what"], "why": rec["why"], "example": rec["example"]},
    })

# ---- 6. assemble stub records ------------------------------------------------
stubs = []
for fn, rec in sorted(stub_records.items(), key=lambda kv: -kv[1]["count"]):
    sheet = rec["votes"].most_common(1)[0][0] if rec["votes"] else "Core Concepts & Terms"
    cat = CAT_BY_SHEET[sheet]
    aliases = sorted({n for n in rec["names"] if n != fn}, key=str.lower)
    aliases = [a for a in aliases if a not in (all_filenames - {fn})]
    tags = [cat["slug"], "stub"]
    fm = "\n".join([
        "---",
        f'title: "{fn}"',
        f"aliases: {yaml_list(aliases)}" if aliases else "aliases: []",
        f"tags: {yaml_list(tags)}",
        'status: stub',
        "---",
    ])
    stubs.append({
        "filename": fn,
        "title": fn,
        "names": sorted(rec["names"]),
        "aliases": aliases,
        "category": sheet,
        "tags": tags,
        "frontmatter_block": fm,
        "ref_count": rec["count"],
    })

# ---- 7. write output ---------------------------------------------------------
out = {
    "vault": VAULT,
    "categories": CATEGORIES,
    "stub_folder": STUB_FOLDER,
    "concepts": concepts,
    "stubs": stubs,
    "alias_map": alias_map,
}
out_path = os.path.join(HERE, "concepts.json")
with open(out_path, "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

# ---- 8. summary --------------------------------------------------------------
total_refs = sum(len([p for p in c["related_raw"].replace(";", ",").split(",") if p.strip()]) for c in concepts)
print(f"concepts        : {len(concepts)}")
print(f"stubs           : {len(stubs)}")
print(f"alias map size  : {len(alias_map)}")
print(f"related refs    : {total_refs}")
print(f"output          : {out_path}")
print()
print("sample concept record (Function):")
for c in concepts:
    if c["filename"].lower().startswith("function"):
        print(json.dumps({k: c[k] for k in ("filename", "aliases", "tags", "folder")}, ensure_ascii=False, indent=2))
        print("RELATED BLOCK:\n" + c["related_block"])
        break
print("top stubs:", ", ".join(f"{s['filename']}({s['ref_count']})" for s in stubs[:15]))
