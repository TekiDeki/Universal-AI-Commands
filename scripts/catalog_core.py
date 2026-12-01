#!/usr/bin/env python3
"""
Core metadata, domain definitions (01-30), platform registry, changelog,
and quadrilingual (RO / SR-Latn Ekavica / SR-Cyrl Ekavica / EN) builders
for UNIVERSAL AI COMMANDS v1.1.
"""

from sr_translit import to_serbian_cyrillic

VERIFIED_DATE = "2026-11-30"
CATALOG_VERSION = "1.3.0"

def loc(ro: str, sr: str, en: str) -> dict:
    """Create a 4-language localized dictionary (RO, SR Ekavica Latin, SR Ekavica Cyrillic, EN)."""
    return {
        "ro": ro,
        "sr-Latn": sr,
        "sr-Cyrl": to_serbian_cyrillic(sr),
        "en": en,
    }


DOMAINS = [
    {
        "num": "01", "code": "IMG", "folder": "01-IMAGE-GENERATION", "group": "domain",
        "name": loc("Generare imagini AI", "Generisanje AI slika", "AI Image Generation"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Midjourney", "DALL-E 3", "Flux", "Stable Diffusion", "Gemini"],
    },
    {
        "num": "02", "code": "VID", "folder": "02-VIDEO-GENERATION", "group": "domain",
        "name": loc("Generare video AI", "Generisanje AI videa", "AI Video Generation"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Runway", "Sora", "Kling", "Veo"],
    },
    {
        "num": "03", "code": "TXT", "folder": "03-TEXT-GENERATION", "group": "domain",
        "name": loc("Generare text AI", "Generisanje AI teksta", "AI Text Generation"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Perplexity"],
    },
    {
        "num": "04", "code": "AUD", "folder": "04-AUDIO-MUSIC", "group": "domain",
        "name": loc("Audio și muzică AI", "AI audio i muzika", "AI Audio & Music"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Suno", "Udio", "ElevenLabs", "ChatGPT"],
    },
    {
        "num": "05", "code": "DEV", "folder": "05-PROGRAMMING", "group": "domain",
        "name": loc("Programare și dezvoltare AI", "AI programiranje i razvoj", "AI Programming & Development"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Claude", "ChatGPT", "Cursor", "GitHub Copilot", "Gemini"],
    },
    {
        "num": "06", "code": "GRF", "folder": "06-GRAPHIC-DESIGN", "group": "domain",
        "name": loc("Design grafic AI", "AI grafički dizajn", "AI Graphic Design"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Midjourney", "Flux", "DALL-E 3", "Claude", "ChatGPT"],
    },
    {
        "num": "07", "code": "UIX", "folder": "07-UI-UX", "group": "domain",
        "name": loc("UI/UX și design de produs digital", "UI/UX i dizajn digitalnih proizvoda", "AI UI/UX & Digital Product Design"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Claude", "ChatGPT", "Figma", "Midjourney"],
    },
    {
        "num": "08", "code": "3DS", "folder": "08-3D-SPATIAL-DESIGN", "group": "domain",
        "name": loc("Modelare 3D și design spațial", "3D modelovanje i prostorni dizajn", "AI 3D Modeling & Spatial Design"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Blender", "Unreal Engine", "Midjourney", "Claude", "ChatGPT"],
    },
    {
        "num": "09", "code": "ARC", "folder": "09-ARCHITECTURE", "group": "domain",
        "name": loc("Arhitectură și design interior", "Arhitektura i dizajn enterijera", "AI Architecture & Interior Design"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Midjourney", "Flux", "Stable Diffusion", "ChatGPT", "Claude"],
    },
    {
        "num": "10", "code": "DAT", "folder": "10-DATA-SCIENCE", "group": "domain",
        "name": loc("Data Science și analiză de date", "Nauka o podacima i analitika", "AI Data Science & Analytics"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Cursor"],
    },
    {
        "num": "11", "code": "RES", "folder": "11-RESEARCH-KNOWLEDGE", "group": "domain",
        "name": loc("Cercetare și cunoaștere", "Istraživanje i znanje", "AI Research & Knowledge"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Perplexity", "Claude", "ChatGPT", "Gemini"],
    },
    {
        "num": "12", "code": "BIZ", "folder": "12-BUSINESS", "group": "domain",
        "name": loc("Afaceri și management", "Biznis i menadžment", "AI Business & Management"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Notion"],
    },
    {
        "num": "13", "code": "MKT", "folder": "13-MARKETING-SEO", "group": "domain",
        "name": loc("Marketing și SEO", "Marketing i SEO", "AI Marketing & SEO"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Perplexity"],
    },
    {
        "num": "14", "code": "EDU", "folder": "14-EDUCATION", "group": "domain",
        "name": loc("Educație și E-Learning", "Obrazovanje i E-learning", "AI Education & E-Learning"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini"],
    },
    {
        "num": "15", "code": "AGT", "folder": "15-AUTOMATION-AGENTS", "group": "domain",
        "name": loc("Automatizare și agenți AI", "Automatizacija i AI agenti", "AI Automation & Agents"),
        "default_class": "WORKFLOW ACTION",
        "default_platforms": ["Claude", "ChatGPT", "Cursor", "Gemini"],
    },
    {
        "num": "16", "code": "SEC", "folder": "16-CYBERSECURITY", "group": "domain",
        "name": loc("Securitate cibernetică și confidențialitate", "Sajber bezbednost i privatnost", "AI Cybersecurity & Privacy"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Claude", "ChatGPT", "Cursor", "Gemini"],
    },
    {
        "num": "17", "code": "PRD", "folder": "17-PRODUCTIVITY", "group": "domain",
        "name": loc("Productivitate și asistență personală", "Produktivnost i lična asistencija", "AI Productivity & Personal Assistance"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Notion"],
    },
    {
        "num": "18", "code": "TRN", "folder": "18-TRANSLATION", "group": "domain",
        "name": loc("Traducere și limbaj", "Prevođenje i jezik", "AI Translation & Language"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini"],
    },
    {
        "num": "19", "code": "ECM", "folder": "19-ECOMMERCE", "group": "domain",
        "name": loc("E-Commerce și retail", "E-commerce i maloprodaja", "AI E-Commerce & Retail"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini"],
    },
    {
        "num": "20", "code": "LEG", "folder": "20-LEGAL-COMPLIANCE", "group": "domain",
        "name": loc("Juridic, conformitate și guvernanță", "Pravo, usklađenost i upravljanje", "AI Legal, Compliance & Governance"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Claude", "ChatGPT", "Gemini"],
        "domain_warning": loc(
            "Atenție: Rezultatele din domeniul juridic trebuie verificate de specialiști calificați. Comenzile nu înlocuiesc consultanța juridică.",
            "Upozorenje: Rezultate iz pravne oblasti moraju proveriti kvalifikovani stručnjaci. Komande ne zamenjuju pravni savet.",
            "Disclaimer: Legal outputs must be reviewed by qualified legal professionals. These commands do not replace formal legal advice.",
        ),
    },
    {
        "num": "21", "code": "SCI", "folder": "21-SCIENCE-ENGINEERING", "group": "domain",
        "name": loc("Știință, inginerie și industrie", "Nauka, inženjerstvo i industrija", "AI Science, Engineering & Industry"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Claude", "ChatGPT", "Gemini", "Perplexity"],
    },
    {
        "num": "22", "code": "HLT", "folder": "22-HEALTH-WELLNESS", "group": "domain",
        "name": loc("Sănătate, wellness și fitness", "Zdravlje, velnes i fitnes", "AI Health, Wellness & Fitness"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini"],
        "domain_warning": loc(
            "Atenție: Aceste comenzi sunt destinate exclusiv informării și organizării personale, nu diagnosticului sau tratamentului medical.",
            "Upozorenje: Ove komande služe isključivo za informisanje i organizaciju, ne za medicinsku dijagnozu ili lečenje.",
            "Disclaimer: These commands are strictly for education and personal planning, not medical diagnosis or treatment.",
        ),
    },
    {
        "num": "23", "code": "GAM", "folder": "23-GAMING", "group": "domain",
        "name": loc("Jocuri și divertisment interactiv", "Igre i interaktivna zabava", "AI Gaming & Interactive Entertainment"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Midjourney", "Unity", "Unreal Engine"],
    },
    {
        "num": "24", "code": "FSH", "folder": "24-FASHION-LIFESTYLE", "group": "domain",
        "name": loc("Modă, beauty și lifestyle", "Moda, lepota i stil života", "AI Fashion, Beauty & Lifestyle"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["Midjourney", "Flux", "DALL-E 3", "ChatGPT"],
    },
    {
        "num": "25", "code": "TRV", "folder": "25-TRAVEL-GEOGRAPHY", "group": "domain",
        "name": loc("Călătorii, geografie și cultură", "Putovanja, geografija i kultura", "AI Travel, Geography & Culture"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Perplexity", "Gemini"],
    },
    {
        "num": "26", "code": "AGR", "folder": "26-AGRICULTURE-ENVIRONMENT", "group": "domain",
        "name": loc("Agricultură, mediu și energie", "Poljoprivreda, životna sredina i energija", "AI Agriculture & Environment"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Perplexity"],
    },
    {
        "num": "27", "code": "DOC", "folder": "27-DOCUMENTS-PRESENTATIONS", "group": "domain",
        "name": loc("Prezentări și producție documente", "Prezentacije i izrada dokumenata", "AI Presentations & Document Production"),
        "default_class": "UNIVERSAL PROMPT",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Notion"],
    },
    {
        "num": "28", "code": "CTL", "folder": "28-UNIVERSAL-CONTROLS", "group": "control",
        "name": loc("Comenzi universale de control", "Univerzalne komande kontrole", "Universal Control Commands"),
        "default_class": "CUSTOM ALIAS",
        "default_platforms": ["ChatGPT", "Claude", "Gemini", "Perplexity", "Cursor"],
    },
    {
        "num": "29", "code": "PRM", "folder": "29-PARAMETERS-MODIFIERS", "group": "parameter",
        "name": loc("Parametri și modificatori", "Parametri i modifikatori", "Parameters & Modifiers"),
        "default_class": "CUSTOM ALIAS",
        "default_platforms": ["Midjourney", "Flux", "Stable Diffusion", "Runway", "ChatGPT", "Claude"],
    },
    {
        "num": "30", "code": "PLT", "folder": "30-PLATFORM-SPECIFIC", "group": "platform",
        "name": loc("Comenzi reale specifice platformelor", "Stvarne komande specifične za platforme", "Verified Platform-Specific Commands"),
        "default_class": "PLATFORM COMMAND",
        "default_platforms": ["Midjourney", "Stable Diffusion", "ChatGPT", "Claude", "Cursor", "Suno", "Runway", "Perplexity"],
        "domain_warning": loc(
            "Sintaxă reală de platformă - separată strict de comenzile descriptive. Verificați documentația oficială pentru versiunea curentă a platformei.",
            "Stvarna sintaksa platforme - strogo odvojena od opisnih komandi. Proverite zvaničnu dokumentaciju za aktuelnu verziju platforme.",
            "Real native platform syntax - strictly separated from descriptive commands. Check official platform documentation for version changes.",
        ),
    },
]

DOMAIN_BY_NUM = {d["num"]: d for d in DOMAINS}


PLATFORMS = [
    {
        "id": "midjourney", "name": "Midjourney", "category": "Image Generation",
        "website": "https://docs.midjourney.com",
        "native_syntax": "/imagine, --ar, --v, --stylize, --chaos, --no, --seed, --cref, --sref, --tile, --raw",
        "notes": loc(
            "Recunoaște comenzi slash native (/imagine, /blend) și parametri precedați de --.",
            "Prepoznaje izvorne slash komande (/imagine, /blend) i parametre sa prefiksom --.",
            "Supports native slash commands (/imagine, /blend) and double-dash parameters (--ar, --v, etc.).",
        ),
    },
    {
        "id": "stable-diffusion", "name": "Stable Diffusion", "category": "Image Generation",
        "website": "https://github.com/AUTOMATIC1111/stable-diffusion-webui",
        "native_syntax": "(token:1.3), negative_prompt, cfg_scale, steps, sampler, <lora:name:0.8>",
        "notes": loc(
            "Folosește ponderare cu paranteze, prompt negativ separat, LoRA și parametri de eșantionare.",
            "Koristi težinske zagrade, odvojen negativni prompt, LoRA module i parametre uzorkovanja.",
            "Uses weighted parentheses, dedicated negative prompts, LoRA tags, and sampler controls.",
        ),
    },
    {
        "id": "flux", "name": "Flux", "category": "Image Generation",
        "website": "https://blackforestlabs.ai",
        "native_syntax": "Natural language descriptive prompting + guidance/steps parameters",
        "notes": loc(
            "Excelent la prompturi descriptive în limbaj natural și randare precisă a textului în imagini.",
            "Izuzetan za opisne promptove na prirodnom jeziku i precizan prikaz teksta na slikama.",
            "Excels at rich natural-language descriptive prompts and accurate in-image typography.",
        ),
    },
    {
        "id": "dalle3", "name": "DALL-E 3", "category": "Image Generation",
        "website": "https://openai.com",
        "native_syntax": "Natural language descriptive prompts (integrated in ChatGPT)",
        "notes": loc(
            "Interpretează direct instrucțiuni descriptive bogate fără parametri tehnici de tip --.",
            "Direktno tumači bogate opisne instrukcije bez tehničkih parametara tipa --.",
            "Directly interprets rich descriptive instructions without CLI-style flag parameters.",
        ),
    },
    {
        "id": "chatgpt", "name": "ChatGPT", "category": "LLM / Multimodal",
        "website": "https://help.openai.com",
        "native_syntax": "/search, /canvas, /reason, @gpt, API: temperature, top_p, max_tokens, response_format",
        "notes": loc(
            "Suportă comenzi rapide în interfață (/search, /canvas) și parametri API documentați.",
            "Podržava brze komande u interfejsu (/search, /canvas) i dokumentovane API parametre.",
            "Supports interface shortcuts (/search, /canvas) and documented OpenAI API parameters.",
        ),
    },
    {
        "id": "claude", "name": "Claude", "category": "LLM / Coding",
        "website": "https://docs.anthropic.com",
        "native_syntax": "Claude Code: /help, /clear, /compact, /init, /review, /model; Prompting: <xml_tags>, extended_thinking",
        "notes": loc(
            "Excelent cu etichete XML structurate; Claude Code oferă comenzi slash native în terminal.",
            "Izuzetan sa strukturisanim XML oznakama; Claude Code nudi izvorne slash komande u terminalu.",
            "Excels with structured XML tags; Claude Code provides native terminal slash commands.",
        ),
    },
    {
        "id": "gemini", "name": "Gemini", "category": "LLM / Multimodal",
        "website": "https://ai.google.dev",
        "native_syntax": "Natural language multimodal prompts, Workspace extensions (@Google Drive, @Docs)",
        "notes": loc(
            "Procesare multimodală nativă (text, cod, imagine, audio, video) și context extins.",
            "Izvorna multimodalna obrada (tekst, kod, slika, audio, video) i prošireni kontekst.",
            "Native multimodal processing (text, code, image, audio, video) with long context window.",
        ),
    },
    {
        "id": "cursor", "name": "Cursor", "category": "AI Coding IDE",
        "website": "https://docs.cursor.com",
        "native_syntax": "@codebase, @files, @docs, @web, @git",
        "notes": loc(
            "Folosește mențiuni @ pentru a injecta context din cod, fișiere sau documentație.",
            "Koristi @ oznake za ubacivanje konteksta iz koda, fajlova ili dokumentacije.",
            "Uses @ context mentions to reference codebase, specific files, docs, or web results.",
        ),
    },
    {
        "id": "github-copilot", "name": "GitHub Copilot", "category": "AI Coding IDE",
        "website": "https://docs.github.com/copilot",
        "native_syntax": "/fix, /tests, /doc, /new, #file, @workspace",
        "notes": loc(
            "Comenzi slash native în Copilot Chat pentru depanare, generare teste și documentare.",
            "Izvorne slash komande u Copilot Chat okruženju za otklanjanje grešaka, testove i dokumentaciju.",
            "Native slash commands in Copilot Chat for fixing code, writing unit tests, and docs.",
        ),
    },
    {
        "id": "suno", "name": "Suno", "category": "AI Audio & Music",
        "website": "https://suno.com",
        "native_syntax": "[Verse], [Chorus], [Bridge], [Drop], [Instrumental], [Outro]",
        "notes": loc(
            "Folosește meta-etichete între paranteze pătrate pentru structura melodiilor în modul Custom.",
            "Koristi meta-oznake u uglastim zagradama za strukturu pesme u Custom režimu.",
            "Uses bracketed structural metatags inside lyrics in Custom Mode to steer arrangement.",
        ),
    },
    {
        "id": "udio", "name": "Udio", "category": "AI Audio & Music",
        "website": "https://udio.com",
        "native_syntax": "[Verse], [Chorus], [Bridge], [Instrumental], [Outro]",
        "notes": loc(
            "Suportă etichete structurale între paranteze pătrate și control detaliat al genurilor muzicale.",
            "Podržava strukturne oznake u uglastim zagradama i detaljnu kontrolu muzičkih žanrova.",
            "Supports bracketed structural tags and granular genre/production descriptors.",
        ),
    },
    {
        "id": "runway", "name": "Runway", "category": "AI Video",
        "website": "https://help.runwayml.com",
        "native_syntax": "motion_brush, camera_control, first_frame_lock, extend_video",
        "notes": loc(
            "Oferă control vizual al camerei, Motion Brush și extindere temporală a clipurilor.",
            "Nudi vizuelnu kontrolu kamere, Motion Brush i vremensko produžavanje video klipova.",
            "Provides dedicated camera controls, Motion Brush region animation, and clip extension.",
        ),
    },
    {
        "id": "sora", "name": "Sora", "category": "AI Video",
        "website": "https://openai.com/sora",
        "native_syntax": "Descriptive cinematic prompts, storyboard timeline, aspect ratio & duration presets",
        "notes": loc(
            "Generează secvențe video cinematografice din descrieri detaliate și storyboard-uri.",
            "Generiše kinematografske video sekvence iz detaljnih opisa i storibordova.",
            "Generates cinematic video clips from detailed scene descriptions and storyboards.",
        ),
    },
    {
        "id": "kling", "name": "Kling", "category": "AI Video",
        "website": "https://klingai.com",
        "native_syntax": "camera_control, motion_brush, start/end keyframe interpolation",
        "notes": loc(
            "Suportă control parametric al mișcărilor camerei și interpolare între cadre-cheie.",
            "Podržava parametarsku kontrolu pokreta kamere i interpolaciju ključnih kadrova.",
            "Supports parametric camera motion controls and start/end keyframe interpolation.",
        ),
    },
    {
        "id": "perplexity", "name": "Perplexity", "category": "AI Search & Research",
        "website": "https://docs.perplexity.ai",
        "native_syntax": "focus:academic, focus:writing, site:domain.com, filetype:pdf",
        "notes": loc(
            "Căutare AI cu surse citate, moduri Focus (Academic/Writing) și operatori de căutare.",
            "AI pretraga sa citiranim izvorima, Focus režimima (Academic/Writing) i operatorima pretrage.",
            "Citation-backed AI search supporting Focus modes and standard web search operators.",
        ),
    },
    {
        "id": "elevenlabs", "name": "ElevenLabs", "category": "AI Voice & Audio",
        "website": "https://elevenlabs.io/docs",
        "native_syntax": "stability, similarity_boost, style, speaker_boost",
        "notes": loc(
            "Sinteză vocală realistă, clonare vocală și efecte sonore controlate prin parametri API.",
            "Realistična sinteza glasa, kloniranje glasa i zvučni efekti kontrolisani API parametrima.",
            "Realistic voice synthesis, dubbing, and sound effects controlled via voice parameters.",
        ),
    },
]


CHANGELOG_V1_1 = [
    {
        "type": "syntax_space",
        "original": "/noise reduction",
        "updated": "/noisereduction",
        "domain": "04",
        "rule": "Regula 3 (Fără spații)",
        "reason": loc(
            "Eliminat spațiul intern conform Regulii 3 din Partea VI; forma veche păstrată ca sinonim.",
            "Uklonjen unutrašnji razmak prema Pravilu 3 iz Dela VI; stari oblik sačuvan kao sinonim.",
            "Removed internal space per Part VI Rule 3; original form retained as synonym reference.",
        ),
    },
    {
        "type": "syntax_space",
        "original": "/nature sounds",
        "updated": "/naturesounds",
        "domain": "04",
        "rule": "Regula 3 (Fără spații)",
        "reason": loc(
            "Eliminat spațiul intern conform Regulii 3 din Partea VI.",
            "Uklonjen unutrašnji razmak prema Pravilu 3 iz Dela VI.",
            "Removed internal space per Part VI Rule 3.",
        ),
    },
    {
        "type": "syntax_space",
        "original": "/affiliate marketing",
        "updated": "/affiliatemarketing",
        "domain": "13",
        "rule": "Regula 3 (Fără spații)",
        "reason": loc(
            "Eliminat spațiul intern conform Regulii 3 din Partea VI.",
            "Uklonjen unutrašnji razmak prema Pravilu 3 iz Dela VI.",
            "Removed internal space per Part VI Rule 3.",
        ),
    },
    {
        "type": "syntax_space",
        "original": "/cite sources",
        "updated": "/citesources",
        "domain": "28",
        "rule": "Regula 3 (Fără spații)",
        "reason": loc(
            "Eliminat spațiul intern conform Regulii 3 din Partea VI.",
            "Uklonjen unutrašnji razmak prema Pravilu 3 iz Dela VI.",
            "Removed internal space per Part VI Rule 3.",
        ),
    },
    {
        "type": "syntax_case",
        "original": "/hardSurface",
        "updated": "/hardsurface",
        "domain": "08",
        "rule": "Regula 2 (Doar litere mici)",
        "reason": loc(
            "Convertit complet la litere mici conform Regulii 2 din Partea VI.",
            "Konvertovano u mala slova prema Pravilu 2 iz Dela VI.",
            "Normalized to lowercase per Part VI Rule 2.",
        ),
    },
    {
        "type": "syntax_case",
        "original": "/speakerNotes",
        "updated": "/speakernotes",
        "domain": "27",
        "rule": "Regula 2 (Doar litere mici)",
        "reason": loc(
            "Convertit complet la litere mici conform Regulii 2 din Partea VI.",
            "Konvertovano u mala slova prema Pravilu 2 iz Dela VI.",
            "Normalized to lowercase per Part VI Rule 2.",
        ),
    },
    {
        "type": "typo",
        "original": "/unitest",
        "updated": "/unittest",
        "domain": "05",
        "rule": "Regula 5 (Corectitudine EN)",
        "reason": loc(
            "Corectată eroarea de tastare din /unitest în /unittest.",
            "Ispravljena slovna greška iz /unitest u /unittest.",
            "Fixed spelling typo from /unitest to /unittest.",
        ),
    },
    {
        "type": "syntax_hyphen",
        "original": "/birds-eye-view, /worms-eye-view",
        "updated": "/birdseyeview, /wormseyeview",
        "domain": "01",
        "rule": "Regula 5 (Uniformitate lexicală)",
        "reason": loc(
            "Uniformizate fără cratime pentru consistență cu restul catalogului; variantele cu cratime sunt păstrate în sinonime.",
            "Ujednačeno bez crtica radi doslednosti sa ostatkom kataloga; oblici sa crticama sačuvani su kao sinonimi.",
            "Normalized without hyphens to match catalog convention; hyphenated forms retained in synonyms.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/closeup (01.1 & 01.8)",
        "updated": "/macrocloseup (01.1) + /closeup (01.8)",
        "domain": "01",
        "rule": "Regulile 7 & 9 (Fără duplicate / diferențiere prin scop)",
        "reason": loc(
            "Păstrat /closeup în 01.8 (Compoziție și încadrare); în 01.1 (Macro) diferențiat ca /macrocloseup cu legătură de sinonim.",
            "Sačuvano /closeup u 01.8 (Kompozicija i kadriranje); u 01.1 (Makro) razdvojeno kao /macrocloseup sa vezom sinonima.",
            "Kept /closeup in 01.8 (Composition); differentiated 01.1 (Macro photography) as /macrocloseup with synonym link.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/futuristicarchitecture (01.6 & 09.1)",
        "updated": "/scifiarchitecture (01.6) + /futuristicarchitecture (09.1)",
        "domain": "01 / 09",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Separat conceptul artistic sci-fi (/scifiarchitecture, 01.6) de proiectarea arhitecturală (/futuristicarchitecture, 09.1).",
            "Razdvojen sci-fi umetnički koncept (/scifiarchitecture, 01.6) od arhitektonskog projektovanja (/futuristicarchitecture, 09.1).",
            "Separated sci-fi artistic concept (/scifiarchitecture, 01.6) from architectural design (/futuristicarchitecture, 09.1).",
        ),
    },
    {
        "type": "duplicate",
        "original": "/datavisualization (06.4 & 10.2)",
        "updated": "/editorialdataviz (06.4) + /datavisualization (10.2)",
        "domain": "06 / 10",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Păstrat /datavisualization în 10.2 (Data Science); în 06.4 (Design editorial) diferențiat ca /editorialdataviz.",
            "Sačuvano /datavisualization u 10.2 (Nauka o podacima); u 06.4 (Uređivački dizajn) izdvojeno kao /editorialdataviz.",
            "Kept /datavisualization in 10.2 (Data Science); differentiated editorial graphic visualization in 06.4 as /editorialdataviz.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/factcheck (03.5, 11.1 & 28.4)",
        "updated": "/textverification (03.5), /sourceverification (11.1), /factcheck (28.4)",
        "domain": "03 / 11 / 28",
        "rule": "Regulile 7 & 9 (Fără duplicate)",
        "reason": loc(
            "Păstrat /factcheck ca comandă universală de control (28.4); diferențiate variantele specifice de text (03.5) și cercetare (11.1).",
            "Sačuvano /factcheck kao univerzalna komanda kontrole (28.4); razdvojene varijante za tekst (03.5) i istraživanje (11.1).",
            "Kept /factcheck as canonical universal control (28.4); specialized text (03.5) and research source (11.1) checks.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/executivesummary (03.3 & 28.1)",
        "updated": "/executivebrief (03.3) + /executivesummary (28.1)",
        "domain": "03 / 28",
        "rule": "Regulile 7 & 9 (Fără duplicate)",
        "reason": loc(
            "Păstrat /executivesummary în 28.1 (Control universal de detaliu); în 03.3 (Comunicare profesională) diferențiat ca /executivebrief.",
            "Sačuvano /executivesummary u 28.1 (Univerzalna kontrola detalja); u 03.3 izdvojeno kao /executivebrief.",
            "Kept /executivesummary in 28.1 (Universal detail level); differentiated business memo format in 03.3 as /executivebrief.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/bulletpoints (03.5 & 28.3)",
        "updated": "/structuredbullets (03.5) + /bulletpoints (28.3)",
        "domain": "03 / 28",
        "rule": "Regulile 7 & 9 (Fără duplicate)",
        "reason": loc(
            "Păstrat /bulletpoints în 28.3 (Format universal); în 03.5 diferențiat ca /structuredbullets pentru rezumare editorială.",
            "Sačuvano /bulletpoints u 28.3 (Univerzalni format); u 03.5 izdvojeno kao /structuredbullets za uređivačko sažimanje.",
            "Kept /bulletpoints in 28.3 (Universal output format); differentiated summary structuring in 03.5 as /structuredbullets.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/emailmarketing (03.4 & 13.2)",
        "updated": "/marketingemailcopy (03.4) + /emailmarketing (13.2)",
        "domain": "03 / 13",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Separat copywriting-ul de email (/marketingemailcopy, 03.4) de strategia de campanie (/emailmarketing, 13.2).",
            "Razdvojeno pisanje prodajnih mejlova (/marketingemailcopy, 03.4) od strategije kampanja (/emailmarketing, 13.2).",
            "Separated persuasive email copywriting (/marketingemailcopy, 03.4) from campaign strategy (/emailmarketing, 13.2).",
        ),
    },
    {
        "type": "duplicate",
        "original": "/productdescription (03.4 & 19.1)",
        "updated": "/productcopy (03.4) + /productdescription (19.1)",
        "domain": "03 / 19",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Păstrat /productdescription în 19.1 (E-Commerce); în 03.4 (Copywriting) diferențiat ca /productcopy.",
            "Sačuvano /productdescription u 19.1 (E-commerce); u 03.4 (Copywriting) izdvojeno kao /productcopy.",
            "Kept /productdescription in 19.1 (E-Commerce catalog); differentiated persuasive ad copy in 03.4 as /productcopy.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/subtitletranslation (03.6 & 18.1)",
        "updated": "/captionlocalization (03.6) + /subtitletranslation (18.1)",
        "domain": "03 / 18",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Păstrat /subtitletranslation în 18.1 (Traducere); în 03.6 diferențiat ca /captionlocalization pentru adaptare text/video.",
            "Sačuvano /subtitletranslation u 18.1 (Prevođenje); u 03.6 izdvojeno kao /captionlocalization za prilagođavanje titlova.",
            "Kept /subtitletranslation in 18.1 (Translation); differentiated social/video caption adaptation in 03.6 as /captionlocalization.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/classification (10.3 & 11.4)",
        "updated": "/classification (10.3) + /knowledgeclassification (11.4)",
        "domain": "10 / 11",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Separat clasificarea algoritmică ML (/classification, 10.3) de clasificarea cunoștințelor (/knowledgeclassification, 11.4).",
            "Razdvojena ML algoritamska klasifikacija (/classification, 10.3) od klasifikacije znanja (/knowledgeclassification, 11.4).",
            "Separated ML predictive classification (/classification, 10.3) from knowledge taxonomy classification (/knowledgeclassification, 11.4).",
        ),
    },
    {
        "type": "duplicate",
        "original": "/automation (05.6 & 15.1)",
        "updated": "/devopsautomation (05.6) + /automation (15.1)",
        "domain": "05 / 15",
        "rule": "Regulile 7 & 9 (Diferențiere prin scop)",
        "reason": loc(
            "Păstrat /automation în 15.1 (Automatizare AI); în 05.6 (DevOps) diferențiat ca /devopsautomation.",
            "Sačuvano /automation u 15.1 (AI automatizacija); u 05.6 (DevOps) izdvojeno kao /devopsautomation.",
            "Kept /automation in 15.1 (AI Automation); differentiated DevOps pipeline scripting in 05.6 as /devopsautomation.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/orchestration (04.2 & 15.2)",
        "updated": "/musicorchestration (04.2) + /agentorchestration (15.2)",
        "domain": "04 / 15",
        "rule": "Regulile 7 & 9 (Eliminare ambiguitate)",
        "reason": loc(
            "Eliminată ambiguitatea dintre orchestrația muzicală (/musicorchestration) și orchestrarea agenților AI (/agentorchestration); /orchestration păstrat ca sinonim.",
            "Uklonjena dvosmislenost između muzičke orkestracije (/musicorchestration) i orkestracije AI agenata (/agentorchestration); /orchestration sačuvano kao sinonim.",
            "Disambiguated musical orchestration (/musicorchestration) from AI agent orchestration (/agentorchestration); /orchestration retained as synonym.",
        ),
    },
    {
        "type": "duplicate",
        "original": "/markdown & /json (27.3 & 28.3)",
        "updated": "/markdown, /json (27.3) + /markdownoutput, /jsonoutput (28.3)",
        "domain": "27 / 28",
        "rule": "Regulile 7 & 9 (Aliniere cu /htmloutput)",
        "reason": loc(
            "Păstrate /markdown și /json ca formate de conversie documente (27.3); aliniate în 28.3 ca /markdownoutput și /jsonoutput (identic cu /htmloutput).",
            "Sačuvani /markdown i /json kao formati konverzije dokumenata (27.3); ujednačeni u 28.3 kao /markdownoutput i /jsonoutput (isto kao /htmloutput).",
            "Kept /markdown and /json as document conversion formats (27.3); aligned 28.3 output controls as /markdownoutput and /jsonoutput (matching /htmloutput).",
        ),
    },
    {
        "type": "addition",
        "original": "- (lipsește în schița v1.0)",
        "updated": "Domeniul 30 - 30-PLATFORM-SPECIFIC (54 comenzi reale verificate)",
        "domain": "30",
        "rule": "Regula 10 & Secțiunea 33 (Separare strictă)",
        "reason": loc(
            "Adăugat Domeniul 30 cu sintaxă reală verificată (Midjourney, Stable Diffusion, ChatGPT, Claude/Claude Code, Cursor, GitHub Copilot, Suno/Udio, Runway/Kling, Perplexity), separat strict de comenzile descriptive.",
            "Dodat Domen 30 sa proverenom stvarnom sintaksom (Midjourney, Stable Diffusion, ChatGPT, Claude/Claude Code, Cursor, GitHub Copilot, Suno/Udio, Runway/Kling, Perplexity), strogo odvojen od opisnih komandi.",
            "Added Domain 30 containing verified real native syntax (Midjourney, Stable Diffusion, ChatGPT, Claude/Claude Code, Cursor, GitHub Copilot, Suno/Udio, Runway/Kling, Perplexity), strictly separated from descriptive commands.",
        ),
    },
    {
        "type": "addition",
        "original": "Domeniul 30 (54 comenzi în v1.1.0)",
        "updated": "Domeniul 30 extins la 76 comenzi reale verificate (+22 CLI/IDE, API & FLUX/MJ v7 în v1.3.0)",
        "domain": "30",
        "rule": "Extindere verificată v1.3.0 (30.9 / 30.10 / 30.11)",
        "reason": loc(
            "Adăugate 22 de comenzi și parametri nativi verificați pentru Claude Code (/model, /mcp, /memory, /cost, /plan, /diff), Aider (/add, /architect), Cursor (.cursorrules, @web), API-uri OpenAI/Anthropic/Gemini (response_format:json_schema, reasoning_effort, thinking.budget_tokens, cache_control:ephemeral, system_instruction, google_search, tool_choice, seed) și Midjourney v7 / FLUX (--iw, --oref, guidance, controlnet_strength).",
            "Dodate 22 proverene izvorne komande i parametri za Claude Code (/model, /mcp, /memory, /cost, /plan, /diff), Aider (/add, /architect), Cursor (.cursorrules, @web), OpenAI/Anthropic/Gemini API (response_format:json_schema, reasoning_effort, thinking.budget_tokens, cache_control:ephemeral, system_instruction, google_search, tool_choice, seed) i Midjourney v7 / FLUX (--iw, --oref, guidance, controlnet_strength).",
            "Added 22 verified native commands and API parameters for Claude Code (/model, /mcp, /memory, /cost, /plan, /diff), Aider (/add, /architect), Cursor (.cursorrules, @web), OpenAI/Anthropic/Gemini APIs (response_format:json_schema, reasoning_effort, thinking.budget_tokens, cache_control:ephemeral, system_instruction, google_search, tool_choice, seed), and Midjourney v7 / FLUX (--iw, --oref, guidance, controlnet_strength).",
        ),
    },
]


def make_entry(
    *,
    domain_num: str,
    cat_code: str,
    cat_num: str,
    seq: int,
    cat_name: dict,
    subcat: dict,
    spec: dict,
    command: str,
    name: dict,
    desc: dict,
    purpose: dict,
    example: str,
    parameters: list[str],
    synonyms: list[str],
    difficulty: str = "beginner",
    compat_class: str | None = None,
    compat_note: dict | None = None,
    platforms: list[str] | None = None,
    restrictions: dict | None = None,
    verified: bool = True,
) -> dict:
    """Build a complete 15-field standardized catalog record."""
    dom = DOMAIN_BY_NUM[domain_num]
    c_class = compat_class or dom["default_class"]
    plats = platforms if platforms is not None else list(dom["default_platforms"])

    if compat_note is None:
        if c_class == "UNIVERSAL PROMPT":
            compat_note = loc(
                "Prompt descriptiv universal. Nu este o comandă slash nativă; se extinde în instrucțiuni naturale pe orice platformă AI.",
                "Univerzalni opisni prompt. Nije izvorna slash komanda; proširuje se u prirodne instrukcije na svakoj AI platformi.",
                "Universal descriptive prompt. Not a native slash command; expands into natural-language instructions across AI platforms.",
            )
        elif c_class == "WORKFLOW ACTION":
            compat_note = loc(
                "Acțiune de flux de lucru / agent AI. Necesită orchestrator, tool-calling sau sistem de automatizare compatibil.",
                "Akcija radnog toka / AI agenta. Zahteva orkestrator, pozivanje alata ili kompatibilan sistem automatizacije.",
                "Workflow or AI agent action. Requires a compatible agent framework, tool-calling interface, or automation runner.",
            )
        elif c_class == "CUSTOM ALIAS":
            compat_note = loc(
                "Alias personalizat definit în UNIVERSAL AI COMMANDS. În utilizare reală se traduce în constrângeri explicite de prompt.",
                "Prilagođeni alijas definisan u UNIVERSAL AI COMMANDS. U praksi se prevodi u eksplicitna ograničenja prompta.",
                "Custom alias defined by UNIVERSAL AI COMMANDS. Translates into explicit prompt constraints during real usage.",
            )
        elif c_class == "MODEL PARAMETER":
            compat_note = loc(
                "Parametru tehnic recunoscut oficial de modelul sau platforma indicată.",
                "Tehnički parametar koji zvanično prepoznaje navedeni model ili platforma.",
                "Official technical parameter natively recognized by the specified model or platform.",
            )
        else:
            compat_note = loc(
                "Comandă nativă verificată în documentația oficială a platformei indicate.",
                "Izvorna komanda proverena u zvaničnoj dokumentaciji navedene platforme.",
                "Native platform command verified against official platform documentation.",
            )

    if restrictions is None:
        if "domain_warning" in dom:
            restrictions = dom["domain_warning"]
        elif c_class in ("PLATFORM COMMAND", "MODEL PARAMETER"):
            restrictions = loc(
                "Funcționează exclusiv pe platformele listate; sintaxa poate evolua între versiunile modelului.",
                "Radi isključivo na navedenim platformama; sintaksa može da se menja između verzija modela.",
                "Works exclusively on the listed platforms; exact syntax may evolve across model versions.",
            )
        else:
            restrictions = loc(
                "Rezultatul depinde de claritatea contextului oferit; combinați cu parametri pentru control precis.",
                "Rezultat zavisi od jasnoće datog konteksta; kombinujte sa parametrima za preciznu kontrolu.",
                "Output quality depends on prompt specificity; pair with modifiers for tighter control.",
            )

    return {
        "id": f"{dom['code']}-{cat_code}-{seq:03d}",
        "domain_id": domain_num,
        "domain_code": dom["code"],
        "domain": dom["name"],
        "domain_group": dom["group"],
        "category_id": cat_num,
        "category": cat_name,
        "subcategory": subcat,
        "specialization": spec,
        "command": command,
        "name": name,
        "description": desc,
        "purpose": purpose,
        "example": example,
        "parameters": parameters,
        "compatibility_class": c_class,
        "compatibility_note": compat_note,
        "platforms": plats,
        "synonyms": synonyms,
        "restrictions": restrictions,
        "difficulty": difficulty,
        "verified": verified,
        "verified_date": VERIFIED_DATE,
    }


_KEEP_CASE_WORDS = {
    "Midjourney", "Claude", "ChatGPT", "Cursor", "Suno", "Udio", "Runway", "Sora", "Kling",
    "Perplexity", "Docker", "Kubernetes", "Python", "JavaScript", "TypeScript", "Java", "Rust",
    "Go", "Bash", "PowerShell", "Bauhaus", "Pop", "Manga", "Anime", "Bokeh", "Japandi",
    "Boho", "Steadicam", "Foley", "Lo-Fi", "Jazz", "Blues", "Rock", "Metal", "Techno", "House",
    "Glassmorphism", "Neumorphism", "Skeuomorphism", "Material", "Pixel", "Voxel",
    "Victorian", "Edwardian", "Mid-Century", "Cyberpunk", "Steampunk", "Dieselpunk",
    "Solarpunk", "Biopunk", "Atompunk", "Schema.org", "GDPR", "SWOT", "OKR", "ROI",
    "CRM", "SEO", "PBR", "CAD", "FEA", "CNN", "XML", "JSON", "YAML", "CSV", "PDF", "DOCX", "XLSX",
    "Markdown", "HTML", "CSS", "PHP", "API", "PWA", "LocalStorage", "IndexedDB", "DevOps",
    "Instagram", "Facebook", "YouTube", "TikTok", "LinkedIn", "Google", "OpenAI", "Anthropic",
    "English", "Serbian", "Romanian", "Ekavica", "Excel", "Word", "GitHub", "Copilot", "ComfyUI",
    "Stable", "Diffusion", "Flux", "DALL-E", "Swiss", "Socratic", "Dutch", "Bird's-Eye", "Worm's-Eye",
    "Art", "Nouveau", "Deco", "E-Commerce", "E-Book", "E-Learning", "SaaS", "B2B", "WCAG",
}


def _smart_label(s: str) -> str:
    """Lowercase regular Title-Case words while preserving acronyms, brands, and parenthetical terms."""
    if not s:
        return s
    import re
    # Split keeping parenthetical spans intact
    parts = re.split(r"(\([^)]*\))", s)
    out = []
    for part in parts:
        if part.startswith("(") and part.endswith(")"):
            out.append(part)
            continue
        words = part.split(" ")
        new_words = []
        for w in words:
            if not w:
                new_words.append(w)
                continue
            clean = w.strip(",.:;/")
            if (
                clean in _KEEP_CASE_WORDS
                or (len(clean) >= 2 and clean.isupper())
                or any(ch.isupper() for ch in clean[1:])
                or any(ch.isdigit() for ch in clean)
                or "/" in clean
            ):
                new_words.append(w)
            else:
                new_words.append(w[0].lower() + w[1:])
        out.append(" ".join(new_words))
    return "".join(out)


def expand_category(domain_num: str, cat_num: str, cat_code: str, cat_name: dict,
                    templates: dict, items: list[tuple],
                    default_params: list[str], default_platforms: list[str] | None = None,
                    compat_class: str | None = None) -> list[dict]:
    """
    Expand concise rich item tuples into full 15-field quadrilingual entries.
    Each item tuple:
      (command, ro_label, sr_label, en_label,
       ro_subcat, sr_subcat, en_subcat,
       example, extra_params_or_None, synonyms, difficulty, optional_overrides_dict)
    """
    entries = []
    for idx, item in enumerate(items, start=1):
        (command, ro_l, sr_l, en_l,
         ro_sub, sr_sub, en_sub,
         example, params, syns, diff) = item[:11]
        overrides = item[11] if len(item) > 11 and item[11] else {}

        name_loc = loc(ro_l, sr_l, en_l)
        sub_loc = loc(ro_sub, sr_sub, en_sub)
        spec_loc = loc(ro_l, sr_l, en_l)

        ro_lbl = _smart_label(ro_l)
        en_lbl = _smart_label(en_l)
        sr_lbl = f"«{sr_l}»"
        sr_sub_lbl = f"«{sr_sub}»"

        if "description" in overrides:
            desc_loc = overrides["description"]
        else:
            desc_loc = loc(
                templates["desc_ro"].format(label=ro_lbl, LABEL=ro_l, cmd=command, sub=_smart_label(ro_sub)),
                templates["desc_sr"].format(label=sr_lbl, LABEL=sr_l, cmd=command, sub=sr_sub_lbl),
                templates["desc_en"].format(label=en_lbl, LABEL=en_l, cmd=command, sub=_smart_label(en_sub)),
            )

        if "purpose" in overrides:
            purp_loc = overrides["purpose"]
        else:
            purp_loc = loc(
                templates["purp_ro"].format(label=ro_lbl, LABEL=ro_l, cmd=command, sub=_smart_label(ro_sub)),
                templates["purp_sr"].format(label=sr_lbl, LABEL=sr_l, cmd=command, sub=sr_sub_lbl),
                templates["purp_en"].format(label=en_lbl, LABEL=en_l, cmd=command, sub=_smart_label(en_sub)),
            )

        entry = make_entry(
            domain_num=domain_num,
            cat_code=cat_code,
            cat_num=cat_num,
            seq=idx,
            cat_name=cat_name,
            subcat=sub_loc,
            spec=spec_loc,
            command=command,
            name=name_loc,
            desc=desc_loc,
            purpose=purp_loc,
            example=example,
            parameters=params if params is not None else list(default_params),
            synonyms=syns,
            difficulty=diff,
            compat_class=overrides.get("compatibility_class", compat_class),
            compat_note=overrides.get("compatibility_note"),
            platforms=overrides.get("platforms", default_platforms),
            restrictions=overrides.get("restrictions"),
            verified=overrides.get("verified", True),
        )
        entries.append(entry)
    return entries
