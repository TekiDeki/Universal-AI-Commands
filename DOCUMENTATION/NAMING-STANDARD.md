# Standardul de Denumire - UNIVERSAL AI COMMANDS v1.1.0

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
