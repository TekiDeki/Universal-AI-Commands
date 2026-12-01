#!/usr/bin/env python3
"""Static SEO, PWA, CSP, zero-dependency, and zero-em-dash audit for Universal AI Commands."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ERRORS: list[str] = []


def check(cond: bool, msg: str) -> None:
    if not cond:
        ERRORS.append(msg)


def main() -> None:
    index_path = ROOT / "index.html"
    check(index_path.exists(), "Missing index.html")
    html = index_path.read_text(encoding="utf-8")

    # Head / SEO / PWA / CSP checks
    check('<html lang="en"' in html, "Default html lang must be 'en'")
    check('http-equiv="Content-Security-Policy"' in html, "Missing CSP meta tag")
    check('name="description"' in html, "Missing meta description")
    check('property="og:title"' in html, "Missing og:title")
    check('property="og:image"' in html, "Missing og:image")
    check('name="twitter:card"' in html, "Missing twitter:card")
    check('rel="manifest"' in html, "Missing manifest link")
    check('rel="canonical"' in html, "Missing canonical link")
    check('application/ld+json' in html, "Missing JSON-LD structured data")
    check('freehtml.dev' in html, "Missing freeHTML.dev home link")
    check('https://paypal.me/TekiDeki' in html, "Missing PayPal support link in index.html")
    check('navigator.serviceWorker.register("./sw.js")' in html, "Missing service worker registration")

    # Zero external script/stylesheet/font dependencies
    check(not re.search(r'<script[^>]+src="https?://', html, re.I), "External <script src> found")
    check(not re.search(r'<link[^>]+rel="stylesheet"[^>]+href="https?://', html, re.I), "External stylesheet found")

    # Required repo assets
    for req in [
        "LICENSE",
        "README.md",
        ".github/FUNDING.yml",
        "manifest.json",
        "sw.js",
        "robots.txt",
        "sitemap.xml",
        ".nojekyll",
        "icon.svg",
        "icon-192.png",
        "icon-512.png",
        "icon-maskable-512.png",
        "apple-touch-icon.png",
        "og.png",
        "DATABASE/commands.json",
        "DATABASE/categories.json",
        "DATABASE/platforms.json",
        "DATABASE/changelog.json",
        "DOCUMENTATION/MASTER-CATALOG.md",
        "scripts/uac.mjs",
        "scripts/uac-mcp.mjs",
        "package.json",
        "extension/manifest.json",
        "extension/manifest.firefox.json",
        "extension/popup.html",
        "extension/popup.js",
        "extension/content.js",
        "extension/commands-mini.json",
        "extension/icons/icon-16.png",
        "extension/icons/icon-32.png",
        "extension/icons/icon-48.png",
        "extension/icons/icon-128.png",
        "privacy.html",
        "PRIVACY.md",
        "scripts/build_store_assets.py",
        "userscript/universal-ai-commands.user.js",
        "userscript/bookmarklet.js",
        "userscript/bookmarklet.txt",
        "userscript/README.md",
        "tests/e2e-browser.mjs",
        ".github/workflows/release.yml",
    ]:
        check((ROOT / req).exists(), f"Missing required file: {req}")

    # Verify Userscript metadata & Bookmarklet integrity
    us_txt = (ROOT / "userscript/universal-ai-commands.user.js").read_text(encoding="utf-8")
    check("// ==UserScript==" in us_txt and "// ==/UserScript==" in us_txt, "Missing ==UserScript== header")
    check("GM_xmlhttpRequest" in us_txt, "Userscript must declare GM_xmlhttpRequest")
    bm_txt = (ROOT / "userscript/bookmarklet.txt").read_text(encoding="utf-8").strip()
    check(bm_txt.startswith("javascript:"), "bookmarklet.txt must start with javascript:")
    check('id="btn-install-free"' in html and 'id="bm-drag-link"' in html, "Missing Install ($0) modal in index.html")

    # Verify Firefox AMO & Edge Add-ons extension compliance
    for mf_rel, expect_gecko in [("extension/manifest.json", False), ("extension/manifest.firefox.json", True)]:
        mf = json.loads((ROOT / mf_rel).read_text(encoding="utf-8"))
        check(len(mf.get("description", "")) <= 132, f"{mf_rel} description exceeds 132 chars")
        check(("browser_specific_settings" in mf) == expect_gecko, f"{mf_rel} gecko setting mismatch")
    for js_rel in ["extension/popup.js", "extension/content.js"]:
        js_txt = (ROOT / js_rel).read_text(encoding="utf-8")
        check("innerHTML" not in js_txt and "eval(" not in js_txt, f"Unsafe DOM/eval found in {js_rel}")

    # Zero U+2014 em-dash check on repo docs and HTML
    for p in [
        ROOT / "README.md",
        ROOT / "index.html",
        ROOT / "manifest.json",
        ROOT / "privacy.html",
        ROOT / "PRIVACY.md",
        ROOT / "extension/README.md",
        ROOT / "userscript/README.md",
        ROOT / "DOCUMENTATION/README.md",
        ROOT / "DOCUMENTATION/NAMING-STANDARD.md",
        ROOT / "DOCUMENTATION/COMPATIBILITY.md",
        ROOT / "DOCUMENTATION/CHANGELOG-v1.1.md",
    ]:
        if p.exists():
            txt = p.read_text(encoding="utf-8")
            check("\u2014" not in txt, f"U+2014 em-dash found in {p.relative_to(ROOT)}")

    # Validate JSON database counts
    db = json.loads((ROOT / "DATABASE/commands.json").read_text(encoding="utf-8"))
    cats = json.loads((ROOT / "DATABASE/categories.json").read_text(encoding="utf-8"))
    cmds = db.get("commands", [])
    version = db.get("version", "")
    check(len(cmds) == 1060, f"Expected 1060 commands, got {len(cmds)}")
    ids = [c["id"] for c in cmds]
    check(len(ids) == len(set(ids)), "Duplicate command IDs found")
    d30 = [c for c in cmds if c["domain_id"] == "30"]
    check(len(d30) == 102, f"Expected 102 Domain 30 commands, got {len(d30)}")
    check(all(c["verified"] is True for c in d30), "All Domain 30 entries must have verified=True")

    # Verify README.md stays strictly synchronized with current release metadata
    readme_txt = (ROOT / "README.md").read_text(encoding="utf-8")
    check(f"v{version}" in readme_txt, f"README.md missing current version v{version}")
    check(f"{len(cmds):,}" in readme_txt, f"README.md missing current command count {len(cmds):,}")
    check(str(len(d30)) in readme_txt, f"README.md missing current Domain 30 count {len(d30)}")
    check(str(cats.get("total_categories", "")) in readme_txt, "README.md missing current category count")

    if ERRORS:
        print("STATIC AUDIT FAILED:")
        for e in ERRORS:
            print("  -", e)
        sys.exit(1)

    print(f"STATIC AUDIT PASSED: {len(cmds)} commands, 0 duplicates, PWA/SEO/CSP/zero-deps/zero-emdash OK.")


if __name__ == "__main__":
    main()
