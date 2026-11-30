# Changelog & Raport Audit - v1.0 → v1.1.0

**Data auditării:** `2026-11-30`  
**Rezultat validare automată:** `1012` comenzi unice · `0` duplicate · `0` abateri de la Partea VI.

| Tip | Original (v1.0) | Actualizat (v1.1) | Domeniu | Regulă | Explicație (RO) |
|-----|-----------------|-------------------|---------|--------|-----------------|
| `syntax_space` | `/noise reduction` | `/noisereduction` | 04 | Regula 3 (Fără spații) | Eliminat spațiul intern conform Regulii 3 din Partea VI; forma veche păstrată ca sinonim. |
| `syntax_space` | `/nature sounds` | `/naturesounds` | 04 | Regula 3 (Fără spații) | Eliminat spațiul intern conform Regulii 3 din Partea VI. |
| `syntax_space` | `/affiliate marketing` | `/affiliatemarketing` | 13 | Regula 3 (Fără spații) | Eliminat spațiul intern conform Regulii 3 din Partea VI. |
| `syntax_space` | `/cite sources` | `/citesources` | 28 | Regula 3 (Fără spații) | Eliminat spațiul intern conform Regulii 3 din Partea VI. |
| `syntax_case` | `/hardSurface` | `/hardsurface` | 08 | Regula 2 (Doar litere mici) | Convertit complet la litere mici conform Regulii 2 din Partea VI. |
| `syntax_case` | `/speakerNotes` | `/speakernotes` | 27 | Regula 2 (Doar litere mici) | Convertit complet la litere mici conform Regulii 2 din Partea VI. |
| `typo` | `/unitest` | `/unittest` | 05 | Regula 5 (Corectitudine EN) | Corectată eroarea de tastare din /unitest în /unittest. |
| `syntax_hyphen` | `/birds-eye-view, /worms-eye-view` | `/birdseyeview, /wormseyeview` | 01 | Regula 5 (Uniformitate lexicală) | Uniformizate fără cratime pentru consistență cu restul catalogului; variantele cu cratime sunt păstrate în sinonime. |
| `duplicate` | `/closeup (01.1 & 01.8)` | `/macrocloseup (01.1) + /closeup (01.8)` | 01 | Regulile 7 & 9 (Fără duplicate / diferențiere prin scop) | Păstrat /closeup în 01.8 (Compoziție și încadrare); în 01.1 (Macro) diferențiat ca /macrocloseup cu legătură de sinonim. |
| `duplicate` | `/futuristicarchitecture (01.6 & 09.1)` | `/scifiarchitecture (01.6) + /futuristicarchitecture (09.1)` | 01 / 09 | Regulile 7 & 9 (Diferențiere prin scop) | Separat conceptul artistic sci-fi (/scifiarchitecture, 01.6) de proiectarea arhitecturală (/futuristicarchitecture, 09.1). |
| `duplicate` | `/datavisualization (06.4 & 10.2)` | `/editorialdataviz (06.4) + /datavisualization (10.2)` | 06 / 10 | Regulile 7 & 9 (Diferențiere prin scop) | Păstrat /datavisualization în 10.2 (Data Science); în 06.4 (Design editorial) diferențiat ca /editorialdataviz. |
| `duplicate` | `/factcheck (03.5, 11.1 & 28.4)` | `/textverification (03.5), /sourceverification (11.1), /factcheck (28.4)` | 03 / 11 / 28 | Regulile 7 & 9 (Fără duplicate) | Păstrat /factcheck ca comandă universală de control (28.4); diferențiate variantele specifice de text (03.5) și cercetare (11.1). |
| `duplicate` | `/executivesummary (03.3 & 28.1)` | `/executivebrief (03.3) + /executivesummary (28.1)` | 03 / 28 | Regulile 7 & 9 (Fără duplicate) | Păstrat /executivesummary în 28.1 (Control universal de detaliu); în 03.3 (Comunicare profesională) diferențiat ca /executivebrief. |
| `duplicate` | `/bulletpoints (03.5 & 28.3)` | `/structuredbullets (03.5) + /bulletpoints (28.3)` | 03 / 28 | Regulile 7 & 9 (Fără duplicate) | Păstrat /bulletpoints în 28.3 (Format universal); în 03.5 diferențiat ca /structuredbullets pentru rezumare editorială. |
| `duplicate` | `/emailmarketing (03.4 & 13.2)` | `/marketingemailcopy (03.4) + /emailmarketing (13.2)` | 03 / 13 | Regulile 7 & 9 (Diferențiere prin scop) | Separat copywriting-ul de email (/marketingemailcopy, 03.4) de strategia de campanie (/emailmarketing, 13.2). |
| `duplicate` | `/productdescription (03.4 & 19.1)` | `/productcopy (03.4) + /productdescription (19.1)` | 03 / 19 | Regulile 7 & 9 (Diferențiere prin scop) | Păstrat /productdescription în 19.1 (E-Commerce); în 03.4 (Copywriting) diferențiat ca /productcopy. |
| `duplicate` | `/subtitletranslation (03.6 & 18.1)` | `/captionlocalization (03.6) + /subtitletranslation (18.1)` | 03 / 18 | Regulile 7 & 9 (Diferențiere prin scop) | Păstrat /subtitletranslation în 18.1 (Traducere); în 03.6 diferențiat ca /captionlocalization pentru adaptare text/video. |
| `duplicate` | `/classification (10.3 & 11.4)` | `/classification (10.3) + /knowledgeclassification (11.4)` | 10 / 11 | Regulile 7 & 9 (Diferențiere prin scop) | Separat clasificarea algoritmică ML (/classification, 10.3) de clasificarea cunoștințelor (/knowledgeclassification, 11.4). |
| `duplicate` | `/automation (05.6 & 15.1)` | `/devopsautomation (05.6) + /automation (15.1)` | 05 / 15 | Regulile 7 & 9 (Diferențiere prin scop) | Păstrat /automation în 15.1 (Automatizare AI); în 05.6 (DevOps) diferențiat ca /devopsautomation. |
| `duplicate` | `/orchestration (04.2 & 15.2)` | `/musicorchestration (04.2) + /agentorchestration (15.2)` | 04 / 15 | Regulile 7 & 9 (Eliminare ambiguitate) | Eliminată ambiguitatea dintre orchestrația muzicală (/musicorchestration) și orchestrarea agenților AI (/agentorchestration); /orchestration păstrat ca sinonim. |
| `duplicate` | `/markdown & /json (27.3 & 28.3)` | `/markdown, /json (27.3) + /markdownoutput, /jsonoutput (28.3)` | 27 / 28 | Regulile 7 & 9 (Aliniere cu /htmloutput) | Păstrate /markdown și /json ca formate de conversie documente (27.3); aliniate în 28.3 ca /markdownoutput și /jsonoutput (identic cu /htmloutput). |
| `addition` | `- (lipsește în schița v1.0)` | `Domeniul 30 – 30-PLATFORM-SPECIFIC (54 comenzi reale verificate)` | 30 | Regula 10 & Secțiunea 33 (Separare strictă) | Adăugat Domeniul 30 cu sintaxă reală verificată (Midjourney, Stable Diffusion, ChatGPT, Claude/Claude Code, Cursor, GitHub Copilot, Suno/Udio, Runway/Kling, Perplexity), separat strict de comenzile descriptive. |
