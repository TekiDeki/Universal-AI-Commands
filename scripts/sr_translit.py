#!/usr/bin/env python3
"""
Serbian Ekavica Latin -> Cyrillic transliterator with technical term,
brand name, acronym, URL, and AI command syntax preservation.
"""

import re

# Terms that MUST remain in Latin script inside Serbian Cyrillic technical prose
PRESERVE_TERMS = [
    # Brands & AI Platforms
    "Midjourney", "Stable Diffusion", "ComfyUI", "DALL-E 3", "DALL-E", "Flux",
    "ChatGPT", "OpenAI", "Claude Code", "Claude", "Anthropic", "Gemini", "Google",
    "Perplexity", "Cursor", "GitHub Copilot", "GitHub", "Copilot", "Suno", "Udio",
    "Runway", "Sora", "Kling", "ElevenLabs", "Notion", "Figma", "Blender",
    "Unreal Engine", "Unity", "Photoshop", "Illustrator", "InDesign",
    "freeHTML.dev", "UNIVERSAL AI COMMANDS", "Schema.org", "GDPR", "OKR", "SWOT",
    "CRM", "SEO", "ROI", "KPI", "B2B", "B2C", "SaaS", "MVP", "CTA",
    # Compatibility classes
    "UNIVERSAL PROMPT", "PLATFORM COMMAND", "MODEL PARAMETER",
    "WORKFLOW ACTION", "CUSTOM ALIAS",
    # Programming languages & tech stacks
    "HTML5", "HTML", "CSS3", "CSS", "JavaScript", "TypeScript", "Python", "PHP",
    "Java", "C++", "C#", "Rust", "Go", "SQL", "NoSQL", "Bash", "PowerShell",
    "Docker", "Kubernetes", "CI/CD", "DevOps", "PWA", "LocalStorage", "IndexedDB",
    "REST", "GraphQL", "API", "JSON", "XML", "YAML", "CSV", "TXT", "PDF", "DOCX",
    "XLSX", "Markdown", "SVG", "PNG", "JPG", "WebP", "MP3", "WAV", "MP4",
    # Design / 3D / Video / Audio / ML terms
    "UI/UX", "UI", "UX", "3D", "2D", "VR", "AR", "XR", "PBR", "UV", "CAD", "FEA",
    "AI", "ML", "DL", "LLM", "CNN", "NLP", "RAG", "FPS", "24fps", "30fps", "60fps",
    "4K", "8K", "35mm", "HDR", "RGB", "CMYK", "EQ", "BPM", "DAW", "NPC", "HUD",
    "SSML", "A/B", "Lo-Fi", "Pop Art", "Art Nouveau", "Art Deco", "Bauhaus",
    "Steampunk", "Cyberpunk", "Dieselpunk", "Solarpunk", "Biopunk", "Atompunk",
    "Manga", "Anime", "Bokeh", "Timelapse", "Hyperlapse", "Steadicam", "Foley",
    "Glassmorphism", "Neumorphism", "Skeuomorphism", "Japandi", "Boho", "Blueprint",
    "Low Poly", "Voxel", "Pixel Art", "Matte Painting", "Concept Art", "Line Art",
    "Ray Tracing", "Path Tracing", "Ambient Occlusion", "Hard Surface",
    "Digital Twin", "Point Cloud", "Smart Grid", "Pitch Deck", "Whitepaper",
    "E-book", "E-commerce", "E-learning", "Motion Graphics", "Match Cut", "Jump Cut",
    "Crossfade", "Color Grading", "Golden Hour", "Blue Hour", "Rim Lighting",
    "Dutch Angle", "Storytelling", "Copywriting", "Storyselling", "Worldbuilding",
    "Wireframe", "Mockup", "Dashboard", "Sidebar", "Modal", "Webhook", "Prompt",
    "Deep Learning", "Machine Learning", "Transformer", "Embeddings", "Fine-tuning",
    "Mind Map", "Flashcards", "Quiz", "Onboarding", "Freelance", "Hashtag",
    "Instagram", "Facebook", "YouTube", "TikTok", "LinkedIn", "Master Catalog",
    "Vintage", "Unit Test", "Headshot", "Beauty", "Slow Motion", "Stop Motion",
    "Code Audit", "Design System", "Flat Design", "Material Design", "Dark Mode",
    "Light Mode", "Data Tables", "Clay Render", "Normal Map", "Roughness Map",
    "Displacement", "Floor Plan", "Site Plan", "Virtual Staging", "Material Board",
    "Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot", "Heatmap",
    "Feature Engineering", "Knowledge Base", "Knowledge Graph", "User Journey",
    "User Flow", "Cash Flow", "Job Description", "Sales Funnel", "Content Audit",
    "On-Page", "Off-Page", "Spaced Repetition", "Retrieval Practice", "Tool Calling",
    "Event Trigger", "Human-in-the-Loop", "Prompt Injection", "Model Card",
    "Secure by Design", "Mobile-First", "Speaker Notes", "Game Design", "Level Design",
    "Quest Design", "Creature Design", "Motion Brush", "Extended Thinking",
    "Negative Prompt", "CFG Scale", "LoRA", "Custom GPT", "Academic Focus",
    "Search Operator", "Tracking", "Crane Shot", "Orbit", "Handheld", "Dolly In",
    "Dolly Out", "Dolly Zoom", "Zoom In", "Zoom Out", "Vertigo", "Close-Up",
    "Wide Angle", "Bird's Eye", "Worm's Eye", "Fullstack", "Frontend", "Backend",
    "Cross-Browser", "Offline-First", "Cloud", "Debug", "Refactor", "Outline",
    "Proofread", "Proofreading", "Brief", "Deep Dive", "Bullet Points", "Checklist",
    "Comparison", "Fact-Check", "Compare", "Brand Voice", "Ad Copy", "Landing Page",
    "Voice-over", "Soundtrack", "Lifestyle", "Travel Style", "Lookbook", "Pitch Deck",
    "Manual", "GDD", "Sprite", "HUD", "Asset", "Quests", "STRIDE", "DPIA",
    "Lean", "SPC", "OEE", "PLC", "PID", "ESG", "LCA", "GIS", "NDVI",
    "IPA", "CEFR", "SRT", "VTT", "SKU", "CRO", "PPC", "SERP", "ICP", "RFM", "BATNA",
    "SMART", "SOP", "RACI", "TAM", "SAM", "SOM", "EDA", "ETL", "RMSE", "PRISMA",
    "STEM", "ASR", "TTS", "LUFS", "ISO", "DSLR", "Style Raw", "Aspect Ratio",
    "Character Reference", "Style Reference", "Seamless Pattern", "Nucleus",
    "Sampling", "CLI", "IDE", "Custom Mode", "Keyframe", "Extend", "Focus",
]

# Sort longest first so multi-word phrases match before sub-words
PRESERVE_TERMS_SORTED = sorted(set(PRESERVE_TERMS), key=len, reverse=True)

# Regex matching commands, flags, metatags, URLs, mentions, ratios, emails, code tokens
TOKEN_PATTERN = re.compile(
    r"(?:"
    r"https?://\S+"
    r"|(?<![A-Za-zČĆĐŠŽčćđšž0-9])/[a-z0-9][a-z0-9:_\-]*"
    r"|(?<![A-Za-zČĆĐŠŽčćđšž0-9])--[a-z][a-z0-9\-]*"
    r"|@[a-zA-Z][a-zA-Z0-9_\-]*"
    r"|\[[A-Za-z][A-Za-z0-9 \-]*\]"
    r"|<[a-zA-Z0-9_:.\-]+>"
    r"|\b[a-z]+:[a-z0-9_.\-]+"
    r"|\b[a-z]+_[a-z0-9_]+\b"
    r"|\b\d+:\d+\b"
    r"|\b[A-Z]{2,}(?:-[A-Z0-9]+)+\b"  # IDs like IMG-PHO-001
    r"|\bv\d+\.\d+(?:\.\d+)?\b"
    r")"
)

DIGRAPHS = [
    ("DŽ", "Џ"), ("Dž", "Џ"), ("dž", "џ"),
    ("LJ", "Љ"), ("Lj", "Љ"), ("lj", "љ"),
    ("NJ", "Њ"), ("Nj", "Њ"), ("nj", "њ"),
]

# Words where 'nj' or 'dž' should NOT merge (rare Serbian compounds like injekcija, konjugacija, nadživeti, odživeti, podžanr)
SPLIT_EXCEPTIONS = {
    "injekcij": "инјекциј",
    "Injekcij": "Инјекциј",
    "konjug": "конјуг",
    "Konjug": "Конјуг",
    "podžanr": "поджанр",
    "Podžanr": "Поджанр",
    "nadživ": "наджив",
    "odživ": "оджив",
    "tanjug": "танјуг",
}

CHAR_MAP = str.maketrans({
    "A": "А", "B": "Б", "V": "В", "G": "Г", "D": "Д", "Đ": "Ђ", "E": "Е",
    "Ž": "Ж", "Z": "З", "I": "И", "J": "Ј", "K": "К", "L": "Л", "M": "М",
    "N": "Н", "O": "О", "P": "П", "R": "Р", "S": "С", "T": "Т", "Ć": "Ћ",
    "U": "У", "F": "Ф", "H": "Х", "C": "Ц", "Č": "Ч", "Š": "Ш",
    "a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "đ": "ђ", "e": "е",
    "ž": "ж", "z": "з", "i": "и", "j": "ј", "k": "к", "l": "л", "m": "м",
    "n": "н", "o": "о", "p": "п", "r": "р", "s": "с", "t": "т", "ć": "ћ",
    "u": "у", "f": "ф", "h": "х", "c": "ц", "č": "ч", "š": "ш",
})

# Build combined regex for preserved terms (word-boundary aware)
_TERM_ALTS = "|".join(re.escape(t) for t in PRESERVE_TERMS_SORTED)
PRESERVE_REGEX = re.compile(rf"(?<![A-Za-zČĆĐŠŽčćđšž])(?:{_TERM_ALTS})(?![A-Za-zČĆĐŠŽčćđšž])")


def _translit_plain(chunk: str) -> str:
    """Transliterate a plain Serbian Latin chunk without protected tokens."""
    for k, v in SPLIT_EXCEPTIONS.items():
        if k in chunk:
            chunk = chunk.replace(k, v)
    for lat, cyr in DIGRAPHS:
        if lat in chunk:
            chunk = chunk.replace(lat, cyr)
    return chunk.translate(CHAR_MAP)


def to_serbian_cyrillic(text: str) -> str:
    """Convert Serbian Ekavica Latin text to Serbian Cyrillic, preserving commands & tech terms."""
    if not text:
        return text

    # Step 1: mask backtick-enclosed spans, special syntax tokens, and preserved technical terms
    placeholders: list[str] = []

    def _stash(match: re.Match) -> str:
        idx = len(placeholders)
        placeholders.append(match.group(0))
        return f"\x00P{idx}\x00"

    # Protect `code` spans first
    masked = re.sub(r"`[^`]+`", _stash, text)
    # Protect command / URL / ID / syntax tokens
    masked = TOKEN_PATTERN.sub(_stash, masked)
    # Protect known brands, acronyms, English technical loanwords
    masked = PRESERVE_REGEX.sub(_stash, masked)

    # Transliterate only unprotected segments
    parts = re.split(r"(\x00P\d+\x00)", masked)
    out = []
    for part in parts:
        if part.startswith("\x00P") and part.endswith("\x00"):
            idx = int(part[2:-1])
            out.append(placeholders[idx])
        else:
            out.append(_translit_plain(part))
    return "".join(out)


if __name__ == "__main__":
    samples = [
        "Komanda /oilpainting generiše sliku u stilu ulja na platnu za Midjourney i Stable Diffusion.",
        "Parametar --ar 16:9 određuje odnos stranica, dok prompt injekcija zahteva proveru.",
        "Podrška za HTML5, CSS3, JavaScript, JSON i PDF izvoz na freeHTML.dev (v1.1).",
        "Pregled i poređenje rešenja: ljubaznost, njiva, džep, podžanr, IMG-PHO-001.",
    ]
    for s in samples:
        print("LAT:", s)
        print("CYR:", to_serbian_cyrillic(s))
        print()
