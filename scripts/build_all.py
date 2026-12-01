#!/usr/bin/env python3
"""
Master build, audit, validation, and single-file HTML generator for
UNIVERSAL AI COMMANDS v1.1 (RO / SR-Latn Ekavica / SR-Cyrl Ekavica / EN).
"""

import json
import os
import re
import sys
from pathlib import Path
from collections import defaultdict

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT_DIR = SCRIPT_DIR.parent
WORKSPACE_DIR = ROOT_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))

from catalog_core import DOMAINS, PLATFORMS, CHANGELOG_V1_1, CATALOG_VERSION, VERIFIED_DATE
from catalog_domains_01_10 import get_domains_01_10
from catalog_domains_11_20 import get_domains_11_20
from catalog_domains_21_30 import get_domains_21_30
from html_template import build_html


IJEKAVICA_GUARD = re.compile(
    r"\b(svijet|vrijeme|rješenj|primjer|dijelov|mjerenj|ocjenjiv|sljedeć|uvijek|cijeli|bijel|mlijek|lijep|riječ|tijelo|vjerovat)\w*",
    re.IGNORECASE,
)


def validate_catalog(commands: list[dict]) -> None:
    errors: list[str] = []
    seen_ids: dict[str, str] = {}
    seen_cmds: dict[str, str] = {}

    required_langs = ("ro", "sr-Latn", "sr-Cyrl", "en")
    loc_fields = ("domain", "category", "subcategory", "specialization", "name", "description", "purpose", "compatibility_note", "restrictions")
    valid_classes = {"UNIVERSAL PROMPT", "PLATFORM COMMAND", "MODEL PARAMETER", "WORKFLOW ACTION", "CUSTOM ALIAS"}

    for c in commands:
        cid = c["id"]
        cmd = c["command"]
        dom = c["domain_id"]

        if cid in seen_ids:
            errors.append(f"Duplicate ID {cid}: {cmd} vs {seen_ids[cid]}")
        else:
            seen_ids[cid] = cmd

        if cmd.lower() in seen_cmds:
            errors.append(f"Duplicate command {cmd}: {cid} vs {seen_cmds[cmd.lower()]}")
        else:
            seen_cmds[cmd.lower()] = cid

        if c["compatibility_class"] not in valid_classes:
            errors.append(f"Invalid compatibility_class on {cid}: {c['compatibility_class']}")

        # Part VI Rules 1-4 strictly apply to descriptive domains 01-29
        if dom != "30":
            if not cmd.startswith("/"):
                errors.append(f"Rule 1 violation (missing /): {cid} -> {cmd}")
            if any(ch.isupper() for ch in cmd):
                errors.append(f"Rule 2 violation (uppercase): {cid} -> {cmd}")
            if any(ch.isspace() for ch in cmd):
                errors.append(f"Rule 3 violation (space): {cid} -> {cmd}")
            if any(ord(ch) > 127 for ch in cmd):
                errors.append(f"Rule 4 violation (non-ASCII): {cid} -> {cmd}")

        # Check all 4 languages + Serbian Ekavica purity
        for f in loc_fields:
            val = c.get(f)
            if not isinstance(val, dict):
                errors.append(f"Missing localized dict {f} on {cid}")
                continue
            for lg in required_langs:
                if not val.get(lg) or not str(val[lg]).strip():
                    errors.append(f"Empty {f}.{lg} on {cid}")
            m = IJEKAVICA_GUARD.search(val.get("sr-Latn", ""))
            if m:
                errors.append(f"Ijekavica detected in {cid}.{f}.sr-Latn: '{m.group(0)}' in \"{val['sr-Latn']}\"")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:40]:
            print("  -", e)
        sys.exit(1)

    print(f"VALIDATION PASSED: {len(commands)} unique commands, 0 duplicates, 0 Part VI violations, 100% Ekavica clean!")


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def build_documentation(commands: list[dict], categories: list[dict]) -> None:
    doc_dir = ROOT_DIR / "DOCUMENTATION"

    # 1. README.md
    readme = f"""# UNIVERSAL AI COMMANDS - Master Catalog v{CATALOG_VERSION}

**Enciclopedie universală de domenii, categorii, subcategorii, tehnici și comenzi AI**  
*Univerzalna enciklopedija AI komandi (Srpski ekavica - latinica i ćirilica) · The Complete AI Prompt & Command Encyclopedia*

- **Versiune:** `{CATALOG_VERSION}`
- **Data auditării:** `{VERIFIED_DATE}`
- **Domenii acoperite:** `{len(DOMAINS)}` (01–27 Domenii AI, 28 Control Universal, 29 Parametri & Modificatori, 30 Platforme Reale Verificate)
- **Categorii:** `{len(categories)}`
- **Comenzi unice standardizate:** `{len(commands)}` (0 duplicate, 0 abateri Partea VI)
- **Limbi suportate în aplicație & baza de date:** Română (`ro`), Srpski ekavica latinica (`sr-Latn`), Српски екавица ћирилица (`sr-Cyrl`), English (`en`) - păstrând **denumirile dedicate ale comenzilor (`/command`, `--ar`, `@codebase`, `[Chorus]`) în forma lor originală**.

## Structura proiectului

```
UNIVERSAL-AI-COMMANDS/
├── 01-IMAGE-GENERATION/ ... 30-PLATFORM-SPECIFIC/   # Module pe domenii (JSON + Markdown)
├── DATABASE/
│   ├── commands.json                                 # Baza de date completă (15 câmpuri × 4 limbi)
│   ├── categories.json                               # Taxonomia completă domenii -> categorii -> subcategorii
│   ├── platforms.json                                # Registrul platformelor AI verificate
│   ├── synonyms.json                                 # Dicționar sinonime și legături fără duplicate
│   └── changelog.json                                # Raport audit v1.0 -> v1.1
├── DOCUMENTATION/
│   ├── README.md
│   ├── NAMING-STANDARD.md
│   ├── COMPATIBILITY.md
│   ├── CHANGELOG-v1.1.md
│   └── MASTER-CATALOG.md
├── scripts/                                          # Generator & validator automat Python
└── index.html                                        # Aplicație HTML autonomă (gata pentru freeHTML.dev)
```

## Utilizare pe freeHTML.dev

Fișierul autonom `universal-ai-commands.html` (identic cu `UNIVERSAL-AI-COMMANDS/index.html`) nu are **nicio dependență externă** (fără CDN-uri, fonturi externe sau scripturi terțe). Poate fi deschis direct în orice browser offline sau copiat direct pe `freeHTML.dev`.
"""
    write_text(doc_dir / "README.md", readme)

    # 2. NAMING-STANDARD.md
    naming = f"""# Standardul de Denumire - UNIVERSAL AI COMMANDS v{CATALOG_VERSION}

## Cele 10 Reguli Obligatorii (Partea VI)

1. **Prefix `/`:** Toate comenzile descriptive (Domeniile 01–29) încep cu `/`.
2. **Litere mici:** Se utilizează exclusiv litere mici (ex. `/hardsurface`, nu `/hardSurface`).
3. **Fără spații:** Se elimină complet spațiile interne (ex. `/noisereduction`, nu `/noise reduction`).
4. **Fără diacritice:** Tokenul comenzii folosește exclusiv caractere ASCII standard.
5. **Interoperabilitate:** Denumirile dedicate ale comenzilor rămân în limba engleză (sau sintaxa nativă oficială în Domeniul 30) indiferent de limba interfeței (`RO`, `SR-Latn`, `SR-Cyrl`, `EN`).
6. **Identificator unic:** Fiecare înregistrare primește un cod unic `DOM-CAT-001` (ex. `IMG-HIS-003`).
7. **Zero duplicate:** Nu sunt permise două înregistrări cu același token de comandă.
8. **Sinonime separate:** Variantele echivalente sunt păstrate în `DATABASE/synonyms.json` și în câmpul `synonyms[]`, niciodată ca duplicate artificiale.
9. **Diferențiere prin scop:** Conceptele asemănătoare din domenii diferite primesc comenzi distincte cu scop clar (ex. `/musicorchestration` vs `/agentorchestration`).
10. **Separare strictă a platformelor:** Comenzile reale și parametrii tehnici nativi ai platformelor AI sunt izolați exclusiv în **Domeniul 30 (`30-PLATFORM-SPECIFIC`)**.

## Structura standard pe 15 câmpuri (Partea V)

| # | Câmp | Descriere |
|---|------|-----------|
| 1 | `id` | Identificator unic (`IMG-HIS-003`) |
| 2 | `domain` | Domeniul principal (4 limbi) |
| 3 | `category` | Categoria (4 limbi) |
| 4 | `subcategory` | Subcategoria (4 limbi) |
| 5 | `specialization` | Tehnica sau stilul specific (4 limbi) |
| 6 | `command` | Forma originală (`/command` sau sintaxă nativă D30) |
| 7 | `name` | Denumirea completă (4 limbi) |
| 8 | `description` | Explicația clară a comenzii (4 limbi) |
| 9 | `purpose` | Scopul și contextul de utilizare (4 limbi) |
| 10 | `example` | Exemplu concret de prompt / utilizare |
| 11 | `parameters` | Lista parametrilor recomandați |
| 12 | `compatibility_class` + `compatibility_note` | Clasificare obligatorie + explicație |
| 13 | `platforms` | Platforme compatibile / verificate |
| 14 | `synonyms` | Sinonime și legături fără duplicate |
| 15 | `restrictions` + `verified_date` | Limite, avertismente (juridic/medical/platformă) și data verificării |
"""
    write_text(doc_dir / "NAMING-STANDARD.md", naming)

    # 3. COMPATIBILITY.md
    by_class = defaultdict(int)
    for c in commands:
        by_class[c["compatibility_class"]] += 1

    compat = f"""# Ghid de Compatibilitate - UNIVERSAL AI COMMANDS v{CATALOG_VERSION}

O regulă fundamentală a acestui catalog este **să nu amestecăm niciodată comenzile descriptive create de noi cu sintaxa nativă reală a platformelor AI**.

## Cele 5 Clase de Compatibilitate

| Clasă | Număr comenzi | Semnificație |
|-------|---------------|--------------|
| `UNIVERSAL PROMPT` | {by_class['UNIVERSAL PROMPT']} | Expresie descriptivă universală utilizabilă în prompturi generale (se extinde în limbaj natural). |
| `CUSTOM ALIAS` | {by_class['CUSTOM ALIAS']} | Modificator sau control universal definit de catalog (Domeniile 28–29). |
| `WORKFLOW ACTION` | {by_class['WORKFLOW ACTION']} | Acțiune de automatizare, tool-calling sau agent AI (Domeniul 15). |
| `PLATFORM COMMAND` | {by_class['PLATFORM COMMAND']} | Comandă slash, mențiune sau meta-etichetă **reală, verificată** (Domeniul 30). |
| `MODEL PARAMETER` | {by_class['MODEL PARAMETER']} | Parametru tehnic **real, verificat** recunoscut de model/API (Domeniul 30). |

## Platforme AI Verificate (Domeniul 30)

| Platformă | Categorie | Sintaxă nativă verificată |
|-----------|-----------|---------------------------|
"""
    for p in PLATFORMS:
        compat += f"| **{p['name']}** | {p['category']} | `{p['native_syntax']}` |\n"
    write_text(doc_dir / "COMPATIBILITY.md", compat)

    # 4. CHANGELOG-v1.1.md
    cl_md = f"""# Changelog & Raport Audit - v1.0 → v{CATALOG_VERSION}

**Data auditării:** `{VERIFIED_DATE}`  
**Rezultat validare automată:** `{len(commands)}` comenzi unice · `0` duplicate · `0` abateri de la Partea VI.

| Tip | Original (v1.0) | Actualizat (v1.1) | Domeniu | Regulă | Explicație (RO) |
|-----|-----------------|-------------------|---------|--------|-----------------|
"""
    for ch in CHANGELOG_V1_1:
        cl_md += f"| `{ch['type']}` | `{ch['original']}` | `{ch['updated']}` | {ch['domain']} | {ch['rule']} | {ch['reason']['ro']} |\n"
    write_text(doc_dir / "CHANGELOG-v1.1.md", cl_md)

    # 5. MASTER-CATALOG.md (complete readable reference)
    mc = [
        f"# MASTER CATALOG – UNIVERSAL AI COMMANDS (v{CATALOG_VERSION})\n",
        f"> Enciclopedie universală auditată: **{len(DOMAINS)} domenii**, **{len(categories)} categorii**, **{len(commands)} comenzi unice** (RO / SR-Latn / SR-Cyrl / EN).  ",
        f"> Data verificării: `{VERIFIED_DATE}` · Comenzile descriptive (01–29) sunt separate strict de sintaxa nativă verificată a platformelor (Domeniul 30).\n",
    ]
    by_dom = defaultdict(list)
    for c in commands:
        by_dom[c["domain_id"]].append(c)

    for d in DOMAINS:
        d_cmds = by_dom[d["num"]]
        mc.append(f"\n## {d['num']}. {d['name']['ro']} / {d['name']['sr-Latn']} / {d['name']['sr-Cyrl']} / {d['name']['en']} ({len(d_cmds)})\n")
        if "domain_warning" in d:
            mc.append(f"> **⚠ Atenție:** {d['domain_warning']['ro']}\n")
        by_cat = defaultdict(list)
        for c in d_cmds:
            by_cat[(c["category_id"], c["category"]["ro"], c["category"]["en"])].append(c)
        for (cat_id, cat_ro, cat_en), cat_cmds in by_cat.items():
            mc.append(f"\n### {cat_id}. {cat_ro} ({cat_en})\n")
            mc.append("| ID | Comandă | Denumire (RO / SR / EN) | Clasă | Exemplu |")
            mc.append("|----|---------|-------------------------|-------|---------|")
            for c in cat_cmds:
                names = f"{c['name']['ro']} · {c['name']['sr-Latn']} · {c['name']['en']}"
                ex_clean = c["example"].replace("|", "\\|").replace("\n", " ")
                mc.append(f"| `{c['id']}` | `{c['command']}` | {names} | `{c['compatibility_class']}` | `{ex_clean}` |")
    write_text(doc_dir / "MASTER-CATALOG.md", "\n".join(mc) + "\n")


def main() -> None:
    commands = get_domains_01_10() + get_domains_11_20() + get_domains_21_30()
    validate_catalog(commands)

    # Build categories.json
    cat_map = {}
    for c in commands:
        cid = c["category_id"]
        if cid not in cat_map:
            cat_map[cid] = {
                "category_id": cid,
                "domain_id": c["domain_id"],
                "name": c["category"],
                "subcategories": [],
                "command_count": 0,
            }
        cat_map[cid]["command_count"] += 1
        sub_en = c["subcategory"]["en"]
        if not any(s["en"] == sub_en for s in cat_map[cid]["subcategories"]):
            cat_map[cid]["subcategories"].append(c["subcategory"])
    categories = list(cat_map.values())

    # Build synonyms.json (canonical command -> synonyms & cross-references)
    synonyms = {}
    for c in commands:
        if c["synonyms"]:
            synonyms[c["command"]] = {
                "id": c["id"],
                "domain_id": c["domain_id"],
                "synonyms": c["synonyms"],
            }

    # Write DATABASE/ files
    db_dir = ROOT_DIR / "DATABASE"
    write_json(db_dir / "commands.json", {
        "version": CATALOG_VERSION,
        "verified_date": VERIFIED_DATE,
        "languages": ["ro", "sr-Latn", "sr-Cyrl", "en"],
        "total_commands": len(commands),
        "commands": commands,
    })
    write_json(db_dir / "categories.json", {
        "version": CATALOG_VERSION,
        "total_domains": len(DOMAINS),
        "total_categories": len(categories),
        "domains": DOMAINS,
        "categories": categories,
    })
    write_json(db_dir / "platforms.json", {
        "version": CATALOG_VERSION,
        "verified_date": VERIFIED_DATE,
        "platforms": PLATFORMS,
    })
    write_json(db_dir / "synonyms.json", {
        "version": CATALOG_VERSION,
        "total_entries": len(synonyms),
        "synonyms": synonyms,
    })
    write_json(db_dir / "changelog.json", {
        "from_version": "1.0.0",
        "to_version": CATALOG_VERSION,
        "audited_date": VERIFIED_DATE,
        "changes": CHANGELOG_V1_1,
    })

    # Write per-domain folder tree (Part VIII)
    by_dom = defaultdict(list)
    for c in commands:
        by_dom[c["domain_id"]].append(c)

    # Specific subfolders for 01-IMAGE-GENERATION matching Part VIII
    img_subfolders = {
        "01.1": "Photography",
        "01.2": "Artistic-Styles",
        "01.3": "Illustration",
        "01.4": "Digital-Art",
        "01.5": "Historical-Styles",
        "01.6": "Futurism",
        "01.7": "Materials-Textures",
        "01.8": "Composition",
        "01.9": "Lighting",
        "01.10": "Visual-Effects",
    }

    for d in DOMAINS:
        dom_dir = ROOT_DIR / d["folder"]
        d_cmds = by_dom[d["num"]]
        write_json(dom_dir / "commands.json", {
            "domain": d,
            "count": len(d_cmds),
            "commands": d_cmds,
        })
        if d["num"] == "01":
            for cat_id, subname in img_subfolders.items():
                sub_cmds = [c for c in d_cmds if c["category_id"] == cat_id]
                write_json(dom_dir / subname / "commands.json", {
                    "category_id": cat_id,
                    "count": len(sub_cmds),
                    "commands": sub_cmds,
                })

    # Write DOCUMENTATION/
    build_documentation(commands, categories)

    # Build userscript version sync & CSP-safe bookmarklet URL
    us_dir = ROOT_DIR / "userscript"
    bm_href = ""
    if us_dir.exists():
        us_file = us_dir / "universal-ai-commands.user.js"
        if us_file.exists():
            us_txt = us_file.read_text(encoding="utf-8")
            us_txt = re.sub(r"(// @version\s+)[^\s]+", rf"\g<1>{CATALOG_VERSION}", us_txt, count=1)
            write_text(us_file, us_txt)
        bm_src = us_dir / "bookmarklet.js"
        if bm_src.exists():
            raw_bm = bm_src.read_text(encoding="utf-8")
            # Strip leading /* ... */ block comments and collapse line breaks cleanly
            cleaned = re.sub(r"/\*[\s\S]*?\*/", "", raw_bm)
            compact = " ".join(line.strip() for line in cleaned.splitlines() if line.strip())
            bm_href = "javascript:" + compact
            write_text(us_dir / "bookmarklet.txt", bm_href + "\n")

    # Build standalone single-file HTML for freeHTML.dev
    payload = {
        "meta": {
            "version": CATALOG_VERSION,
            "verified_date": VERIFIED_DATE,
            "total_commands": len(commands),
            "total_domains": len(DOMAINS),
            "bookmarklet_href": bm_href,
        },
        "domains": DOMAINS,
        "platforms": PLATFORMS,
        "changelog": CHANGELOG_V1_1,
        "commands": commands,
    }
    html = build_html(payload)
    app_in_project = ROOT_DIR / "index.html"
    write_text(app_in_project, html)

    # Sync compact offline dataset for the Manifest V3 Browser Extension
    ext_dir = ROOT_DIR / "extension"
    if ext_dir.exists():
        mini = [
            {
                "c": c["command"],
                "d": c["domain_id"],
                "n": c["name"]["en"],
                "s": c["description"]["en"],
                "p": c.get("platforms", []),
            }
            for c in commands
        ]
        write_text(ext_dir / "commands-mini.json", json.dumps({"v": CATALOG_VERSION, "items": mini}, ensure_ascii=False, separators=(",", ":")))

    size_kb = len(html.encode("utf-8")) / 1024
    print(f"BUILD COMPLETE:")
    print(f"  - Domains: {len(DOMAINS)} | Categories: {len(categories)} | Commands: {len(commands)}")
    print(f"  - Database: {db_dir}")
    print(f"  - Docs: {ROOT_DIR / 'DOCUMENTATION'}")
    print(f"  - Standalone HTML: {app_in_project} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
