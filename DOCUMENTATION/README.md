# UNIVERSAL AI COMMANDS - Master Catalog v1.3.0

**Enciclopedie universală de domenii, categorii, subcategorii, tehnici și comenzi AI**  
*Univerzalna enciklopedija AI komandi (Srpski ekavica - latinica i ćirilica) · The Complete AI Prompt & Command Encyclopedia*

- **Versiune:** `1.3.0`
- **Data auditării:** `2026-11-30`
- **Domenii acoperite:** `30` (01–27 Domenii AI, 28 Control Universal, 29 Parametri & Modificatori, 30 Platforme Reale Verificate)
- **Categorii:** `139`
- **Comenzi unice standardizate:** `1034` (0 duplicate, 0 abateri Partea VI)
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
