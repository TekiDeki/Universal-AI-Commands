#!/usr/bin/env python3
"""
Self-contained single-file HTML generator for UNIVERSAL AI COMMANDS v1.1.
Zero external dependencies - designed for freeHTML.dev and offline browsers.
Supports 4 languages: RO, SR Ekavica Latin, SR Ekavica Cyrillic, EN.
"""

import html as html_mod
import json


def _pack_payload(payload: dict) -> dict:
    """Losslessly deduplicate repeated localized objects & arrays for a compact freeHTML.dev bundle."""
    pool: list = []
    pool_idx: dict[str, int] = {}

    def intern(obj) -> int:
        key = json.dumps(obj, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
        idx = pool_idx.get(key)
        if idx is None:
            idx = len(pool)
            pool_idx[key] = idx
            pool.append(obj)
        return idx

    def pack_loc(obj: dict) -> list[str]:
        # [ro, sr-Latn, sr-Cyrl, en] - saves ~36 bytes of repeated keys per localized object!
        return [obj["ro"], obj["sr-Latn"], obj["sr-Cyrl"], obj["en"]]

    packed_cmds = []
    default_date = payload["meta"]["verified_date"]
    for c in payload["commands"]:
        rec = [
            c["id"],                              # 0
            c["domain_id"],                       # 1
            c["category_id"],                     # 2
            intern(pack_loc(c["category"])),      # 3
            intern(pack_loc(c["subcategory"])),   # 4
            c["command"],                         # 5
            pack_loc(c["name"]),                  # 6
            pack_loc(c["description"]),           # 7
            pack_loc(c["purpose"]),               # 8
            c["example"],                         # 9
            intern(c["parameters"]),              # 10
            c["compatibility_class"],             # 11
            intern(pack_loc(c["compatibility_note"])),  # 12
            intern(c["platforms"]),               # 13
            c["synonyms"],                        # 14
            intern(pack_loc(c["restrictions"])),  # 15
            c["difficulty"],                      # 16
            1 if c["verified"] else 0,            # 17
        ]
        if c["verified_date"] != default_date:
            rec.append(c["verified_date"])        # 18 optional
        packed_cmds.append(rec)

    return {
        "meta": payload["meta"],
        "domains": payload["domains"],
        "platforms": payload["platforms"],
        "changelog": payload["changelog"],
        "pool": pool,
        "cmds": packed_cmds,
    }


def build_html(payload: dict) -> str:
    packed = _pack_payload(payload)
    # Safely serialize JSON for embedding inside <script type="application/json">
    # Prevent accidental </script> termination
    json_blob = json.dumps(packed, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    bm_attr = html_mod.escape(payload["meta"].get("bookmarklet_href", ""), quote=True)
    ver_str = html_mod.escape(payload["meta"]["version"], quote=True)

    return f'''<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; manifest-src 'self'; worker-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Universal AI Commands v2.0.0: 1,060 standardized AI commands across 30 domains, 102 verified native flags, native MCP Server, offline MV3 Browser Extension, Prompt Builder v2 (live {{variables}} & 5-Target Matrix), Optimizer, Linter (0-100), Fuzzy Search, SDK/MCP Export, 8 AI Configs & zero-dep CLI.">
<meta name="theme-color" content="#f6f7fb">
<meta property="og:title" content="Universal AI Commands v2.0 - Offline AI Prompt Studio, MCP Server & Extension">
<meta property="og:description" content="1,060 unique AI commands across 30 domains (102 verified native flags) with native MCP server, offline browser extension, live {{variables}}, 5-Target Matrix, Optimizer, Linter (0-100), Fuzzy Search, SDK/MCP Code Export & 8 AI Configs.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://tekideki.github.io/Universal-AI-Commands/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="manifest" href="manifest.json">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="canonical" href="https://tekideki.github.io/Universal-AI-Commands/">
<title>Universal AI Commands - Master Catalog v{payload["meta"]["version"]}</title>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebApplication","name":"Universal AI Commands","description":"Universal AI prompt studio v2.0 of 1,060 standardized AI commands across 30 domains with 102 verified native platform flags, native MCP server, offline MV3 browser extension, live variables, 5-Target Matrix, 14 Workflow Chains, 12 System Profiles, Prompt Diff A/B, Team Packs and 4 languages.","url":"https://tekideki.github.io/Universal-AI-Commands/","applicationCategory":"DeveloperApplication","operatingSystem":"Any","inLanguage":["en","ro","sr-Latn","sr-Cyrl"],"offers":{{"@type":"Offer","price":"0","priceCurrency":"USD"}}}}</script>
<style>
:root {{
  --bg: #f6f7fb;
  --surface: #ffffff;
  --surface-2: #f0f2f8;
  --surface-hover: #eaeef7;
  --border: #dfe4f0;
  --border-strong: #c8d0e4;
  --text: #131826;
  --text-muted: #55607a;
  --text-soft: #7b86a2;
  --accent: #3b5bdb;
  --accent-hover: #2f4bc4;
  --accent-soft: #edf2ff;
  --accent-text: #2b44b5;
  --emerald: #0ca678;
  --emerald-soft: #e6fcf5;
  --emerald-text: #087f5b;
  --amber: #d97706;
  --amber-soft: #fff8e6;
  --amber-text: #9a5204;
  --violet: #7c3aed;
  --violet-soft: #f3ecff;
  --violet-text: #5b21b6;
  --rose: #d6336c;
  --rose-soft: #fff0f6;
  --rose-text: #a61e4d;
  --warn-bg: #fff9db;
  --warn-border: #f5d669;
  --warn-text: #664d03;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
  --shadow-md: 0 6px 20px rgba(15, 23, 42, 0.08);
  --shadow-lg: 0 18px 46px rgba(15, 23, 42, 0.16);
  --radius: 12px;
  --radius-sm: 8px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans", "Liberation Sans", sans-serif;
  --font-mono: ui-monospace, "SFMono-Regular", Menlo, Monaco, Consolas, "Liberation Mono", monospace;
}}
[data-theme="dark"] {{
  --bg: #0c101b;
  --surface: #141a29;
  --surface-2: #1c2438;
  --surface-hover: #242f48;
  --border: #27324b;
  --border-strong: #39486b;
  --text: #eef2ff;
  --text-muted: #a6b2ce;
  --text-soft: #7c89a8;
  --accent: #6382ff;
  --accent-hover: #7c97ff;
  --accent-soft: rgba(99, 130, 255, 0.16);
  --accent-text: #a5b8ff;
  --emerald: #20c997;
  --emerald-soft: rgba(32, 201, 151, 0.14);
  --emerald-text: #63e6be;
  --amber: #f59f00;
  --amber-soft: rgba(245, 159, 0, 0.16);
  --amber-text: #ffd43b;
  --violet: #a78bfa;
  --violet-soft: rgba(167, 139, 250, 0.16);
  --violet-text: #c4b5fd;
  --rose: #f06595;
  --rose-soft: rgba(240, 101, 149, 0.15);
  --rose-text: #faa2c1;
  --warn-bg: rgba(245, 159, 0, 0.12);
  --warn-border: rgba(245, 159, 0, 0.35);
  --warn-text: #ffe066;
  --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.3);
  --shadow-md: 0 8px 24px rgba(0, 0, 0, 0.35);
  --shadow-lg: 0 22px 54px rgba(0, 0, 0, 0.55);
}}

*, *::before, *::after {{ box-sizing: border-box; }}
html, body {{ margin: 0; padding: 0; background: var(--bg); color: var(--text); font-family: var(--font-sans); line-height: 1.5; -webkit-font-smoothing: antialiased; }}
button, input, select, textarea {{ font-family: inherit; color: inherit; }}
button {{ cursor: pointer; }}

/* Top Header */
.topbar {{
  position: sticky; top: 0; z-index: 40;
  background: var(--surface); border-bottom: 1px solid var(--border);
  box-shadow: var(--shadow-sm);
}}
.topbar-inner {{
  max-width: 1520px; margin: 0 auto; padding: 12px 20px;
  display: flex; flex-wrap: wrap; align-items: center; gap: 12px; justify-content: space-between;
}}
.brand {{ display: flex; align-items: center; gap: 12px; min-width: 240px; }}
.brand-logo {{
  width: 40px; height: 40px; border-radius: 10px;
  background: linear-gradient(135deg, var(--accent), var(--violet));
  display: flex; align-items: center; justify-content: center; color: #fff;
  font-family: var(--font-mono); font-weight: 800; font-size: 17px; letter-spacing: -0.5px;
  flex-shrink: 0;
}}
.brand-title {{ font-size: 16px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.2; }}
.brand-sub {{ font-size: 12px; color: var(--text-muted); display: flex; align-items: center; gap: 6px; flex-wrap: wrap; }}
.ver-pill {{
  font-family: var(--font-mono); font-size: 11px; font-weight: 700;
  background: var(--accent-soft); color: var(--accent-text);
  padding: 1px 7px; border-radius: 999px;
}}

.topbar-controls {{ display: flex; align-items: center; gap: 8px; flex-wrap: wrap; }}
.lang-switch {{
  display: inline-flex; background: var(--surface-2); border: 1px solid var(--border);
  border-radius: 9px; padding: 3px; gap: 2px;
}}
.lang-btn {{
  border: none; background: transparent; padding: 5px 9px; border-radius: 6px;
  font-size: 12px; font-weight: 700; color: var(--text-muted); transition: all 0.15s;
}}
.lang-btn:hover {{ color: var(--text); }}
.lang-btn.active {{ background: var(--surface); color: var(--accent); box-shadow: var(--shadow-sm); }}

.btn {{
  display: inline-flex; align-items: center; gap: 6px;
  border: 1px solid var(--border); background: var(--surface);
  color: var(--text); padding: 7px 12px; border-radius: var(--radius-sm);
  font-size: 13px; font-weight: 600; transition: all 0.15s; white-space: nowrap;
}}
.btn:hover {{ background: var(--surface-2); border-color: var(--border-strong); }}
.btn-primary {{ background: var(--accent); border-color: var(--accent); color: #fff; }}
.btn-primary:hover {{ background: var(--accent-hover); border-color: var(--accent-hover); color: #fff; }}
.btn-sm {{ padding: 4px 9px; font-size: 12px; }}
.btn-icon {{ padding: 7px 9px; }}
.btn-ghost {{ border-color: transparent; background: transparent; }}
.btn-ghost:hover {{ background: var(--surface-2); }}
.btn-active {{ background: var(--accent-soft); border-color: var(--accent); color: var(--accent-text); }}

/* Nav Tabs Bar */
.navtabs {{
  background: var(--surface); border-bottom: 1px solid var(--border);
}}
.navtabs-inner {{
  max-width: 1520px; margin: 0 auto; padding: 0 20px;
  display: flex; align-items: center; gap: 4px; overflow-x: auto;
}}
.navtab {{
  border: none; background: transparent; padding: 11px 14px; font-size: 13px; font-weight: 600;
  color: var(--text-muted); border-bottom: 2px solid transparent;
  display: inline-flex; align-items: center; gap: 7px; white-space: nowrap; transition: all 0.15s;
}}
.navtab:hover {{ color: var(--text); }}
.navtab.active {{ color: var(--accent); border-bottom-color: var(--accent); }}
.nav-badge {{
  font-size: 11px; font-weight: 700; padding: 1px 7px; border-radius: 999px;
  background: var(--surface-2); color: var(--text-muted);
}}
.navtab.active .nav-badge {{ background: var(--accent-soft); color: var(--accent-text); }}

/* Main App Layout */
.layout {{
  max-width: 1520px; margin: 0 auto; padding: 18px 20px 80px;
  display: grid; grid-template-columns: 290px minmax(0, 1fr); gap: 20px; align-items: start;
}}
@media (max-width: 1020px) {{
  .layout {{ grid-template-columns: 1fr; }}
  .sidebar {{ position: static !important; max-height: none !important; }}
}}

/* Sidebar */
.sidebar {{
  position: sticky; top: 118px; max-height: calc(100vh - 134px); overflow-y: auto;
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 14px; box-shadow: var(--shadow-sm);
}}
.sidebar-section-title {{
  font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--text-soft); margin: 14px 6px 6px; display: flex; align-items: center; justify-content: space-between;
}}
.sidebar-section-title:first-child {{ margin-top: 2px; }}
.dom-item {{
  width: 100%; text-align: left; border: none; background: transparent;
  padding: 7px 9px; border-radius: 8px; display: flex; align-items: center; gap: 8px;
  font-size: 13px; color: var(--text); transition: all 0.12s; margin-bottom: 2px;
}}
.dom-item:hover {{ background: var(--surface-2); }}
.dom-item.active {{ background: var(--accent-soft); color: var(--accent-text); font-weight: 700; }}
.dom-num {{
  font-family: var(--font-mono); font-size: 11px; font-weight: 700;
  color: var(--text-soft); min-width: 22px;
}}
.dom-item.active .dom-num {{ color: var(--accent); }}
.dom-label {{ flex: 1; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.dom-count {{
  font-size: 11px; font-weight: 600; color: var(--text-soft);
  background: var(--surface-2); padding: 1px 6px; border-radius: 999px;
}}
.dom-item.active .dom-count {{ background: var(--surface); color: var(--accent-text); }}
.dom-item.platform-dom {{ border-left: 3px solid var(--emerald); }}

/* Stats Strip */
.stats-strip {{
  display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px; margin-bottom: 16px;
}}
@media (max-width: 720px) {{ .stats-strip {{ grid-template-columns: repeat(2, 1fr); }} }}
.stat-card {{
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 12px 14px; box-shadow: var(--shadow-sm);
}}
.stat-val {{ font-size: 22px; font-weight: 800; letter-spacing: -0.02em; line-height: 1.1; }}
.stat-lbl {{ font-size: 12px; color: var(--text-muted); margin-top: 3px; }}

/* Search & Filter Toolbar */
.toolbar {{
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 14px; margin-bottom: 14px; box-shadow: var(--shadow-sm);
}}
.search-row {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 10px; }}
.search-wrap {{ position: relative; flex: 1; min-width: 240px; }}
.search-wrap svg {{ position: absolute; left: 12px; top: 50%; transform: translateY(-50%); color: var(--text-soft); pointer-events: none; }}
.search-input {{
  width: 100%; padding: 10px 36px 10px 38px; border: 1px solid var(--border-strong);
  border-radius: 9px; background: var(--bg); font-size: 14px; outline: none; transition: border-color 0.15s;
}}
.search-input:focus {{ border-color: var(--accent); box-shadow: 0 0 0 3px var(--accent-soft); }}
.search-clear {{
  position: absolute; right: 8px; top: 50%; transform: translateY(-50%);
  border: none; background: transparent; color: var(--text-soft); font-size: 16px; padding: 2px 6px;
}}
.filters-grid {{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 8px;
}}
.filter-select {{
  width: 100%; padding: 8px 10px; border: 1px solid var(--border); border-radius: 8px;
  background: var(--surface-2); font-size: 12.5px; font-weight: 500; outline: none;
}}
.filter-select:focus {{ border-color: var(--accent); }}
.quick-row {{
  margin-top: 10px; padding-top: 10px; border-top: 1px solid var(--border);
  display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px;
}}
.quick-chips {{ display: flex; flex-wrap: wrap; gap: 6px; align-items: center; }}
.results-info {{ font-size: 12.5px; color: var(--text-muted); font-weight: 600; }}

/* Domain Warning Banner */
.warn-banner {{
  background: var(--warn-bg); border: 1px solid var(--warn-border); color: var(--warn-text);
  border-radius: var(--radius-sm); padding: 10px 14px; font-size: 13px; margin-bottom: 14px;
  display: flex; align-items: flex-start; gap: 10px;
}}

/* Command Cards Grid */
.cards-grid {{
  display: grid; grid-template-columns: repeat(auto-fill, minmax(330px, 1fr)); gap: 14px;
}}
@media (max-width: 480px) {{ .cards-grid {{ grid-template-columns: 1fr; }} }}

.card {{
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 15px; display: flex; flex-direction: column; gap: 9px;
  box-shadow: var(--shadow-sm); transition: transform 0.14s, border-color 0.14s, box-shadow 0.14s;
}}
.card:hover {{ border-color: var(--accent); box-shadow: var(--shadow-md); transform: translateY(-1px); }}
.card.is-platform {{ border-top: 3px solid var(--emerald); }}
.card.is-selected {{ border-color: var(--violet); box-shadow: 0 0 0 2px var(--violet-soft); }}

.card-head {{ display: flex; align-items: flex-start; justify-content: space-between; gap: 8px; }}
.cmd-token {{
  font-family: var(--font-mono); font-size: 15px; font-weight: 800;
  color: var(--accent-text); background: var(--accent-soft);
  padding: 4px 10px; border-radius: 7px; word-break: break-word; cursor: pointer;
  border: 1px solid transparent; transition: border-color 0.15s;
}}
.card.is-platform .cmd-token {{ background: var(--emerald-soft); color: var(--emerald-text); }}
.cmd-token:hover {{ border-color: currentColor; }}

.card-id {{ font-family: var(--font-mono); font-size: 11px; color: var(--text-soft); white-space: nowrap; }}
.card-title {{ font-size: 14.5px; font-weight: 700; line-height: 1.3; }}
.card-crumb {{ font-size: 11.5px; color: var(--text-soft); }}
.card-desc {{ font-size: 13px; color: var(--text-muted); line-height: 1.48; flex: 1; }}
.card-example {{
  font-family: var(--font-mono); font-size: 11.5px; color: var(--text);
  background: var(--surface-2); border: 1px solid var(--border);
  border-radius: 7px; padding: 8px 10px; overflow-x: auto; white-space: pre-wrap; word-break: break-word;
}}

.badges-row {{ display: flex; flex-wrap: wrap; gap: 5px; align-items: center; }}
.badge {{
  font-size: 10.5px; font-weight: 700; padding: 2px 7px; border-radius: 999px;
  display: inline-flex; align-items: center; gap: 4px; letter-spacing: 0.01em;
}}
.b-universal {{ background: var(--accent-soft); color: var(--accent-text); }}
.b-platform {{ background: var(--emerald-soft); color: var(--emerald-text); }}
.b-param {{ background: var(--amber-soft); color: var(--amber-text); }}
.b-workflow {{ background: var(--violet-soft); color: var(--violet-text); }}
.b-alias {{ background: var(--rose-soft); color: var(--rose-text); }}
.b-neutral {{ background: var(--surface-2); color: var(--text-muted); }}
.b-syn {{
  font-family: var(--font-mono); font-size: 11px; background: var(--surface-2);
  color: var(--text-muted); border: 1px solid var(--border); cursor: pointer;
  padding: 1px 6px; border-radius: 6px;
}}
.b-syn:hover {{ border-color: var(--accent); color: var(--accent); }}

.card-actions {{
  display: flex; flex-wrap: wrap; gap: 5px; padding-top: 8px; border-top: 1px solid var(--border);
  align-items: center; justify-content: space-between;
}}
.card-actions-left, .card-actions-right {{ display: flex; gap: 5px; flex-wrap: wrap; align-items: center; }}
.fav-star {{ font-size: 15px; line-height: 1; }}
.fav-star.on {{ color: #f59f00; }}

/* Pagination */
.pagination {{
  display: flex; justify-content: center; align-items: center; gap: 8px;
  margin-top: 20px; flex-wrap: wrap;
}}

/* Secondary Views (Prompt Builder, Platforms, Changelog, Docs) */
.panel {{
  background: var(--surface); border: 1px solid var(--border); border-radius: var(--radius);
  padding: 20px; box-shadow: var(--shadow-sm); margin-bottom: 16px;
}}
.panel h2 {{ margin: 0 0 8px; font-size: 19px; letter-spacing: -0.02em; }}
.panel h3 {{ margin: 16px 0 8px; font-size: 15px; }}
.panel p {{ margin: 0 0 10px; color: var(--text-muted); font-size: 13.5px; }}

/* Prompt Builder */
.builder-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
@media (max-width: 860px) {{ .builder-grid {{ grid-template-columns: 1fr; }} }}
.token-tray {{
  display: flex; flex-wrap: wrap; gap: 6px; min-height: 46px;
  padding: 10px; border: 1px dashed var(--border-strong); border-radius: 9px;
  background: var(--bg); margin-bottom: 12px; align-items: center;
}}
.tray-pill {{
  display: inline-flex; align-items: center; gap: 6px;
  font-family: var(--font-mono); font-size: 12.5px; font-weight: 700;
  padding: 4px 9px; border-radius: 7px; background: var(--accent-soft); color: var(--accent-text);
}}
.tray-pill.is-plat {{ background: var(--emerald-soft); color: var(--emerald-text); }}
.tray-pill button {{ border: none; background: transparent; font-weight: 800; padding: 0 2px; color: inherit; }}
.prompt-output {{
  width: 100%; min-height: 120px; padding: 12px; border: 1px solid var(--border-strong);
  border-radius: 9px; background: var(--surface-2); font-family: var(--font-mono);
  font-size: 12.5px; line-height: 1.55; resize: vertical;
}}

/* Tables (Changelog, Compare, Platforms, Audit) */
.data-table-wrap {{ overflow-x: auto; }}
table.data-table {{
  width: 100%; border-collapse: collapse; font-size: 13px;
}}
table.data-table th, table.data-table td {{
  text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); vertical-align: top;
}}
table.data-table th {{
  background: var(--surface-2); font-size: 11.5px; text-transform: uppercase;
  letter-spacing: 0.04em; color: var(--text-muted); font-weight: 700;
}}
table.data-table tr:hover td {{ background: var(--surface-2); }}
code.inline {{
  font-family: var(--font-mono); font-size: 12px; background: var(--surface-2);
  padding: 2px 6px; border-radius: 5px; border: 1px solid var(--border);
}}

/* Floating Compare / Builder Bar */
.floating-bar {{
  position: fixed; bottom: 18px; left: 50%; transform: translateX(-50%);
  z-index: 50; background: var(--text); color: var(--surface);
  padding: 10px 16px; border-radius: 999px; box-shadow: var(--shadow-lg);
  display: flex; align-items: center; gap: 12px; font-size: 13px; font-weight: 600;
}}
.floating-bar .btn {{ background: var(--accent); border-color: var(--accent); color: #fff; border-radius: 999px; }}
.floating-bar .btn-clear {{ background: transparent; border: 1px solid rgba(255,255,255,0.3); color: inherit; border-radius: 999px; padding: 5px 10px; font-size: 12px; }}

/* Modal */
.modal-backdrop {{
  position: fixed; inset: 0; z-index: 100; background: rgba(10, 14, 26, 0.62);
  display: none; align-items: center; justify-content: center; padding: 18px;
}}
.modal-backdrop.open {{ display: flex; }}
.modal {{
  background: var(--surface); border: 1px solid var(--border); border-radius: 14px;
  max-width: 860px; width: 100%; max-height: 90vh; display: flex; flex-direction: column;
  box-shadow: var(--shadow-lg); overflow: hidden;
}}
.modal-wide {{ max-width: 1060px; }}
.modal-header {{
  padding: 16px 20px; border-bottom: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between; gap: 12px;
}}
.modal-body {{ padding: 18px 20px; overflow-y: auto; flex: 1; }}
.modal-footer {{
  padding: 12px 20px; border-top: 1px solid var(--border);
  display: flex; justify-content: flex-end; gap: 8px; flex-wrap: wrap; background: var(--surface-2);
}}

/* 15-Field Spec Grid in Detail Modal */
.spec-grid {{
  display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px;
}}
@media (max-width: 640px) {{ .spec-grid {{ grid-template-columns: 1fr; }} }}
.spec-item {{ background: var(--surface-2); border: 1px solid var(--border); border-radius: 9px; padding: 10px 12px; }}
.spec-item.full {{ grid-column: 1 / -1; }}
.spec-k {{ font-size: 11px; font-weight: 800; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-soft); margin-bottom: 4px; }}
.spec-v {{ font-size: 13.5px; color: var(--text); word-break: break-word; }}

/* Form */
.form-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }}
@media (max-width: 640px) {{ .form-grid {{ grid-template-columns: 1fr; }} }}
.form-field {{ display: flex; flex-direction: column; gap: 4px; }}
.form-field.full {{ grid-column: 1 / -1; }}
.form-field label {{ font-size: 12px; font-weight: 700; color: var(--text-muted); }}
.form-field input, .form-field select, .form-field textarea {{
  padding: 8px 10px; border: 1px solid var(--border-strong); border-radius: 8px;
  background: var(--bg); font-size: 13px;
}}
.form-err {{ color: var(--rose); font-size: 12px; font-weight: 600; margin-top: 4px; }}

/* Toast */
.toast {{
  position: fixed; right: 20px; bottom: 20px; z-index: 200;
  background: var(--text); color: var(--surface); padding: 10px 16px;
  border-radius: 10px; font-size: 13px; font-weight: 600; box-shadow: var(--shadow-lg);
  opacity: 0; transform: translateY(10px); pointer-events: none; transition: all 0.2s;
}}
.toast.show {{ opacity: 1; transform: translateY(0); }}

/* Footer & Support */
.site-footer {{
  max-width: 1440px; margin: 28px auto 20px; padding: 16px 20px;
  border-top: 1px solid var(--border);
  display: flex; align-items: center; justify-content: space-between;
  gap: 12px; flex-wrap: wrap; font-size: 13px; color: var(--text-muted);
}}
.support-btn {{
  display: inline-flex; align-items: center; gap: 6px;
  margin-left: 8px; padding: 6px 12px; border-radius: 999px;
  border: 1px solid var(--border); background: var(--surface);
  color: var(--text); text-decoration: none; font-weight: 600; font-size: 12.5px;
  transition: all 0.15s;
}}
.support-btn:hover {{ border-color: var(--primary); color: var(--primary); }}

/* v1.2 Workbench: Compiler, Conflicts, Synergies, Palette, AI Config */
.compiler-box {{
  margin-top: 16px; padding-top: 16px; border-top: 1px solid var(--border);
}}
.compiler-tabs {{
  display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 10px;
}}
.compiler-tab {{
  padding: 6px 12px; border-radius: 8px; border: 1px solid var(--border);
  background: var(--surface-2); color: var(--text-muted); font-size: 12.5px;
  font-weight: 600; cursor: pointer; transition: all 0.15s;
}}
.compiler-tab:hover {{ border-color: var(--accent); color: var(--text); }}
.compiler-tab.active {{
  background: var(--accent); border-color: var(--accent); color: #fff;
}}
.conflict-box {{
  margin-bottom: 12px; padding: 10px 14px; border-radius: 10px;
  background: var(--rose-soft); border: 1px solid var(--rose); color: var(--rose-text);
  font-size: 12.5px; display: flex; flex-direction: column; gap: 8px;
}}
.conflict-row {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px; flex-wrap: wrap;
}}
.synergy-box {{
  margin-bottom: 12px; padding: 10px 14px; border-radius: 10px;
  background: var(--surface-2); border: 1px solid var(--border);
  display: flex; align-items: center; gap: 8px; flex-wrap: wrap; font-size: 12.5px;
}}
.synergy-chip {{
  display: inline-flex; align-items: center; gap: 5px;
  padding: 4px 10px; border-radius: 999px; border: 1px solid var(--border-strong);
  background: var(--surface); color: var(--text); font-family: var(--font-mono);
  font-size: 12px; cursor: pointer; transition: all 0.15s;
}}
.synergy-chip:hover {{ border-color: var(--accent); color: var(--accent); }}
.palette-modal {{ max-width: 660px; }}
.palette-input {{
  width: 100%; padding: 14px 16px; border: none; border-bottom: 1px solid var(--border);
  background: var(--surface); color: var(--text); font-size: 15px; outline: none;
}}
.palette-list {{ max-height: 380px; overflow-y: auto; padding: 6px; }}
.palette-item {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 9px 12px; border-radius: 8px; cursor: pointer; font-size: 13px;
}}
.palette-item:hover, .palette-item.active {{ background: var(--accent-soft); }}
.palette-item code {{ font-family: var(--font-mono); font-weight: 700; color: var(--accent); }}
.palette-meta {{ font-size: 11.5px; color: var(--text-muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }}
.palette-foot {{
  padding: 8px 14px; border-top: 1px solid var(--border); background: var(--surface-2);
  font-size: 11.5px; color: var(--text-muted); display: flex; gap: 14px; flex-wrap: wrap;
}}
.kbd {{
  display: inline-block; padding: 1px 6px; border-radius: 5px; border: 1px solid var(--border-strong);
  background: var(--surface); font-family: var(--font-mono); font-size: 11px; color: var(--text);
}}
.char-meter {{
  font-family: var(--font-mono); font-size: 12px; font-weight: 600;
  padding: 3px 9px; border-radius: 999px; background: var(--emerald-soft); color: var(--emerald-text);
}}
.char-meter.over {{ background: var(--rose-soft); color: var(--rose-text); }}

/* v1.3 Workflow Chains */
.wf-layout {{
  display: grid; grid-template-columns: 310px 1fr; gap: 18px; align-items: start;
}}
@media (max-width: 920px) {{ .wf-layout {{ grid-template-columns: 1fr; }} }}
.wf-list {{ display: flex; flex-direction: column; gap: 6px; }}
.wf-item {{
  text-align: left; width: 100%; padding: 10px 12px; border-radius: 10px;
  border: 1px solid var(--border); background: var(--surface); color: var(--text);
  cursor: pointer; transition: all 0.15s;
}}
.wf-item:hover {{ border-color: var(--accent); }}
.wf-item.active {{ border-color: var(--accent); background: var(--accent-soft); }}
.wf-item-title {{ font-weight: 700; font-size: 13px; margin-bottom: 3px; }}
.wf-item-sub {{ font-size: 11.5px; color: var(--text-muted); display: flex; justify-content: space-between; gap: 8px; }}
.wf-vars-grid {{
  display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 10px; margin: 14px 0 18px; padding: 14px; border-radius: 10px;
  background: var(--surface-2); border: 1px solid var(--border);
}}
.wf-step-card {{
  border: 1px solid var(--border); border-radius: 12px; padding: 14px;
  background: var(--surface); margin-bottom: 12px;
}}
.wf-step-head {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  flex-wrap: wrap; margin-bottom: 8px;
}}
.wf-step-num {{
  display: inline-flex; align-items: center; justify-content: center;
  width: 24px; height: 24px; border-radius: 50%; background: var(--accent);
  color: #fff; font-size: 12px; font-weight: 800; margin-right: 6px;
}}
.wf-step-prompt {{
  white-space: pre-wrap; font-family: var(--font-mono); font-size: 12.5px;
  line-height: 1.55; padding: 10px 12px; border-radius: 8px;
  background: var(--surface-2); border: 1px solid var(--border); margin: 8px 0 0;
}}

/* v1.4 Studio: Profiles, Prompt Diff A/B, Token Estimator & Team Packs */
.profile-grid {{
  display: grid; grid-template-columns: repeat(auto-fill, minmax(310px, 1fr));
  gap: 14px;
}}
.profile-card {{
  border: 1px solid var(--border); border-radius: 12px; padding: 14px;
  background: var(--surface); display: flex; flex-direction: column; gap: 8px;
}}
.profile-card h3 {{ margin: 0; font-size: 15px; }}
.profile-meta {{ font-size: 12px; color: var(--text-muted); }}
.diff-grid {{
  display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin-bottom: 14px;
}}
@media (max-width: 820px) {{ .diff-grid {{ grid-template-columns: 1fr; }} }}
.diff-box {{
  white-space: pre-wrap; font-family: var(--font-mono); font-size: 12.5px;
  line-height: 1.6; padding: 12px; border-radius: 10px;
  background: var(--surface-2); border: 1px solid var(--border); min-height: 96px;
}}
.diff-add {{ background: var(--emerald-soft); color: var(--emerald); padding: 1px 3px; border-radius: 4px; font-weight: 600; }}
.diff-del {{ background: var(--rose-soft); color: var(--rose-text); padding: 1px 3px; border-radius: 4px; text-decoration: line-through; }}
.limit-pills {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 6px; }}
.limit-pill {{
  font-family: var(--font-mono); font-size: 11.5px; font-weight: 700;
  padding: 3px 8px; border-radius: 999px; border: 1px solid var(--border);
  background: var(--surface-2); color: var(--text-muted);
}}
.limit-pill.ok {{ border-color: var(--emerald); color: var(--emerald); background: var(--emerald-soft); }}
.limit-pill.warn {{ border-color: var(--amber); color: var(--amber); background: var(--amber-soft); }}
.limit-pill.over {{ border-color: var(--rose); color: var(--rose-text); background: var(--rose-soft); }}
.pack-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }}
@media (max-width: 820px) {{ .pack-grid {{ grid-template-columns: 1fr; }} }}
.pack-card {{
  border: 1px solid var(--border); border-radius: 12px; padding: 16px;
  background: var(--surface-2);
}}

/* v1.5 Prompt Quality Linter & Project Workspaces */
.ws-bar {{
  display: flex; gap: 8px; flex-wrap: wrap; align-items: center;
  padding: 10px 12px; border-radius: 10px; margin-bottom: 12px;
  background: var(--surface-2); border: 1px solid var(--border);
}}
.linter-box {{
  border: 1px solid var(--border); border-radius: 10px; padding: 12px;
  margin-bottom: 12px; background: var(--surface-2);
}}
.linter-head {{
  display: flex; align-items: center; justify-content: space-between;
  gap: 10px; flex-wrap: wrap; margin-bottom: 8px;
}}
.score-badge {{
  font-family: var(--font-mono); font-size: 13px; font-weight: 800;
  padding: 3px 10px; border-radius: 999px;
}}
.score-A {{ background: var(--emerald-soft); color: var(--emerald); }}
.score-B {{ background: var(--accent-soft); color: var(--accent); }}
.score-C {{ background: var(--amber-soft); color: var(--amber); }}
.score-D {{ background: var(--rose-soft); color: var(--rose-text); }}

.hidden {{ display: none !important; }}

/* Print / PDF Export Stylesheet */
@media print {{
  .topbar, .navtabs, .sidebar, .toolbar, .qs-bar, .floating-bar, .card-actions, .pagination, .toast, .modal-backdrop, .site-footer {{ display: none !important; }}
  .layout {{ display: block; padding: 0; }}
  .cards-grid {{ display: block; }}
  .card {{ break-inside: avoid; margin-bottom: 10px; box-shadow: none; border: 1px solid #bbb; }}
  body {{ background: #fff; color: #000; }}
}}
.qs-bar {{ display:flex; align-items:center; gap:8px; flex-wrap:wrap; padding:10px 12px; margin-bottom:12px; border:1px solid var(--border); border-radius:var(--radius); background:var(--surface); }}
.qs-label {{ font-size:12px; font-weight:700; color:var(--text-muted); margin-right:2px; }}
.pb-vars-box {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(200px, 1fr)); gap:8px; padding:10px 12px; margin-bottom:14px; border:1px dashed var(--accent); border-radius:var(--radius); background:var(--surface-2); }}
.pb-vars-box label {{ display:flex; flex-direction:column; gap:3px; font-size:11.5px; font-weight:700; color:var(--text-muted); }}
.pb-vars-box input {{ padding:6px 8px; border-radius:6px; border:1px solid var(--border); background:var(--surface); color:var(--text); font-size:12.5px; }}
.matrix-grid {{ display:grid; grid-template-columns:repeat(auto-fit, minmax(260px, 1fr)); gap:10px; margin-top:12px; }}
.matrix-cell {{ border:1px solid var(--border); border-radius:10px; padding:10px; background:var(--surface); display:flex; flex-direction:column; gap:6px; }}
.matrix-cell textarea {{ width:100%; min-height:110px; font-family:var(--mono); font-size:11.5px; padding:8px; border-radius:6px; border:1px solid var(--border); background:var(--surface-2); color:var(--text); resize:vertical; }}
</style>
</head>
<body>

<header class="topbar">
  <div class="topbar-inner">
    <div class="brand">
      <a class="btn btn-sm" href="https://freehtml.dev/" style="text-decoration:none;" aria-label="freeHTML.dev home">← freeHTML.dev</a>
      <div class="brand-logo">/AI</div>
      <div>
        <div class="brand-title">UNIVERSAL AI COMMANDS</div>
        <div class="brand-sub">
          <span id="ui-subtitle">The Complete AI Prompt &amp; Command Encyclopedia</span>
          <span class="ver-pill">v{payload["meta"]["version"]}</span>
        </div>
      </div>
    </div>

    <div class="topbar-controls">
      <div class="lang-switch" role="group" aria-label="Language">
        <button class="lang-btn active" data-lang="en">EN</button>
        <button class="lang-btn" data-lang="ro">RO</button>
        <button class="lang-btn" data-lang="sr-Latn">SR</button>
        <button class="lang-btn" data-lang="sr-Cyrl">ЋИР</button>
      </div>
      <button class="btn" id="btn-palette" title="Command Palette (Ctrl+K)"><span class="kbd">Ctrl+K</span></button>
      <button class="btn" id="btn-keys" title="Keyboard Shortcuts (?)"><span class="kbd">?</span></button>
      <button class="btn" id="btn-install-free" title="Free Userscript &amp; Bookmarklet ($0)"><span id="ui-install-free">Install ($0)</span></button>
      <button class="btn" id="btn-aiconfig"><span id="ui-aiconfig">AI Config</span></button>
      <button class="btn" id="btn-add-cmd">+ <span id="ui-add-cmd">Add Command</span></button>
      <button class="btn" id="btn-audit"><span id="ui-audit">Validator</span></button>
      <button class="btn" id="btn-print-sheet" title="Print / Save PDF Cheatsheet"><span id="ui-print-sheet">Print / PDF</span></button>
      <button class="btn" id="btn-export-menu"><span id="ui-export">Export</span></button>
      <button class="btn btn-icon" id="btn-theme" title="Toggle Dark/Light">◐</button>
    </div>
  </div>
</header>

<nav class="navtabs">
  <div class="navtabs-inner">
    <button class="navtab active" data-view="catalog">
      <span id="tab-catalog">Command Catalog</span>
      <span class="nav-badge" id="badge-total">0</span>
    </button>
    <button class="navtab" data-view="builder">
      <span id="tab-builder">Prompt Builder</span>
      <span class="nav-badge" id="badge-builder">0</span>
    </button>
    <button class="navtab" data-view="workflows">
      <span id="tab-workflows">Workflow Chains</span>
      <span class="nav-badge" id="badge-workflows">14</span>
    </button>
    <button class="navtab" data-view="studio">
      <span id="tab-studio">Profiles &amp; Studio</span>
      <span class="nav-badge" id="badge-studio">12</span>
    </button>
    <button class="navtab" data-view="platforms">
      <span id="tab-platforms">Verified Platforms</span>
      <span class="nav-badge" id="badge-platforms">0</span>
    </button>
    <button class="navtab" data-view="changelog">
      <span id="tab-changelog">Changelog v1.0 → v1.1</span>
      <span class="nav-badge" id="badge-changelog">0</span>
    </button>
    <button class="navtab" data-view="standard">
      <span id="tab-standard">Standard &amp; Rules</span>
    </button>
  </div>
</nav>

<!-- VIEW 1: MAIN CATALOG -->
<div class="layout" id="view-catalog">
  <aside class="sidebar" id="domain-sidebar"></aside>

  <main>
    <div class="stats-strip" id="stats-strip"></div>

    <div class="toolbar">
      <div class="search-row">
        <div class="search-wrap">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>
          <input type="text" id="search-input" class="search-input" placeholder="Caută după /comandă, denumire, descriere sau sinonim... (apăsați /)">
          <button class="search-clear hidden" id="search-clear" title="Clear">×</button>
        </div>
        <button class="btn" id="btn-fav-only">★ <span id="ui-favs">Favorite</span> (<span id="fav-count">0</span>)</button>
        <button class="btn" id="btn-reset-filters"><span id="ui-reset">Resetează</span></button>
      </div>

      <div class="filters-grid">
        <select id="filter-category" class="filter-select"></select>
        <select id="filter-subcategory" class="filter-select"></select>
        <select id="filter-class" class="filter-select"></select>
        <select id="filter-platform" class="filter-select"></select>
        <select id="filter-difficulty" class="filter-select"></select>
      </div>

      <div class="quick-row">
        <div class="quick-chips">
          <button class="btn btn-sm" id="chip-all-types">Toate</button>
          <button class="btn btn-sm" id="chip-descriptive">Descriptive (01–29)</button>
          <button class="btn btn-sm" id="chip-platform">Platforme reale (30)</button>
          <button class="btn btn-sm" id="chip-verified">✓ Verificate</button>
        </div>
        <div class="results-info" id="results-info"></div>
      </div>
    </div>

    <div id="qs-bar" class="qs-bar">
      <span class="qs-label" id="qs-lbl">Quick-Start by Role:</span>
      <button class="btn btn-sm" data-qs-role="dev">Developer</button>
      <button class="btn btn-sm" data-qs-role="design">Designer / Visual</button>
      <button class="btn btn-sm" data-qs-role="writer">Writer / SEO</button>
      <button class="btn btn-sm" data-qs-role="security">Security Auditor</button>
      <button class="btn btn-sm" data-qs-role="media">Music / Video</button>
    </div>
    <div id="domain-warning" class="warn-banner hidden"></div>
    <div id="cards-grid" class="cards-grid"></div>
    <div id="pagination" class="pagination"></div>
  </main>
</div>

<!-- VIEW 2: PROMPT BUILDER -->
<div class="layout hidden" id="view-builder" style="grid-template-columns:1fr;max-width:1200px;">
  <div class="panel">
    <h2 id="pb-title">Generator Prompt Combinat (Prompt Builder)</h2>
    <p id="pb-desc">Selectează comenzi din catalog (apăsând "+ Prompt" pe orice card) sau adaugă rapid modificatori de control și parametri, introdu subiectul tău și obține atât sintaxa compactă cât și promptul natural extins universal.</p>

    <!-- v1.5 Project Workspaces Switcher -->
    <div class="ws-bar" id="ws-bar">
      <strong id="ws-label" style="font-size:12.5px;">Workspace:</strong>
      <select id="ws-select" class="filter-select" style="width:auto;min-width:190px;"></select>
      <input type="text" id="ws-name" class="search-input" style="max-width:190px;padding:6px 10px;font-size:12.5px;" placeholder="New workspace name...">
      <button class="btn btn-sm btn-primary" id="ws-save">+ Save Workspace</button>
      <button class="btn btn-sm" id="ws-delete" style="color:var(--rose);">Delete</button>
    </div>

    <div style="margin-bottom:10px;display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
      <select id="pb-quick-add" class="filter-select" style="max-width:340px;"></select>
      <button class="btn btn-primary btn-sm" id="pb-add-selected">+ <span id="pb-add-lbl">Add</span></button>
      <button class="btn btn-sm" id="pb-clear-all"><span id="pb-clear-lbl">Clear</span></button>
      <button class="btn btn-sm" id="pb-share">🔗 <span id="pb-share-lbl">Share Link</span></button>
      <button class="btn btn-sm" id="pb-open-aiconfig">⚙ <span id="pb-aiconfig-lbl">Export AI Config</span></button>
    </div>

    <div class="token-tray" id="pb-tray"></div>
    <div id="pb-conflicts" class="hidden"></div>
    <div id="pb-synergies" class="hidden"></div>
    <div id="pb-linter" class="linter-box"></div>

    <div class="form-field full" style="margin-bottom:10px;">
      <label for="pb-subject" id="pb-subject-lbl">Subiectul / Tema promptului tău (suportă variabile live {{{{variabila}}}})</label>
      <textarea id="pb-subject" rows="2" placeholder="Ex: Refactor {{{{module}}}} in {{{{stack}}}} for {{{{goal}}}}"></textarea>
    </div>
    <div id="pb-vars-box" class="pb-vars-box hidden"></div>

    <div class="builder-grid">
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
          <strong id="pb-compact-lbl" style="font-size:13px;">1. Catalog Syntax (/commands)</strong>
          <button class="btn btn-sm btn-primary" id="pb-copy-compact">Copy</button>
        </div>
        <textarea id="pb-out-compact" class="prompt-output" readonly></textarea>
      </div>
      <div>
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
          <strong id="pb-expanded-lbl" style="font-size:13px;">2. Universal Natural-Language Prompt</strong>
          <button class="btn btn-sm btn-primary" id="pb-copy-expanded">Copy</button>
        </div>
        <textarea id="pb-out-expanded" class="prompt-output" readonly></textarea>
      </div>
    </div>

    <div class="compiler-box">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:8px;">
        <strong id="pb-compiler-title" style="font-size:14px;">3. Multi-Platform Native Compiler</strong>
        <div style="display:flex;gap:6px;flex-wrap:wrap;align-items:center;">
          <span id="pb-token-meter" class="char-meter">0 tok · 0 chars</span>
          <button class="btn btn-sm" id="pb-cap-a" title="Send compiled output to Diff Slot A">Diff A</button>
          <button class="btn btn-sm" id="pb-cap-b" title="Send compiled output to Diff Slot B">Diff B</button>
          <select id="pb-curl-provider" class="filter-select" style="width:auto;padding:4px 8px;font-size:12px;" title="API Provider">
            <option value="openai">OpenAI</option>
            <option value="anthropic">Anthropic</option>
            <option value="gemini">Gemini</option>
          </select>
          <select id="pb-code-lang" class="filter-select" style="width:auto;padding:4px 8px;font-size:12px;" title="Code Export Format">
            <option value="curl">cURL</option>
            <option value="python">Python SDK</option>
            <option value="ts">TypeScript</option>
            <option value="mcp">MCP JSON</option>
          </select>
          <button class="btn btn-sm" id="pb-matrix-toggle" title="Compare all 5 target platforms side-by-side">5-Target Matrix</button>
          <button class="btn btn-sm" id="pb-copy-curl">Copy Code</button>
          <button class="btn btn-sm btn-primary" id="pb-copy-compiled">Copy Compiled</button>
        </div>
      </div>
      <div class="compiler-tabs" id="pb-compiler-tabs" role="tablist">
        <button class="compiler-tab active" data-target="midjourney">Midjourney</button>
        <button class="compiler-tab" data-target="sd">Stable Diffusion / ComfyUI</button>
        <button class="compiler-tab" data-target="llm">ChatGPT / Claude / Gemini</button>
        <button class="compiler-tab" data-target="suno">Suno / Udio</button>
        <button class="compiler-tab" data-target="video">Runway / Kling / Sora</button>
      </div>
      <div id="pb-compiled-note" style="font-size:12px;color:var(--text-muted);margin-bottom:6px;"></div>
      <textarea id="pb-out-compiled" class="prompt-output" style="min-height:150px;" readonly></textarea>
      <div id="pb-matrix-grid" class="matrix-grid hidden"></div>
    </div>

    <div class="compiler-box" id="pb-history-box" style="margin-top:14px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
        <strong id="pb-hist-title" style="font-size:13.5px;">4. Local Prompt History &amp; Snapshots</strong>
        <div style="display:flex;gap:6px;flex-wrap:wrap;">
          <button class="btn btn-sm btn-primary" id="pb-save-hist">+ Save Snapshot</button>
          <button class="btn btn-sm" id="pb-clear-hist">Clear History</button>
        </div>
      </div>
      <div id="pb-history-list" style="display:grid;gap:6px;"></div>
    </div>
  </div>
</div>

<!-- VIEW 2B: WORKFLOW CHAINS (v1.3) -->
<div class="layout hidden" id="view-workflows" style="grid-template-columns:1fr;max-width:1320px;">
  <div class="panel">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;margin-bottom:14px;">
      <div>
        <h2 id="wf-title" style="margin-bottom:4px;">Multi-Step AI Workflow Chains</h2>
        <p id="wf-desc" style="margin:0;color:var(--text-muted);font-size:13.5px;">Fill the template variables once and populate every step automatically. Copy step-by-step, send any step straight to the Multi-Platform Compiler, or create your own custom chain.</p>
      </div>
      <button class="btn btn-primary btn-sm" id="btn-new-wf">+ <span id="wf-new-lbl">New Workflow</span></button>
    </div>

    <div class="compiler-tabs" id="wf-cat-tabs" style="margin-bottom:14px;">
      <button class="compiler-tab active" data-wfcat="all">All</button>
      <button class="compiler-tab" data-wfcat="dev">Dev &amp; Security</button>
      <button class="compiler-tab" data-wfcat="creative">Creative &amp; Media</button>
      <button class="compiler-tab" data-wfcat="business">Business &amp; Marketing</button>
      <button class="compiler-tab" data-wfcat="research">Research &amp; Learning</button>
      <button class="compiler-tab" data-wfcat="compliance">Legal &amp; Wellness</button>
    </div>

    <div class="wf-layout">
      <div class="wf-list" id="wf-list"></div>
      <div id="wf-detail"></div>
    </div>
  </div>
</div>

<!-- VIEW 2C: PROFILES, DIFF A/B & TEAM PACKS STUDIO (v1.4) -->
<div class="layout hidden" id="view-studio" style="grid-template-columns:1fr;max-width:1320px;">
  <div class="panel">
    <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;margin-bottom:14px;">
      <div>
        <h2 id="st-title" style="margin-bottom:4px;">System Profiles, Prompt Diff A/B &amp; Team Packs</h2>
        <p id="st-desc" style="margin:0;color:var(--text-muted);font-size:13.5px;">Export curated system personas to AGENTS.md, CLAUDE.md, .cursorrules or Copilot; compare prompt variants with token/limit estimates; backup or share Team Packs (.uac.json).</p>
      </div>
    </div>

    <div class="compiler-tabs" id="st-subtabs" style="margin-bottom:16px;">
      <button class="compiler-tab active" data-sttab="profiles" id="st-tab-profiles">System Profiles (12)</button>
      <button class="compiler-tab" data-sttab="optimizer" id="st-tab-opt">Prompt Optimizer</button>
      <button class="compiler-tab" data-sttab="diff" id="st-tab-diff">Prompt Diff A/B &amp; Tokens</button>
      <button class="compiler-tab" data-sttab="packs" id="st-tab-packs">Team Packs (.uac.json)</button>
    </div>

    <!-- SUB-VIEW 1: SYSTEM PROFILES -->
    <div id="st-pane-profiles">
      <div class="profile-grid" id="st-profiles-grid"></div>
    </div>

    <!-- SUB-VIEW 1B: PROMPT OPTIMIZER / REVERSE-ENGINEER (v1.6) -->
    <div id="st-pane-optimizer" class="hidden">
      <p id="opt-desc" style="font-size:13px;color:var(--text-muted);margin-top:0;">Paste any raw prompt (from ChatGPT, Claude, Midjourney, Stable Diffusion, Suno, or scratch). The Optimizer auto-detects the platform, extracts matching commands, scores quality before vs. after, and upgrades it in one click.</p>
      <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
        <button class="btn btn-sm" data-opt-sample="dev">Sample: Bugfix Prompt</button>
        <button class="btn btn-sm" data-opt-sample="mj">Sample: Midjourney Photo</button>
        <button class="btn btn-sm" data-opt-sample="suno">Sample: Suno Track</button>
      </div>
      <div class="diff-grid">
        <div>
          <label for="opt-input" style="font-weight:700;font-size:13px;display:block;margin-bottom:4px;">Raw Input Prompt</label>
          <textarea id="opt-input" class="prompt-output" style="min-height:170px;" placeholder="Paste any prompt here... e.g. 'Fix my node auth bug where refresh token fails on parallel requests'"></textarea>
          <div id="opt-meta" class="limit-pills"></div>
        </div>
        <div>
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-bottom:4px;">
            <label for="opt-out" style="font-weight:700;font-size:13px;">Upgraded Compiled Prompt</label>
            <div style="display:flex;gap:6px;">
              <button class="btn btn-sm btn-primary" id="opt-to-builder">Upgrade &amp; Open in Builder</button>
              <button class="btn btn-sm" id="opt-copy">Copy</button>
            </div>
          </div>
          <textarea id="opt-out" class="prompt-output" style="min-height:170px;" readonly></textarea>
          <div id="opt-upgrades" class="limit-pills"></div>
        </div>
      </div>
    </div>

    <!-- SUB-VIEW 2: PROMPT DIFF A/B & TOKEN ESTIMATOR -->
    <div id="st-pane-diff" class="hidden">
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:12px;">
        <button class="btn btn-sm" id="diff-load-builder-a">Load Builder -&gt; A</button>
        <button class="btn btn-sm" id="diff-load-builder-b">Load Builder -&gt; B</button>
        <button class="btn btn-sm" id="diff-swap">Swap A &lt;-&gt; B</button>
        <button class="btn btn-sm btn-primary" id="diff-save-snap">Save Snapshot A</button>
        <button class="btn btn-sm" id="diff-clear">Clear</button>
      </div>
      <div class="diff-grid">
        <div>
          <label for="diff-a" style="font-weight:700;font-size:13px;display:block;margin-bottom:4px;">Variant A (Baseline)</label>
          <textarea id="diff-a" class="prompt-output" style="min-height:150px;" placeholder="Paste Variant A or click 'Load Builder -> A'..."></textarea>
          <div id="diff-limits-a" class="limit-pills"></div>
        </div>
        <div>
          <label for="diff-b" style="font-weight:700;font-size:13px;display:block;margin-bottom:4px;">Variant B (Candidate)</label>
          <textarea id="diff-b" class="prompt-output" style="min-height:150px;" placeholder="Paste Variant B or click 'Load Builder -> B'..."></textarea>
          <div id="diff-limits-b" class="limit-pills"></div>
        </div>
      </div>
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px;margin-bottom:6px;">
        <strong id="diff-heading" style="font-size:13.5px;">Word-by-Word Visual Diff (A -&gt; B)</strong>
        <span id="diff-stats" class="char-meter">0 added · 0 removed</span>
      </div>
      <div id="diff-out" class="diff-box"></div>
      <div style="margin-top:16px;">
        <strong style="font-size:13px;display:block;margin-bottom:6px;" id="diff-snaps-title">Saved Local Snapshots</strong>
        <div id="diff-snaps" style="display:flex;flex-wrap:wrap;gap:8px;"></div>
      </div>
    </div>

    <!-- SUB-VIEW 3: TEAM PACKS & BACKUP (.uac.json) -->
    <div id="st-pane-packs" class="hidden">
      <div class="pack-grid">
        <div class="pack-card">
          <h3 style="margin-top:0;font-size:15px;" id="pk-export-title">Export Workspace / Team Pack</h3>
          <p style="font-size:13px;color:var(--text-muted);" id="pk-export-desc">Bundle your custom commands, custom workflow chains, favorites, and saved prompt snapshots into a single portable .uac.json file or zero-server #pack=... URL.</p>
          <div id="pk-summary" class="limit-pills" style="margin-bottom:14px;"></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <button class="btn btn-primary btn-sm" id="pk-download">Download .uac.json</button>
            <button class="btn btn-sm" id="pk-copy-json">Copy Pack JSON</button>
            <button class="btn btn-sm" id="pk-share-hash">🔗 Share #pack= Link</button>
          </div>
        </div>
        <div class="pack-card">
          <h3 style="margin-top:0;font-size:15px;" id="pk-import-title">Import &amp; Smart Merge Pack</h3>
          <p style="font-size:13px;color:var(--text-muted);" id="pk-import-desc">Merge a teammate's .uac.json file without overwriting existing commands or workflows. Duplicates are safely skipped.</p>
          <div style="margin-bottom:10px;">
            <input type="file" id="pk-file" accept=".json,.uac.json" style="font-size:12.5px;">
          </div>
          <textarea id="pk-paste" class="prompt-output" style="min-height:110px;margin-bottom:10px;" placeholder='Or paste .uac.json content here...'></textarea>
          <div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap;">
            <button class="btn btn-primary btn-sm" id="pk-merge-btn">Merge Pack</button>
            <span id="pk-status" style="font-size:12.5px;color:var(--text-muted);"></span>
          </div>
        </div>
      </div>
    </div>
  </div>
</div>

<!-- VIEW 3: VERIFIED PLATFORMS -->
<div class="layout hidden" id="view-platforms" style="grid-template-columns:1fr;max-width:1280px;">
  <div class="panel">
    <h2 id="pl-title">Platforme AI Verificate & Sintaxă Nativă</h2>
    <p id="pl-desc">Separarea strictă dintre comenzile descriptive universale (Domeniile 01–29) și comenzile / parametrii reali ai platformelor (Domeniul 30).</p>
    <div class="data-table-wrap">
      <table class="data-table" id="platforms-table"></table>
    </div>
  </div>
</div>

<!-- VIEW 4: CHANGELOG -->
<div class="layout hidden" id="view-changelog" style="grid-template-columns:1fr;max-width:1280px;">
  <div class="panel">
    <h2 id="cl-title">Raport Audit & Modificări (v1.0 → v1.1)</h2>
    <p id="cl-desc">Toate corectările aplicate automat conform Regulilor de Standardizare (Partea VI): eliminarea spațiilor, normalizarea majusculelor, corectarea erorilor de tastare, eliminarea duplicatelor prin diferențiere de scop și adăugarea Domeniului 30.</p>
    <div class="data-table-wrap">
      <table class="data-table" id="changelog-table"></table>
    </div>
  </div>
  <div class="panel" id="user-history-panel">
    <h3 id="cl-user-title">Istoric modificări locale (Browser)</h3>
    <div id="user-history-list"></div>
  </div>
</div>

<!-- VIEW 5: STANDARD & RULES -->
<div class="layout hidden" id="view-standard" style="grid-template-columns:1fr;max-width:1180px;">
  <div class="panel" id="standard-content"></div>
</div>

<!-- FLOATING COMPARE BAR -->
<div class="floating-bar hidden" id="compare-bar">
  <span id="compare-bar-text">0 selected</span>
  <button class="btn btn-sm" id="btn-open-compare">Compară</button>
  <button class="btn-clear" id="btn-clear-compare">×</button>
</div>

<!-- DETAIL MODAL (15-FIELD RECORD) -->
<div class="modal-backdrop" id="detail-modal">
  <div class="modal">
    <div class="modal-header">
      <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap;">
        <span class="cmd-token" id="dm-cmd"></span>
        <span class="card-id" id="dm-id"></span>
        <span id="dm-class-badge"></span>
      </div>
      <button class="btn btn-sm btn-ghost" data-close="detail-modal">✕</button>
    </div>
    <div class="modal-body" id="dm-body"></div>
    <div class="modal-footer" id="dm-footer"></div>
  </div>
</div>

<!-- COMPARE MODAL -->
<div class="modal-backdrop" id="compare-modal">
  <div class="modal modal-wide">
    <div class="modal-header">
      <strong id="cm-title">Comparație comenzi</strong>
      <button class="btn btn-sm btn-ghost" data-close="compare-modal">✕</button>
    </div>
    <div class="modal-body" id="cm-body"></div>
    <div class="modal-footer">
      <button class="btn" data-close="compare-modal">OK</button>
    </div>
  </div>
</div>

<!-- ADD / EDIT CUSTOM COMMAND MODAL -->
<div class="modal-backdrop" id="add-modal">
  <div class="modal">
    <div class="modal-header">
      <strong id="am-title">Adaugă comandă personalizată</strong>
      <button class="btn btn-sm btn-ghost" data-close="add-modal">✕</button>
    </div>
    <div class="modal-body">
      <form id="custom-cmd-form" class="form-grid">
        <div class="form-field">
          <label for="f-cmd" id="fl-cmd">Comandă (/command) *</label>
          <input id="f-cmd" required placeholder="/mycustomcommand">
          <div class="form-err" id="f-cmd-err"></div>
        </div>
        <div class="form-field">
          <label for="f-domain" id="fl-domain">Domeniu *</label>
          <select id="f-domain"></select>
        </div>
        <div class="form-field">
          <label for="f-name" id="fl-name">Denumire *</label>
          <input id="f-name" required placeholder="Ex: My Custom Command">
        </div>
        <div class="form-field">
          <label for="f-class" id="fl-class">Clasă compatibilitate *</label>
          <select id="f-class">
            <option value="UNIVERSAL PROMPT">UNIVERSAL PROMPT</option>
            <option value="CUSTOM ALIAS">CUSTOM ALIAS</option>
            <option value="WORKFLOW ACTION">WORKFLOW ACTION</option>
            <option value="PLATFORM COMMAND">PLATFORM COMMAND</option>
            <option value="MODEL PARAMETER">MODEL PARAMETER</option>
          </select>
        </div>
        <div class="form-field">
          <label for="f-cat" id="fl-cat">Categorie</label>
          <input id="f-cat" placeholder="Ex: Custom Category">
        </div>
        <div class="form-field">
          <label for="f-diff" id="fl-diff">Dificultate</label>
          <select id="f-diff">
            <option value="beginner">Beginner</option>
            <option value="intermediate">Intermediate</option>
            <option value="advanced">Advanced</option>
          </select>
        </div>
        <div class="form-field full">
          <label for="f-desc" id="fl-desc">Descriere *</label>
          <textarea id="f-desc" rows="2" required placeholder="Ce face această comandă..."></textarea>
        </div>
        <div class="form-field full">
          <label for="f-purpose" id="fl-purpose">Scop</label>
          <input id="f-purpose" placeholder="Când se utilizează...">
        </div>
        <div class="form-field full">
          <label for="f-example" id="fl-example">Exemplu de utilizare *</label>
          <input id="f-example" required placeholder="/mycustomcommand example prompt...">
        </div>
        <div class="form-field">
          <label for="f-params" id="fl-params">Parametri recomandați (separați prin virgulă)</label>
          <input id="f-params" placeholder="/4k, /highdetail">
        </div>
        <div class="form-field">
          <label for="f-syns" id="fl-syns">Sinonime (separate prin virgulă)</label>
          <input id="f-syns" placeholder="/alias1, /alias2">
        </div>
      </form>
    </div>
    <div class="modal-footer">
      <button class="btn" data-close="add-modal" id="am-cancel">Anulează</button>
      <button class="btn btn-primary" id="am-save">Salvează comanda</button>
    </div>
  </div>
</div>

<!-- EXPORT MODAL -->
<div class="modal-backdrop" id="export-modal">
  <div class="modal" style="max-width:560px;">
    <div class="modal-header">
      <strong id="em-title">Export Bibliotecă</strong>
      <button class="btn btn-sm btn-ghost" data-close="export-modal">✕</button>
    </div>
    <div class="modal-body">
      <p id="em-desc" style="color:var(--text-muted);font-size:13.5px;margin-top:0;">Alege domeniul de export și formatul dorit (TXT, CSV, JSON sau PDF tipăribil) în limba activă.</p>
      <div style="margin-bottom:14px;">
        <label style="display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;margin-bottom:6px;">
          <input type="radio" name="exp-scope" value="filtered" checked> <span id="em-filtered">Doar rezultatele filtrate curente</span>
        </label>
        <label style="display:flex;align-items:center;gap:8px;font-size:13px;font-weight:600;">
          <input type="radio" name="exp-scope" value="all"> <span id="em-all">Întregul catalog (inclusiv comenzile personalizate)</span>
        </label>
      </div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;">
        <button class="btn btn-primary" data-exp="json">Export JSON (.json)</button>
        <button class="btn btn-primary" data-exp="csv">Export CSV (.csv)</button>
        <button class="btn btn-primary" data-exp="txt">Export TXT (.txt)</button>
        <button class="btn btn-primary" data-exp="pdf">Export PDF (Print)</button>
      </div>
      <hr style="border:none;border-top:1px solid var(--border);margin:16px 0;">
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;justify-content:space-between;">
        <label class="btn btn-sm" style="cursor:pointer;">
          <span id="em-import">Import JSON personalizat</span>
          <input type="file" id="import-json-input" accept=".json" style="display:none;">
        </label>
        <button class="btn btn-sm" id="btn-reset-storage" style="color:var(--rose);">Reset local data</button>
      </div>
    </div>
  </div>
</div>

<!-- AUDIT / VALIDATOR MODAL -->
<div class="modal-backdrop" id="audit-modal">
  <div class="modal">
    <div class="modal-header">
      <strong id="au-title">Validator Standard & Detectare Duplicate (Partea VI)</strong>
      <button class="btn btn-sm btn-ghost" data-close="audit-modal">✕</button>
    </div>
    <div class="modal-body" id="au-body"></div>
    <div class="modal-footer">
      <button class="btn" data-close="audit-modal">OK</button>
    </div>
  </div>
</div>

<!-- EXECUTABLE AI CONFIG EXPORTER MODAL -->
<div class="modal-backdrop" id="aiconfig-modal">
  <div class="modal" style="max-width:760px;">
    <div class="modal-header">
      <strong id="ac-title">Executable AI Config Exporter</strong>
      <button class="btn btn-sm btn-ghost" data-close="aiconfig-modal">✕</button>
    </div>
    <div class="modal-body">
      <p id="ac-desc" style="color:var(--text-muted);font-size:13px;margin-top:0;">Turn catalog commands into real executable slash aliases inside Claude Code, Cursor, ChatGPT Custom Instructions, or API system prompts.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin-bottom:12px;">
        <label style="font-size:12.5px;font-weight:600;">
          <span id="ac-src-lbl">Source:</span>
          <select id="ac-source" class="filter-select" style="width:auto;display:inline-block;margin-left:6px;">
            <option value="builder">Prompt Builder</option>
            <option value="favorites">Favorites</option>
            <option value="filtered">Filtered Catalog (top 25)</option>
            <option value="starter">Starter Dev &amp; Writing Pack (12)</option>
          </select>
        </label>
        <label style="font-size:12.5px;font-weight:600;">
          <span id="ac-fmt-lbl">Target:</span>
          <select id="ac-format" class="filter-select" style="width:auto;display:inline-block;margin-left:6px;">
            <option value="claude">CLAUDE.md (Claude Code)</option>
            <option value="agents">AGENTS.md (OpenAI Codex / Universal Agents)</option>
            <option value="gemini">GEMINI.md (Google Gemini CLI)</option>
            <option value="windsurf">.windsurfrules (Windsurf Cascade)</option>
            <option value="cursor">.cursorrules (Cursor IDE)</option>
            <option value="copilot">.github/copilot-instructions.md (GitHub Copilot)</option>
            <option value="chatgpt">ChatGPT Custom Instructions (1,500 char limit)</option>
            <option value="api">API System Prompt JSON</option>
          </select>
        </label>
        <span id="ac-meter" class="char-meter">0 chars</span>
      </div>
      <textarea id="ac-preview" class="prompt-output" style="min-height:280px;"></textarea>
    </div>
    <div class="modal-footer">
      <button class="btn" id="ac-copy">Copy</button>
      <button class="btn btn-primary" id="ac-download">Download File</button>
      <button class="btn" data-close="aiconfig-modal">Close</button>
    </div>
  </div>
</div>

<!-- COMMAND PALETTE MODAL (Ctrl+K) -->
<div class="modal-backdrop" id="palette-modal">
  <div class="modal palette-modal">
    <input type="text" id="palette-input" class="palette-input" autocomplete="off" placeholder="Search 1,060 commands... (e.g. /35mmfilm, --ar, /model)">
    <div id="palette-list" class="palette-list"></div>
    <div class="palette-foot">
      <span><span class="kbd">↑</span> <span class="kbd">↓</span> <span id="pal-nav">Navigate</span></span>
      <span><span class="kbd">Enter</span> <span id="pal-copy">Copy command</span></span>
      <span><span class="kbd">Shift+Enter</span> <span id="pal-add">Add to Builder</span></span>
      <span><span class="kbd">Esc</span> <span id="pal-close">Close</span></span>
    </div>
  </div>
</div>

<!-- KEYBOARD SHORTCUTS MODAL (v1.6) -->
<div class="modal-backdrop" id="keys-modal">
  <div class="modal" style="max-width:520px;">
    <div class="modal-header">
      <strong id="km-title">Keyboard Shortcuts</strong>
      <button class="btn btn-sm btn-ghost" data-close="keys-modal">✕</button>
    </div>
    <div class="modal-body">
      <table class="matrix-table">
        <tbody>
          <tr><td><span class="kbd">/</span></td><td>Focus instant catalog search</td></tr>
          <tr><td><span class="kbd">Ctrl</span> + <span class="kbd">K</span> / <span class="kbd">⌘K</span></td><td>Open Command Palette (1,060 commands)</td></tr>
          <tr><td><span class="kbd">↑</span> / <span class="kbd">↓</span></td><td>Navigate Command Palette results</td></tr>
          <tr><td><span class="kbd">Enter</span></td><td>Copy highlighted command in Palette</td></tr>
          <tr><td><span class="kbd">Shift</span> + <span class="kbd">Enter</span></td><td>Add highlighted command to Prompt Builder</td></tr>
          <tr><td><span class="kbd">?</span></td><td>Open this Keyboard Shortcuts cheatsheet</td></tr>
          <tr><td><span class="kbd">Esc</span></td><td>Close any open modal or Palette</td></tr>
        </tbody>
      </table>
    </div>
    <div class="modal-footer">
      <button class="btn btn-primary" data-close="keys-modal">OK</button>
    </div>
  </div>
</div>

<!-- FREE ZERO-COST INSTALL MODAL (Userscript + Bookmarklet + Unpacked/MCP) -->
<div class="modal-backdrop" id="install-modal">
  <div class="modal" style="max-width:740px;">
    <div class="modal-header">
      <strong id="im-title">Zero-Cost Browser Install ($0)</strong>
      <button class="btn btn-sm btn-ghost" data-close="install-modal">✕</button>
    </div>
    <div class="modal-body">
      <p id="im-desc" style="color:var(--text-muted);font-size:13px;margin-top:0;">Use all 1,060 AI commands &amp; 102 native flags inside ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, and Copilot with zero store fees and zero tracking.</p>
      <div style="display:grid;gap:12px;">
        <div style="border:1px solid var(--border);border-radius:10px;padding:12px;background:var(--surface-2);">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
            <strong>1. 1-Click Userscript (Full 1,060 Commands, Offline Alt+K)</strong>
            <span class="ver-pill">Chrome · Edge · Firefox · Safari · Brave</span>
          </div>
          <p style="font-size:12.5px;color:var(--text-muted);margin:0 0 10px;">Works with free open-source <strong>Violentmonkey</strong> or <strong>Tampermonkey</strong>. Caches all 1,060 commands locally after first load and bypasses page CSP.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <a class="btn btn-primary btn-sm" id="im-us-link" href="./userscript/universal-ai-commands.user.js" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">Install Userscript (.user.js)</a>
            <button class="btn btn-sm" id="im-copy-us">Copy Userscript URL</button>
            <a class="btn btn-sm" href="https://violentmonkey.github.io/" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">Get Violentmonkey (Free) ↗</a>
          </div>
        </div>
        <div style="border:1px solid var(--border);border-radius:10px;padding:12px;background:var(--surface-2);">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
            <strong>2. Drag &amp; Drop Bookmarklet (Zero Extensions, CSP-Safe)</strong>
            <span class="ver-pill">Any Browser · $0</span>
          </div>
          <p style="font-size:12.5px;color:var(--text-muted);margin:0 0 10px;">Drag the button below onto your Bookmarks Bar. Click it on any AI chat page to open the built-in 42-command quick palette or launch all 1,060 commands in a floating window.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center;">
            <a class="btn btn-primary btn-sm" id="bm-drag-link" href="{bm_attr}" style="text-decoration:none;cursor:grab;">⚡ UAC Quick Palette</a>
            <button class="btn btn-sm" id="im-copy-bm">Copy Bookmarklet URL</button>
          </div>
        </div>
        <div style="border:1px solid var(--border);border-radius:10px;padding:12px;background:var(--surface-2);">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">
            <strong>3. Offline Browser Extension (.zip) &amp; Native MCP Server</strong>
            <span class="ver-pill">Developer Mode · $0</span>
          </div>
          <p style="font-size:12.5px;color:var(--text-muted);margin:0 0 10px;">Load unpacked in Chrome/Edge/Brave/Firefox or connect directly to Claude Desktop, Cursor &amp; Codex via <code>node scripts/uac-mcp.mjs</code>.</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap;">
            <a class="btn btn-sm" href="https://github.com/TekiDeki/Universal-AI-Commands/releases/download/v{ver_str}/Universal-AI-Commands-v{ver_str}-extension.zip" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">Download Extension (.zip)</a>
            <a class="btn btn-sm" href="https://github.com/TekiDeki/Universal-AI-Commands/tree/main/userscript" target="_blank" rel="noopener noreferrer" style="text-decoration:none;">Userscript &amp; Bookmarklet Docs ↗</a>
          </div>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-primary" data-close="install-modal">OK</button>
    </div>
  </div>
</div>

<!-- CUSTOM WORKFLOW MODAL -->
<div class="modal-backdrop" id="wf-modal">
  <div class="modal" style="max-width:680px;">
    <div class="modal-header">
      <strong id="wfm-title">Create Custom Workflow Chain</strong>
      <button class="btn btn-sm btn-ghost" data-close="wf-modal">✕</button>
    </div>
    <div class="modal-body">
      <div class="form-grid">
        <div class="form-field full">
          <label for="wfm-name" id="wfm-name-lbl">Workflow Title *</label>
          <input id="wfm-name" placeholder="Ex: SaaS Release Notes &amp; Launch Thread">
        </div>
        <div class="form-field">
          <label for="wfm-cat" id="wfm-cat-lbl">Category</label>
          <select id="wfm-cat">
            <option value="dev">Dev &amp; Security</option>
            <option value="creative">Creative &amp; Media</option>
            <option value="business">Business &amp; Marketing</option>
            <option value="research">Research &amp; Learning</option>
            <option value="compliance">Legal &amp; Wellness</option>
          </select>
        </div>
        <div class="form-field">
          <label for="wfm-vars" id="wfm-vars-lbl">Variables (comma-separated)</label>
          <input id="wfm-vars" placeholder="product, audience, goal">
        </div>
        <div class="form-field full">
          <label for="wfm-steps" id="wfm-steps-lbl">Steps (one per line: Step Title | /cmd1 /cmd2 | Prompt using {{variable}})</label>
          <textarea id="wfm-steps" rows="6" placeholder="1. Analyze | /analyze /noassumptions | Analyze {{product}} for {{audience}} focused on {{goal}}.&#10;2. Draft | /persuasive /bulletpoints | Write crisp launch bullets for {{product}} targeting {{audience}}."></textarea>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn" data-close="wf-modal">Cancel</button>
      <button class="btn btn-primary" id="wfm-save">Save Workflow</button>
    </div>
  </div>
</div>

<footer class="site-footer">
  <div>
    <span id="ui-support">The tool is free.</span>
    <a class="support-btn" id="ui-support-btn" href="https://paypal.me/TekiDeki" target="_blank" rel="noopener noreferrer">❤️ Support the work</a>
  </div>
  <div>
    Apache-2.0 · 1,060 Commands · 30 Domains · <span id="ui-footer-local">No uploads · Offline PWA</span>
  </div>
</footer>

<div class="toast" id="toast"></div>

<script id="catalog-data" type="application/json">{json_blob}</script>
<script>
(function() {{
  "use strict";

  const RAW = JSON.parse(document.getElementById("catalog-data").textContent);
  const unpackLoc = arr => ({{ "ro": arr[0], "sr-Latn": arr[1], "sr-Cyrl": arr[2], "en": arr[3] }});
  const domLookup = Object.fromEntries(RAW.domains.map(d => [d.num, d]));
  const POOL = RAW.pool;
  const DATA = {{
    meta: RAW.meta,
    domains: RAW.domains,
    platforms: RAW.platforms,
    changelog: RAW.changelog,
    commands: RAW.cmds.map(r => {{
      const d = domLookup[r[1]];
      const nm = unpackLoc(r[6]);
      return {{
        id: r[0], domain_id: r[1], domain_code: d.code, domain: d.name, domain_group: d.group,
        category_id: r[2], category: unpackLoc(POOL[r[3]]), subcategory: unpackLoc(POOL[r[4]]),
        specialization: nm, command: r[5], name: nm,
        description: unpackLoc(r[7]), purpose: unpackLoc(r[8]), example: r[9],
        parameters: POOL[r[10]], compatibility_class: r[11],
        compatibility_note: unpackLoc(POOL[r[12]]), platforms: POOL[r[13]],
        synonyms: r[14], restrictions: unpackLoc(POOL[r[15]]),
        difficulty: r[16], verified: !!r[17], verified_date: r[18] || RAW.meta.verified_date
      }};
    }})
  }};

  // Safe localStorage wrapper (works inside sandboxed iframes & freeHTML.dev)
  const store = {{
    get(key, fallback) {{
      try {{ const v = localStorage.getItem(key); return v ? JSON.parse(v) : fallback; }} catch (e) {{ return fallback; }}
    }},
    set(key, val) {{
      try {{ localStorage.setItem(key, JSON.stringify(val)); }} catch (e) {{}}
    }},
    remove(key) {{
      try {{ localStorage.removeItem(key); }} catch (e) {{}}
    }}
  }};

  const I18N = {{
    "ro": {{
      subtitle: "Enciclopedie universală de comenzi AI",
      addCmd: "Adaugă comandă", audit: "Validator", exportLbl: "Export",
      tabCatalog: "Catalog Comenzi", tabBuilder: "Prompt Builder", tabPlatforms: "Platforme Verificate",
      tabChangelog: "Changelog v1.0 → v1.1", tabStandard: "Standard & Reguli",
      searchPlaceholder: "Caută după /comandă, denumire, descriere sau sinonim... (apăsați /)",
      favs: "Favorite", reset: "Resetează",
      allDomains: "Toate domeniile", grpDomains: "01–27 Domenii AI", grpControls: "28 Control Universal",
      grpParams: "29 Parametri & Modificatori", grpPlatform: "30 Platforme Reale (Verificate)",
      allCategories: "Toate categoriile", allSubcats: "Toate subcategoriile",
      allClasses: "Toate clasele de compatibilitate", allPlatforms: "Toate platformele",
      allDiffs: "Toate nivelurile", diff_beginner: "Începător", diff_intermediate: "Intermediar", diff_advanced: "Avansat",
      chipAll: "Toate", chipDesc: "Descriptive (01–29)", chipPlat: "Platforme reale (30)", chipVer: "✓ Verificate",
      statTotal: "Comenzi unice", statDomains: "Domenii active", statPlatform: "Sintaxă nativă (D30)", statFavs: "Favorite salvate",
      resultsFmt: (a, b, t) => `Se afișează ${{a}}–${{b}} din ${{t}} comenzi`,
      noResults: "Nicio comandă nu corespunde filtrelor curente. Încearcă să resetezi căutarea.",
      copyCmd: "Copiază", copyEx: "Exemplu", details: "Fișă completă", addPrompt: "+ Prompt", compare: "Compară",
      copied: "Copiat în clipboard!", addedToBuilder: "Adăugat în Prompt Builder!",
      compareCount: n => `${{n}} comenzi selectate pentru comparație`,
      compareBtn: "Compară acum", compareTitle: "Comparație laterală comenzi",
      support: "Instrumentul este gratuit.", supportBtn: "❤️ Susține munca", footerLocal: "Fără încărcare · PWA offline",
      aiConfigBtn: "AI Config", installFreeBtn: "Instalare ($0)", imTitle: "Instalare Gratuită în Browser ($0)", imDesc: "Folosește toate cele 1.060 comenzi AI și 102 flaguri native direct în ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok și Copilot fără taxe de magazin și fără tracking.", pbShare: "Link partajabil", pbAiConfig: "Export AI Config",
      compilerTitle: "3. Compilator Nativ Multi-Platformă", copyCompiled: "Copiază compilat",
      conflictHead: "Conflicte detectate între comenzile selectate:", keepBtn: "Păstrează",
      synergyHead: "Sinergii recomandate:", shareCopied: "Link partajabil copiat în clipboard!",
      acTitle: "Export Config AI Executabil", acDesc: "Transformă comenzile selectate în aliasuri /command reale pentru Claude Code, Cursor, ChatGPT Custom Instructions sau API JSON.",
      acSrc: "Sursă:", acFmt: "Format:", acDownload: "Descarcă fișier",
      palPlaceholder: "Caută rapid printre 1.060 comenzi... (ex: /35mmfilm, --ar, /model)",
      palNav: "Navigare", palCopy: "Copiază comanda", palAdd: "Adaugă în Builder", palClose: "Închide",
      shareLinkBtn: "Link",
      tabWorkflows: "Fluxuri Multi-Pas", wfTitle: "Fluxuri AI Multi-Pas (Workflow Chains)",
      wfDesc: "Completează variabilele o singură dată și populează automat toți pașii. Copiază pe rând, trimite orice pas în Compilatorul Multi-Platformă sau salvează propriile fluxuri.",
      wfNew: "Flux nou", wfCopyAll: "Copiază tot fluxul (MD)", wfShare: "Partajează flux",
      wfCopyStep: "Copiază pas", wfToBuilder: "Trimite în Builder", wfVarsTitle: "Variabile flux ({{...}})",
      wfDelete: "Șterge flux", wfSaved: "Flux salvat local!", wfmTitle: "Creează flux multi-pas personalizat",
      tabStudio: "Profile & Studio", stTitle: "Profile de Sistem, Prompt Diff A/B & Pachete Echipă",
      stDesc: "Exportă 12 profile reale în AGENTS.md, CLAUDE.md, .cursorrules sau Copilot; compară variante de prompt cu estimator de tokeni; fă backup sau partajează pachete .uac.json.",
      stTabProfiles: "Profile Sistem (12)", stTabDiff: "Prompt Diff A/B & Tokeni", stTabPacks: "Pachete Echipă (.uac.json)",
      stLoadBuilder: "Încarcă în Builder", stExportLabel: "Export",
      pkExportTitle: "Exportă Workspace / Pachet Echipă", pkImportTitle: "Importă & Fuzionează Pachet",
      pkMergeOk: "Fuziune reușită!", pkPackTooLarge: "Pachetul depășește limita URL; folosește Download .uac.json.",
      wsLabel: "Workspace:", wsSave: "+ Salvează Workspace", wsDelete: "Șterge", linterTitle: "Prompt Quality Linter",
      stTabOpt: "Optimizator Prompt", kmTitle: "Scurtături Tastatură",
      printSheet: "Tipărește / PDF", pbHistTitle: "4. Istoric Local & Snapshot-uri Prompt", pbSaveSnap: "+ Salvează Snapshot", pbClearHist: "Șterge Istoric", pbEmptyHist: "Niciun snapshot salvat încă. Apasă «+ Salvează Snapshot» pentru a păstra variantele tale.", pbCopyCode: "Copiază Cod",
      qsLbl: "Start Rapid pe Rol:", matrixBtn: "Matrice 5 Platforme",
      pbTitle: "Generator Prompt Combinat (Prompt Builder)",
      pbDesc: "Combină comenzi descriptive, controale universale (D28), parametri (D29) și sintaxă reală de platformă (D30). Obții atât forma compactă cu /, cât și versiunea extinsă universală în limbaj natural.",
      pbAdd: "Adaugă", pbClear: "Golește", pbSubject: "Subiectul / Tema promptului tău",
      pbCompact: "1. Sintaxă Catalog (/commands)", pbExpanded: "2. Prompt Universal Extins (Limbaj Natural + Parametri Nativi)",
      pbEmptyTray: "Nicio comandă adăugată încă. Apasă «+ Prompt» pe orice card sau alege din lista de mai sus.",
      plTitle: "Platforme AI Verificate & Sintaxă Nativă",
      plDesc: "Separarea strictă dintre comenzile descriptive universale (01–29) și sintaxa reală oficială a platformelor (Domeniul 30).",
      clTitle: "Raport Audit & Curățare (v1.0 → v1.1)",
      clDesc: "Modificările aplicate automat conform Regulilor din Partea VI (fără spații, doar litere mici, fără duplicate, separare strictă Domeniul 30).",
      clUserTitle: "Istoric modificări locale (Browser)", clNoUser: "Nu ai adăugat încă comenzi personalizate în această sesiune.",
      f_id: "ID Unic", f_domain: "Domeniu", f_cat: "Categorie", f_subcat: "Subcategorie", f_spec: "Specializare",
      f_cmd: "Comandă", f_name: "Denumire", f_desc: "Descriere", f_purpose: "Scop", f_example: "Exemplu de utilizare",
      f_params: "Parametri recomandați", f_compat: "Compatibilitate & Observații", f_plats: "Platforme",
      f_syns: "Sinonime & Legături", f_restrict: "Restricții & Avertismente", f_date: "Data verificării", f_diff: "Nivel dificultate",
      prev: "← Anterior", next: "Următor →",
      thOrig: "Original v1.0", thUpd: "Actualizat v1.1", thDom: "Domeniu", thRule: "Regulă Partea VI", thReason: "Explicație",
      thPlat: "Platformă", thCat: "Categorie", thSyntax: "Sintaxă nativă", thNotes: "Observații",
      auditPass: "TOATE VERIFICĂRILE AU TRECUT - 0 duplicate, 0 abateri de sintaxă!",
      auditFail: "Au fost detectate abateri în comenzile personalizate:",
      stdHtml: `
        <h2>Standardul UNIVERSAL AI COMMANDS (v1.1)</h2>
        <p>Acest catalog combină un vocabular descriptiv standardizat (Domeniile 01–29) cu o secțiune strict separată de comenzi și parametri reali verificați ai platformelor AI (Domeniul 30).</p>
        <h3>Cele 10 Reguli de Denumire (Partea VI)</h3>
        <ol style="color:var(--text-muted);font-size:13.5px;line-height:1.7;">
          <li>Toate comenzile descriptive încep cu <code class="inline">/</code>.</li>
          <li>Se utilizează exclusiv litere mici.</li>
          <li>Se evită complet spațiile interne.</li>
          <li>Se evită diacriticele în tokenul comenzii.</li>
          <li>Denumirile dedicate ale comenzilor rămân în limba engleză (sau sintaxa nativă a platformei în D30) pentru interoperabilitate globală.</li>
          <li>Fiecare comandă are un identificator unic (<code class="inline">DOM-CAT-001</code>).</li>
          <li>Nu se acceptă duplicate exacte.</li>
          <li>Sinonimele sunt păstrate ca referințe clicabile, nu ca înregistrări duplicate.</li>
          <li>Comenzile asemănătoare între domenii sunt diferențiate prin scop.</li>
          <li>Comenzile reale specifice unei platforme sunt marcate și separate strict în Domeniul 30.</li>
        </ol>
        <h3>Cele 5 Clase Obligatorii de Compatibilitate</h3>
        <div class="badges-row" style="gap:8px;margin-top:8px;">
          <span class="badge b-universal">UNIVERSAL PROMPT</span>
          <span class="badge b-platform">PLATFORM COMMAND</span>
          <span class="badge b-param">MODEL PARAMETER</span>
          <span class="badge b-workflow">WORKFLOW ACTION</span>
          <span class="badge b-alias">CUSTOM ALIAS</span>
        </div>
      `
    }},
    "sr-Latn": {{
      subtitle: "Univerzalna enciklopedija AI komandi",
      addCmd: "Dodaj komandu", audit: "Validator", exportLbl: "Izvoz",
      tabCatalog: "Katalog komandi", tabBuilder: "Prompt Builder", tabPlatforms: "Proverene platforme",
      tabChangelog: "Izveštaj izmena v1.0 → v1.1", tabStandard: "Standard i pravila",
      searchPlaceholder: "Pretraži po /komandi, nazivu, opisu ili sinonimu... (pritisnite /)",
      favs: "Omiljene", reset: "Resetuj",
      allDomains: "Svi domeni", grpDomains: "01–27 AI domeni", grpControls: "28 Univerzalna kontrola",
      grpParams: "29 Parametri i modifikatori", grpPlatform: "30 Stvarne platforme (Provereno)",
      allCategories: "Sve kategorije", allSubcats: "Sve potkategorije",
      allClasses: "Sve klase kompatibilnosti", allPlatforms: "Sve platforme",
      allDiffs: "Svi nivoi", diff_beginner: "Početni", diff_intermediate: "Srednji", diff_advanced: "Napredni",
      chipAll: "Sve", chipDesc: "Opisne (01–29)", chipPlat: "Stvarne platforme (30)", chipVer: "✓ Proverene",
      statTotal: "Jedinstvene komande", statDomains: "Aktivni domeni", statPlatform: "Izvorna sintaksa (D30)", statFavs: "Sačuvane omiljene",
      resultsFmt: (a, b, t) => `Prikazano ${{a}}–${{b}} od ukupno ${{t}} komandi`,
      noResults: "Nijedna komanda ne odgovara zadatim filterima. Pokušajte da resetujete pretragu.",
      copyCmd: "Kopiraj", copyEx: "Primer", details: "Kompletan karton", addPrompt: "+ Prompt", compare: "Uporedi",
      copied: "Kopirano u privremenu memoriju!", addedToBuilder: "Dodato u Prompt Builder!",
      compareCount: n => `Izabrano ${{n}} komandi za poređenje`,
      compareBtn: "Uporedi sada", compareTitle: "Uporedni prikaz komandi",
      support: "Alat je besplatan.", supportBtn: "❤️ Podrži rad", footerLocal: "Bez slanja · Oflajn PWA",
      aiConfigBtn: "AI Config", installFreeBtn: "Instalacija ($0)", imTitle: "Besplatna instalacija u pregledaču ($0)", imDesc: "Koristite svih 1.060 AI komandi i 102 izvorne zastavice direktno u ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok i Copilot bez naknada prodavnica i bez praćenja.", pbShare: "Deljivi link", pbAiConfig: "Izvoz AI Config",
      compilerTitle: "3. Višeplatformski izvorni kompajler", copyCompiled: "Kopiraj kompajlirano",
      conflictHead: "Otkriveni sukobi između izabranih komandi:", keepBtn: "Zadrži",
      synergyHead: "Preporučene sinergije:", shareCopied: "Deljivi link je kopiran!",
      acTitle: "Izvoz izvršne AI konfiguracije", acDesc: "Pretvorite komande iz kataloga u stvarne /command aliase za Claude Code, Cursor, ChatGPT Custom Instructions ili API JSON.",
      acSrc: "Izvor:", acFmt: "Format:", acDownload: "Preuzmi fajl",
      palPlaceholder: "Brza pretraga 1.060 komandi... (npr. /35mmfilm, --ar, /model)",
      palNav: "Navigacija", palCopy: "Kopiraj komandu", palAdd: "Dodaj u Builder", palClose: "Zatvori",
      shareLinkBtn: "Link",
      tabWorkflows: "Tokovi rada", wfTitle: "Višekoračni AI tokovi rada (Workflow Chains)",
      wfDesc: "Popunite promenljive jednom i svi koraci se automatski popunjavaju. Kopirajte korak po korak, pošaljite u kompajler ili sačuvajte sopstvene tokove.",
      wfNew: "Novi tok", wfCopyAll: "Kopiraj ceo tok (MD)", wfShare: "Podeli tok",
      wfCopyStep: "Kopiraj korak", wfToBuilder: "Pošalji u Builder", wfVarsTitle: "Promenljive toka ({{...}})",
      wfDelete: "Obriši tok", wfSaved: "Tok je sačuvan lokalno!", wfmTitle: "Napravi prilagođeni tok rada",
      tabStudio: "Profili & Studio", stTitle: "Sistemski profili, Prompt Diff A/B & Timski paketi",
      stDesc: "Izvezite 12 realnih profila u AGENTS.md, CLAUDE.md, .cursorrules ili Copilot; uporedite varijante prompta sa procenom tokena; sačuvajte ili podelite .uac.json pakete.",
      stTabProfiles: "Sistemski profili (12)", stTabDiff: "Prompt Diff A/B & Tokeni", stTabPacks: "Timski paketi (.uac.json)",
      stLoadBuilder: "Učitaj u Builder", stExportLabel: "Izvoz",
      pkExportTitle: "Izvoz radnog prostora / Timskog paketa", pkImportTitle: "Uvoz & pametno spajanje paketa",
      pkMergeOk: "Paket uspešno spojen!", pkPackTooLarge: "Paket je prevelik za URL; preuzmite .uac.json.",
      wsLabel: "Radni prostor:", wsSave: "+ Sačuvaj prostor", wsDelete: "Obriši", linterTitle: "Prompt Quality Linter",
      stTabOpt: "Optimizator prompta", kmTitle: "Prečice na tastaturi",
      printSheet: "Štampaj / PDF", pbHistTitle: "4. Lokalna istorija i snimci prompta", pbSaveSnap: "+ Sačuvaj snimak", pbClearHist: "Obriši istoriju", pbEmptyHist: "Još nema sačuvanih snimaka. Klikni «+ Sačuvaj snimak» da zapamtiš verzije.", pbCopyCode: "Kopiraj kod",
      qsLbl: "Brzi početak po ulozi:", matrixBtn: "Matrica 5 platformi",
      pbTitle: "Generator kombinovanog prompta (Prompt Builder)",
      pbDesc: "Spoji opisne komande, univerzalne kontrole (D28), parametre (D29) i stvarnu sintaksu platformi (D30). Dobijaš i sažet oblik sa / i prošireni univerzalni prompt na prirodnom jeziku.",
      pbAdd: "Dodaj", pbClear: "Očisti", pbSubject: "Tema / Predmet tvog prompta",
      pbCompact: "1. Katalog sintaksa (/commands)", pbExpanded: "2. Prošireni univerzalni prompt (Prirodni jezik + Izvorni parametri)",
      pbEmptyTray: "Još nema dodatih komandi. Klikni «+ Prompt» na bilo kojoj kartici ili izaberi iz liste iznad.",
      plTitle: "Proverene AI platforme i izvorna sintaksa",
      plDesc: "Strogo razdvajanje između univerzalnih opisnih komandi (01–29) i stvarne zvanične sintakse platformi (Domen 30).",
      clTitle: "Izveštaj revizije i čišćenja (v1.0 → v1.1)",
      clDesc: "Sve izmene automatski primenjene po Pravilima iz Dela VI (bez razmaka, samo mala slova, bez duplikata, strogo odvojen Domen 30).",
      clUserTitle: "Lokalna istorija izmena (Pregledač)", clNoUser: "Još uvek niste dodali prilagođene komande u ovoj sesiji.",
      f_id: "Jedinstveni ID", f_domain: "Domen", f_cat: "Kategorija", f_subcat: "Potkategorija", f_spec: "Specijalizacija",
      f_cmd: "Komanda", f_name: "Naziv", f_desc: "Opis", f_purpose: "Namena", f_example: "Primer upotrebe",
      f_params: "Preporučeni parametri", f_compat: "Kompatibilnost i napomene", f_plats: "Platforme",
      f_syns: "Sinonimi i veze", f_restrict: "Ograničenja i upozorenja", f_date: "Datum provere", f_diff: "Nivo težine",
      prev: "← Prethodna", next: "Sledeća →",
      thOrig: "Original v1.0", thUpd: "Ažurirano v1.1", thDom: "Domen", thRule: "Pravilo Deo VI", thReason: "Objašnjenje",
      thPlat: "Platforma", thCat: "Kategorija", thSyntax: "Izvorna sintaksa", thNotes: "Napomene",
      auditPass: "SVE PROVERE SU PROŠLE - 0 duplikata, 0 grešaka u sintaksi!",
      auditFail: "Pronađena su odstupanja u prilagođenim komandama:",
      stdHtml: `
        <h2>Standard UNIVERSAL AI COMMANDS (v1.1)</h2>
        <p>Ovaj katalog objedinjuje standardizovani opisni rečnik (Domeni 01–29) sa strogo odvojenim odeljkom stvarnih, proverenih komandi i parametara AI platformi (Domen 30).</p>
        <h3>10 Pravila imenovanja (Deo VI)</h3>
        <ol style="color:var(--text-muted);font-size:13.5px;line-height:1.7;">
          <li>Sve opisne komande počinju znakom <code class="inline">/</code>.</li>
          <li>Koriste se isključivo mala slova.</li>
          <li>Potpuno se izbegavaju razmaci unutar komande.</li>
          <li>Izbegavaju se dijakritički znaci u samoj komandi.</li>
          <li>Originalni nazivi komandi ostaju na engleskom (ili izvornoj sintaksi platforme u D30) radi univerzalne interoperabilnosti.</li>
          <li>Svaka komanda ima jedinstveni identifikator (<code class="inline">DOM-CAT-001</code>).</li>
          <li>Duplikati nisu dozvoljeni.</li>
          <li>Sinonimi se čuvaju kao klikabilne reference, a ne kao duplirani unosi.</li>
          <li>Slične komande iz različitih domena razdvajaju se po nameni.</li>
          <li>Stvarne komande specifične za platforme strogo su odvojene u Domenu 30.</li>
        </ol>
        <h3>5 Obaveznih klasa kompatibilnosti</h3>
        <div class="badges-row" style="gap:8px;margin-top:8px;">
          <span class="badge b-universal">UNIVERSAL PROMPT</span>
          <span class="badge b-platform">PLATFORM COMMAND</span>
          <span class="badge b-param">MODEL PARAMETER</span>
          <span class="badge b-workflow">WORKFLOW ACTION</span>
          <span class="badge b-alias">CUSTOM ALIAS</span>
        </div>
      `
    }},
    "sr-Cyrl": {{
      subtitle: "Универзална енциклопедија AI команди",
      addCmd: "Додај команду", audit: "Валидатор", exportLbl: "Извоз",
      tabCatalog: "Каталог команди", tabBuilder: "Prompt Builder", tabPlatforms: "Проверене платформе",
      tabChangelog: "Извештај измена v1.0 → v1.1", tabStandard: "Стандард и правила",
      searchPlaceholder: "Претражи по /команди, називу, опису или синониму... (притисните /)",
      favs: "Омиљене", reset: "Ресетуј",
      allDomains: "Сви домени", grpDomains: "01–27 AI домени", grpControls: "28 Универзална контрола",
      grpParams: "29 Параметри и модификатори", grpPlatform: "30 Стварне платформе (Проверено)",
      allCategories: "Све категорије", allSubcats: "Све поткатегорије",
      allClasses: "Све класе компатибилности", allPlatforms: "Све платформе",
      allDiffs: "Сви нивои", diff_beginner: "Почетни", diff_intermediate: "Средњи", diff_advanced: "Напредни",
      chipAll: "Све", chipDesc: "Описне (01–29)", chipPlat: "Стварне платформе (30)", chipVer: "✓ Проверене",
      statTotal: "Јединствене команде", statDomains: "Активни домени", statPlatform: "Изворна синтакса (D30)", statFavs: "Сачуване омиљене",
      resultsFmt: (a, b, t) => `Приказано ${{a}}–${{b}} од укупно ${{t}} команди`,
      noResults: "Ниједна команда не одговара задатим филтерима. Покушајте да ресетујете претрагу.",
      copyCmd: "Копирај", copyEx: "Пример", details: "Комплетан картон", addPrompt: "+ Prompt", compare: "Упореди",
      copied: "Копирано у привремену меморију!", addedToBuilder: "Додато у Prompt Builder!",
      compareCount: n => `Изабрано ${{n}} команди за поређење`,
      compareBtn: "Упореди сада", compareTitle: "Упоредни приказ команди",
      support: "Алат је бесплатан.", supportBtn: "❤️ Подржи рад", footerLocal: "Без слања · Офлајн PWA",
      aiConfigBtn: "AI Config", installFreeBtn: "Инсталација ($0)", imTitle: "Бесплатна инсталација у прегледачу ($0)", imDesc: "Користите свих 1.060 AI команди и 102 изворне заставице директно у ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok и Copilot без накнада продавница и без праћења.", pbShare: "Дељиви линк", pbAiConfig: "Извоз AI Config",
      compilerTitle: "3. Вишеплатформски изворни компајлер", copyCompiled: "Копирај компајлирано",
      conflictHead: "Откривени сукоби између изабраних команди:", keepBtn: "Задржи",
      synergyHead: "Препоручене синергије:", shareCopied: "Дељиви линк је копиран!",
      acTitle: "Извоз извршне AI конфигурације", acDesc: "Претворите команде из каталога у стварне /command алиасе за Claude Code, Cursor, ChatGPT Custom Instructions или API JSON.",
      acSrc: "Извор:", acFmt: "Формат:", acDownload: "Преузми фајл",
      palPlaceholder: "Брза претрага 1.060 команди... (нпр. /35mmfilm, --ar, /model)",
      palNav: "Навигација", palCopy: "Копирај команду", palAdd: "Додај у Builder", palClose: "Затвори",
      shareLinkBtn: "Линк",
      tabWorkflows: "Токови рада", wfTitle: "Вишекорачни AI токови рада (Workflow Chains)",
      wfDesc: "Попуните променљиве једном и сви кораци се аутоматски попуњавају. Копирајте корак по корак, пошаљите у компајлер или сачувајте сопствене токове.",
      wfNew: "Нови ток", wfCopyAll: "Копирај цео ток (MD)", wfShare: "Подели ток",
      wfCopyStep: "Копирај корак", wfToBuilder: "Пошаљи у Builder", wfVarsTitle: "Променљиве тока ({{...}})",
      wfDelete: "Обриши ток", wfSaved: "Ток је сачуван локално!", wfmTitle: "Направи прилагођени ток рада",
      tabStudio: "Профили & Студио", stTitle: "Системски профили, Prompt Diff A/B & Тимски пакети",
      stDesc: "Извезите 12 реалних профила у AGENTS.md, CLAUDE.md, .cursorrules или Copilot; упоредите варијанте промпта са проценом токена; сачувајте или поделите .uac.json пакете.",
      stTabProfiles: "Системски профили (12)", stTabDiff: "Prompt Diff A/B & Токени", stTabPacks: "Тимски пакети (.uac.json)",
      stLoadBuilder: "Учитај у Builder", stExportLabel: "Извоз",
      pkExportTitle: "Извоз радног простора / Тимског пакета", pkImportTitle: "Увоз & паметно спајање пакета",
      pkMergeOk: "Пакет успешно спојен!", pkPackTooLarge: "Пакет је превелик за URL; преузмите .uac.json.",
      wsLabel: "Радни простор:", wsSave: "+ Сачувај простор", wsDelete: "Обриши", linterTitle: "Prompt Quality Linter",
      stTabOpt: "Оптимизатор промпта", kmTitle: "Пречице на тастатури",
      printSheet: "Штампај / PDF", pbHistTitle: "4. Локална историја и снимци промпта", pbSaveSnap: "+ Сачувај снимак", pbClearHist: "Обриши историју", pbEmptyHist: "Још нема сачуваних снимака. Кликни «+ Сачувај снимак» да запамтиш верзије.", pbCopyCode: "Копирај код",
      qsLbl: "Брзи почетак по улози:", matrixBtn: "Матрица 5 платформи",
      pbTitle: "Генератор комбинованог промпта (Prompt Builder)",
      pbDesc: "Споји описне команде, универзалне контроле (D28), параметре (D29) и стварну синтаксу платформи (D30). Добијаш и сажет облик са / и проширени универзални промпт на природном језику.",
      pbAdd: "Додај", pbClear: "Очисти", pbSubject: "Тема / Предмет твог промпта",
      pbCompact: "1. Каталог синтакса (/commands)", pbExpanded: "2. Проширени универзални промпт (Природни језик + Изворни параметри)",
      pbEmptyTray: "Још нема додатих команди. Кликни «+ Prompt» на било којој картици или изабери из листе изнад.",
      plTitle: "Проверене AI платформе и изворна синтакса",
      plDesc: "Строго раздвајање између универзалних описних команди (01–29) и стварне званичне синтаксе платформи (Домен 30).",
      clTitle: "Извештај ревизије и чишћења (v1.0 → v1.1)",
      clDesc: "Све измене аутоматски примењене по Правилима из Дела VI (без размака, само мала слова, без дупликата, строго одвојен Домен 30).",
      clUserTitle: "Локална историја измена (Прегледач)", clNoUser: "Још увек нисте додали прилагођене команде у овој сесији.",
      f_id: "Јединствени ID", f_domain: "Домен", f_cat: "Категорија", f_subcat: "Поткатегорија", f_spec: "Специјализација",
      f_cmd: "Команда", f_name: "Назив", f_desc: "Опис", f_purpose: "Намена", f_example: "Пример употребе",
      f_params: "Препоручени параметри", f_compat: "Компатибилност и напомене", f_plats: "Платформе",
      f_syns: "Синоними и везе", f_restrict: "Ограничења и упозорења", f_date: "Датум провере", f_diff: "Ниво тежине",
      prev: "← Претходна", next: "Следећа →",
      thOrig: "Оригинал v1.0", thUpd: "Ажурирано v1.1", thDom: "Домен", thRule: "Правило Део VI", thReason: "Објашњење",
      thPlat: "Платформа", thCat: "Категорија", thSyntax: "Изворна синтакса", thNotes: "Напомене",
      auditPass: "СВЕ ПРОВЕРЕ СУ ПРОШЛЕ - 0 дупликата, 0 грешака у синтакси!",
      auditFail: "Пронађена су одступања у прилагођеним командама:",
      stdHtml: `
        <h2>Стандард UNIVERSAL AI COMMANDS (v1.1)</h2>
        <p>Овај каталог обједињује стандардизовани описни речник (Домени 01–29) са строго одвојеним одељком стварних, проверених команди и параметара AI платформи (Домен 30).</p>
        <h3>10 Правила именовања (Део VI)</h3>
        <ol style="color:var(--text-muted);font-size:13.5px;line-height:1.7;">
          <li>Све описне команде почињу знаком <code class="inline">/</code>.</li>
          <li>Користе се искључиво мала слова.</li>
          <li>Потпуно се избегавају размаци унутар команде.</li>
          <li>Избегавају се дијакритички знаци у самој команди.</li>
          <li>Оригинални називи команди остају на енглеском (или изворној синтакси платформе у D30) ради универзалне интероперабилности.</li>
          <li>Свака команда има јединствени идентификатор (<code class="inline">DOM-CAT-001</code>).</li>
          <li>Дупликати нису дозвољени.</li>
          <li>Синоними се чувају као кликабилне референце, а не као дуплирани уноси.</li>
          <li>Сличне команде из различитих домена раздвајају се по намени.</li>
          <li>Стварне команде специфичне за платформе строго су одвојене у Домену 30.</li>
        </ol>
        <h3>5 Обавезних класа компатибилности</h3>
        <div class="badges-row" style="gap:8px;margin-top:8px;">
          <span class="badge b-universal">UNIVERSAL PROMPT</span>
          <span class="badge b-platform">PLATFORM COMMAND</span>
          <span class="badge b-param">MODEL PARAMETER</span>
          <span class="badge b-workflow">WORKFLOW ACTION</span>
          <span class="badge b-alias">CUSTOM ALIAS</span>
        </div>
      `
    }},
    "en": {{
      subtitle: "The Complete AI Prompt & Command Encyclopedia",
      addCmd: "Add Command", audit: "Validator", exportLbl: "Export",
      tabCatalog: "Command Catalog", tabBuilder: "Prompt Builder", tabPlatforms: "Verified Platforms",
      tabChangelog: "Changelog v1.0 → v1.1", tabStandard: "Standard & Rules",
      searchPlaceholder: "Search by /command, name, description, or synonym... (press /)",
      favs: "Favorites", reset: "Reset",
      allDomains: "All Domains", grpDomains: "01–27 AI Domains", grpControls: "28 Universal Controls",
      grpParams: "29 Parameters & Modifiers", grpPlatform: "30 Real Platforms (Verified)",
      allCategories: "All Categories", allSubcats: "All Subcategories",
      allClasses: "All Compatibility Classes", allPlatforms: "All Platforms",
      allDiffs: "All Difficulty Levels", diff_beginner: "Beginner", diff_intermediate: "Intermediate", diff_advanced: "Advanced",
      chipAll: "All", chipDesc: "Descriptive (01–29)", chipPlat: "Real Platforms (30)", chipVer: "✓ Verified",
      statTotal: "Unique Commands", statDomains: "Active Domains", statPlatform: "Native Syntax (D30)", statFavs: "Saved Favorites",
      resultsFmt: (a, b, t) => `Showing ${{a}}–${{b}} of ${{t}} commands`,
      noResults: "No commands match your current filters. Try resetting search or filters.",
      copyCmd: "Copy", copyEx: "Example", details: "Full Card", addPrompt: "+ Prompt", compare: "Compare",
      copied: "Copied to clipboard!", addedToBuilder: "Added to Prompt Builder!",
      compareCount: n => `${{n}} commands selected for comparison`,
      compareBtn: "Compare Now", compareTitle: "Side-by-Side Command Comparison",
      support: "The tool is free.", supportBtn: "❤️ Support the work", footerLocal: "No uploads · Offline PWA",
      aiConfigBtn: "AI Config", installFreeBtn: "Install ($0)", imTitle: "Zero-Cost Browser Install ($0)", imDesc: "Use all 1,060 AI commands & 102 native flags inside ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, and Copilot with zero store fees and zero tracking.", pbShare: "Share Link", pbAiConfig: "Export AI Config",
      compilerTitle: "3. Multi-Platform Native Compiler", copyCompiled: "Copy Compiled",
      conflictHead: "Conflicts detected between selected commands:", keepBtn: "Keep",
      synergyHead: "Recommended synergies:", shareCopied: "Shareable link copied to clipboard!",
      acTitle: "Executable AI Config Exporter", acDesc: "Turn catalog commands into real executable /command aliases for Claude Code, Cursor, ChatGPT Custom Instructions, or API system prompts.",
      acSrc: "Source:", acFmt: "Target:", acDownload: "Download File",
      palPlaceholder: "Search 1,060 commands... (e.g. /35mmfilm, --ar, /model)",
      palNav: "Navigate", palCopy: "Copy command", palAdd: "Add to Builder", palClose: "Close",
      shareLinkBtn: "Share",
      tabWorkflows: "Workflow Chains", wfTitle: "Multi-Step AI Workflow Chains",
      wfDesc: "Fill the template variables once and populate every step automatically. Copy step-by-step, send any step straight to the Multi-Platform Compiler, or save your own custom chains.",
      wfNew: "New Workflow", wfCopyAll: "Copy Full Chain (MD)", wfShare: "Share Workflow",
      wfCopyStep: "Copy Step", wfToBuilder: "Send to Builder", wfVarsTitle: "Workflow Variables ({{...}})",
      wfDelete: "Delete Workflow", wfSaved: "Workflow saved locally!", wfmTitle: "Create Custom Workflow Chain",
      tabStudio: "Profiles & Studio", stTitle: "System Profiles, Prompt Diff A/B & Team Packs",
      stDesc: "Export 12 curated system personas to AGENTS.md, CLAUDE.md, .cursorrules or Copilot; compare prompt variants with token/limit estimates; backup or share Team Packs (.uac.json).",
      stTabProfiles: "System Profiles (12)", stTabDiff: "Prompt Diff A/B & Tokens", stTabPacks: "Team Packs (.uac.json)",
      stLoadBuilder: "Load into Builder", stExportLabel: "Export",
      pkExportTitle: "Export Workspace / Team Pack", pkImportTitle: "Import & Smart Merge Pack",
      pkMergeOk: "Pack merged successfully!", pkPackTooLarge: "Pack is too large for URL hash; use Download .uac.json.",
      wsLabel: "Workspace:", wsSave: "+ Save Workspace", wsDelete: "Delete", linterTitle: "Prompt Quality Linter",
      stTabOpt: "Prompt Optimizer", kmTitle: "Keyboard Shortcuts",
      printSheet: "Print / PDF", pbHistTitle: "4. Local Prompt History & Snapshots", pbSaveSnap: "+ Save Snapshot", pbClearHist: "Clear History", pbEmptyHist: "No snapshots saved yet. Click «+ Save Snapshot» to keep prompt versions locally.", pbCopyCode: "Copy Code",
      qsLbl: "Quick-Start by Role:", matrixBtn: "5-Target Matrix",
      pbTitle: "Combined Prompt Generator (Prompt Builder)",
      pbDesc: "Combine descriptive commands, universal controls (D28), modifiers (D29), and real platform syntax (D30). Produces both compact slash syntax and expanded natural-language prompts.",
      pbAdd: "Add", pbClear: "Clear", pbSubject: "Your Prompt Subject / Topic",
      pbCompact: "1. Catalog Syntax (/commands)", pbExpanded: "2. Expanded Universal Prompt (Natural Language + Native Flags)",
      pbEmptyTray: "No commands added yet. Click «+ Prompt» on any card or pick one from the dropdown above.",
      plTitle: "Verified AI Platforms & Native Syntax",
      plDesc: "Strict separation between universal descriptive commands (Domains 01–29) and verified native platform commands/parameters (Domain 30).",
      clTitle: "Audit & Cleanup Report (v1.0 → v1.1)",
      clDesc: "All automated standardizations applied per Part VI Rules (no spaces, lowercase only, zero duplicates, strict Domain 30 separation).",
      clUserTitle: "Local Browser Edit History", clNoUser: "You haven't added any custom commands in this browser yet.",
      f_id: "Unique ID", f_domain: "Domain", f_cat: "Category", f_subcat: "Subcategory", f_spec: "Specialization",
      f_cmd: "Command", f_name: "Name", f_desc: "Description", f_purpose: "Purpose", f_example: "Usage Example",
      f_params: "Recommended Parameters", f_compat: "Compatibility & Notes", f_plats: "Platforms",
      f_syns: "Synonyms & Links", f_restrict: "Restrictions & Warnings", f_date: "Verification Date", f_diff: "Difficulty",
      prev: "← Previous", next: "Next →",
      thOrig: "Original v1.0", thUpd: "Updated v1.1", thDom: "Domain", thRule: "Part VI Rule", thReason: "Explanation",
      thPlat: "Platform", thCat: "Category", thSyntax: "Native Syntax", thNotes: "Notes",
      auditPass: "ALL CHECKS PASSED - 0 duplicates, 0 syntax violations!",
      auditFail: "Issues detected in custom commands:",
      stdHtml: `
        <h2>UNIVERSAL AI COMMANDS Standard (v1.1)</h2>
        <p>This encyclopedia pairs a standardized descriptive prompt vocabulary (Domains 01–29) with a strictly separated registry of verified native platform commands and parameters (Domain 30).</p>
        <h3>The 10 Naming Rules (Part VI)</h3>
        <ol style="color:var(--text-muted);font-size:13.5px;line-height:1.7;">
          <li>All descriptive commands begin with <code class="inline">/</code>.</li>
          <li>Strictly lowercase characters only.</li>
          <li>No internal spaces.</li>
          <li>No diacritics inside command tokens.</li>
          <li>Dedicated command names stay in English (or authentic native platform syntax in D30) for global interoperability.</li>
          <li>Every command carries a unique canonical ID (<code class="inline">DOM-CAT-001</code>).</li>
          <li>Exact duplicates are forbidden.</li>
          <li>Synonyms are linked as clickable cross-references, never duplicated as records.</li>
          <li>Similar cross-domain commands are differentiated by purpose.</li>
          <li>Platform-specific native commands are strictly isolated in Domain 30.</li>
        </ol>
        <h3>5 Mandatory Compatibility Classes</h3>
        <div class="badges-row" style="gap:8px;margin-top:8px;">
          <span class="badge b-universal">UNIVERSAL PROMPT</span>
          <span class="badge b-platform">PLATFORM COMMAND</span>
          <span class="badge b-param">MODEL PARAMETER</span>
          <span class="badge b-workflow">WORKFLOW ACTION</span>
          <span class="badge b-alias">CUSTOM ALIAS</span>
        </div>
      `
    }}
  }};

  // App state
  const state = {{
    lang: store.get("uac_lang", "en"),
    theme: store.get("uac_theme", "light"),
    view: "catalog",
    domain: "all",
    category: "all",
    subcategory: "all",
    compatClass: "all",
    platform: "all",
    difficulty: "all",
    scopeChip: "all", // all | descriptive | platform | verified
    favOnly: false,
    search: "",
    page: 1,
    perPage: 36,
    favorites: new Set(store.get("uac_favs", [])),
    customCommands: store.get("uac_custom", []),
    userHistory: store.get("uac_history", []),
    promptHistory: store.get("uac_prompt_hist", []),
    pbVarValues: {{}},
    pbShowMatrix: false,
    compareIds: [],
    builderIds: store.get("uac_builder", []),
    compilerTarget: store.get("uac_target", "midjourney"),
    paletteIndex: 0,
    paletteResults: [],
    wfCategory: "all",
    wfActiveId: "wf-bugfix",
    wfVarValues: {{}},
    customWorkflows: store.get("uac_workflows", []),
    studioTab: "profiles",
    snapshots: store.get("uac_snapshots", []),
    activeProfileId: null,
    workspaces: store.get("uac_workspaces", []),
    activeWorkspaceId: store.get("uac_active_ws", "ws-default"),
  }};

  const $ = id => document.getElementById(id);
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}}[c]));
  const L = obj => (obj && typeof obj === "object") ? (obj[state.lang] || obj.en || obj.ro || "") : String(obj ?? "");
  const T = () => I18N[state.lang] || I18N.en;

  function allCommands() {{
    return DATA.commands.concat(state.customCommands);
  }}

  function classBadgeHtml(cls) {{
    const map = {{
      "UNIVERSAL PROMPT": "b-universal",
      "PLATFORM COMMAND": "b-platform",
      "MODEL PARAMETER": "b-param",
      "WORKFLOW ACTION": "b-workflow",
      "CUSTOM ALIAS": "b-alias"
    }};
    return `<span class="badge ${{map[cls] || 'b-neutral'}}">${{esc(cls)}}</span>`;
  }}

  let toastTimer = null;
  function showToast(msg) {{
    const el = $("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2000);
  }}

  function copyText(text) {{
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(() => showToast(T().copied)).catch(() => fallbackCopy(text));
    }} else {{
      fallbackCopy(text);
    }}
  }}
  function fallbackCopy(text) {{
    const ta = document.createElement("textarea");
    ta.value = text; ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta); ta.select();
    try {{ document.execCommand("copy"); showToast(T().copied); }} catch(e) {{}}
    document.body.removeChild(ta);
  }}

  function applyTheme() {{
    document.documentElement.setAttribute("data-theme", state.theme);
    store.set("uac_theme", state.theme);
  }}

  function applyStaticLang() {{
    const t = T();
    document.documentElement.lang = state.lang;
    document.querySelectorAll(".lang-btn").forEach(b => b.classList.toggle("active", b.dataset.lang === state.lang));
    $("ui-subtitle").textContent = t.subtitle;
    $("ui-add-cmd").textContent = t.addCmd;
    $("ui-audit").textContent = t.audit;
    $("ui-export").textContent = t.exportLbl;
    $("tab-catalog").textContent = t.tabCatalog;
    $("tab-builder").textContent = t.tabBuilder;
    $("tab-platforms").textContent = t.tabPlatforms;
    $("tab-changelog").textContent = t.tabChangelog;
    $("tab-standard").textContent = t.tabStandard;
    $("search-input").placeholder = t.searchPlaceholder;
    $("ui-favs").textContent = t.favs;
    $("ui-reset").textContent = t.reset;
    $("chip-all-types").textContent = t.chipAll;
    $("chip-descriptive").textContent = t.chipDesc;
    $("chip-platform").textContent = t.chipPlat;
    $("chip-verified").textContent = t.chipVer;
    $("pb-title").textContent = t.pbTitle;
    $("pb-desc").textContent = t.pbDesc;
    $("pb-add-lbl").textContent = t.pbAdd;
    $("pb-clear-lbl").textContent = t.pbClear;
    $("pb-subject-lbl").textContent = t.pbSubject;
    $("pb-compact-lbl").textContent = t.pbCompact;
    $("pb-expanded-lbl").textContent = t.pbExpanded;
    $("pb-copy-compact").textContent = t.copyCmd;
    $("pb-copy-expanded").textContent = t.copyCmd;
    $("pl-title").textContent = t.plTitle;
    $("pl-desc").textContent = t.plDesc;
    $("cl-title").textContent = t.clTitle;
    $("cl-desc").textContent = t.clDesc;
    $("cl-user-title").textContent = t.clUserTitle;
    $("standard-content").innerHTML = t.stdHtml;
    $("btn-open-compare").textContent = t.compareBtn;
    $("cm-title").textContent = t.compareTitle;
    $("ui-support").textContent = t.support;
    $("ui-support-btn").textContent = t.supportBtn;
    $("ui-footer-local").textContent = t.footerLocal;
    $("ui-aiconfig").textContent = t.aiConfigBtn;
    $("ui-install-free").textContent = t.installFreeBtn;
    $("im-title").textContent = t.imTitle;
    $("im-desc").textContent = t.imDesc;
    $("pb-share-lbl").textContent = t.pbShare;
    $("pb-aiconfig-lbl").textContent = t.pbAiConfig;
    $("pb-compiler-title").textContent = t.compilerTitle;
    $("pb-copy-compiled").textContent = t.copyCompiled;
    $("ac-title").textContent = t.acTitle;
    $("ac-desc").textContent = t.acDesc;
    $("ac-src-lbl").textContent = t.acSrc;
    $("ac-fmt-lbl").textContent = t.acFmt;
    $("ac-download").textContent = t.acDownload;
    $("ac-copy").textContent = t.copyCmd;
    $("palette-input").placeholder = t.palPlaceholder;
    $("pal-nav").textContent = t.palNav;
    $("pal-copy").textContent = t.palCopy;
    $("pal-add").textContent = t.palAdd;
    $("pal-close").textContent = t.palClose;
    $("tab-workflows").textContent = t.tabWorkflows;
    $("wf-title").textContent = t.wfTitle;
    $("wf-desc").textContent = t.wfDesc;
    $("wf-new-lbl").textContent = t.wfNew;
    $("wfm-title").textContent = t.wfmTitle;
    $("tab-studio").textContent = t.tabStudio;
    $("st-title").textContent = t.stTitle;
    $("st-desc").textContent = t.stDesc;
    $("st-tab-profiles").textContent = t.stTabProfiles;
    $("st-tab-diff").textContent = t.stTabDiff;
    $("st-tab-packs").textContent = t.stTabPacks;
    $("pk-export-title").textContent = t.pkExportTitle;
    $("pk-import-title").textContent = t.pkImportTitle;
    $("ws-label").textContent = t.wsLabel;
    $("ws-save").textContent = t.wsSave;
    $("ws-delete").textContent = t.wsDelete;
    $("st-tab-opt").textContent = t.stTabOpt;
    $("km-title").textContent = t.kmTitle;
    $("ui-print-sheet").textContent = t.printSheet;
    $("pb-hist-title").textContent = t.pbHistTitle;
    $("pb-save-hist").textContent = t.pbSaveSnap;
    $("pb-clear-hist").textContent = t.pbClearHist;
    $("pb-copy-curl").textContent = t.pbCopyCode;
    $("qs-lbl").textContent = t.qsLbl;
    $("pb-matrix-toggle").textContent = t.matrixBtn;
  }}

  function getFiltered() {{
    const q = state.search.trim().toLowerCase();
    const qNoSlash = q.startsWith("/") ? q.slice(1) : q;
    return allCommands().filter(c => {{
      if (state.domain !== "all" && c.domain_id !== state.domain) return false;
      if (state.category !== "all" && c.category_id !== state.category) return false;
      if (state.subcategory !== "all" && L(c.subcategory) !== state.subcategory) return false;
      if (state.compatClass !== "all" && c.compatibility_class !== state.compatClass) return false;
      if (state.platform !== "all" && !(c.platforms || []).includes(state.platform)) return false;
      if (state.difficulty !== "all" && c.difficulty !== state.difficulty) return false;
      if (state.favOnly && !state.favorites.has(c.id)) return false;
      if (state.scopeChip === "descriptive" && c.domain_id === "30") return false;
      if (state.scopeChip === "platform" && c.domain_id !== "30") return false;
      if (state.scopeChip === "verified" && !c.verified) return false;
      if (q) {{
        const hay = [
          c.command, c.id,
          L(c.name), c.name.en,
          L(c.description), L(c.purpose),
          L(c.category), L(c.subcategory),
          (c.synonyms || []).join(" "),
          (c.platforms || []).join(" "),
          c.example
        ].join(" ").toLowerCase();
        if (!hay.includes(q) && !(qNoSlash && hay.includes(qNoSlash)) && !fuzzyTokenMatch(q, hay)) return false;
      }}
      return true;
    }});
  }}

  function renderSidebar() {{
    const cmds = allCommands();
    const counts = {{}};
    cmds.forEach(c => counts[c.domain_id] = (counts[c.domain_id] || 0) + 1);
    const t = T();
    const groups = [
      {{ key: "domain", title: t.grpDomains }},
      {{ key: "control", title: t.grpControls }},
      {{ key: "parameter", title: t.grpParams }},
      {{ key: "platform", title: t.grpPlatform }}
    ];
    let html = `<button class="dom-item ${{state.domain === 'all' ? 'active' : ''}}" data-dom="all">
      <span class="dom-num">ALL</span><span class="dom-label">${{esc(t.allDomains)}}</span>
      <span class="dom-count">${{cmds.length}}</span></button>`;

    groups.forEach(g => {{
      const doms = DATA.domains.filter(d => d.group === g.key);
      if (!doms.length) return;
      html += `<div class="sidebar-section-title">${{esc(g.title)}}</div>`;
      doms.forEach(d => {{
        const cls = `dom-item ${{state.domain === d.num ? 'active' : ''}} ${{d.group === 'platform' ? 'platform-dom' : ''}}`;
        html += `<button class="${{cls}}" data-dom="${{d.num}}" title="${{esc(L(d.name))}}">
          <span class="dom-num">${{d.num}}</span>
          <span class="dom-label">${{esc(L(d.name))}}</span>
          <span class="dom-count">${{counts[d.num] || 0}}</span>
        </button>`;
      }});
    }});
    $("domain-sidebar").innerHTML = html;
  }}

  function renderFilterSelects() {{
    const t = T();
    const cmds = allCommands();

    // Categories depend on active domain
    const catMap = new Map();
    cmds.forEach(c => {{
      if (state.domain !== "all" && c.domain_id !== state.domain) return;
      if (!catMap.has(c.category_id)) catMap.set(c.category_id, `${{c.category_id}} - ${{L(c.category)}}`);
    }});
    let catHtml = `<option value="all">${{esc(t.allCategories)}}</option>`;
    [...catMap.entries()].sort((a,b) => a[0].localeCompare(b[0], undefined, {{numeric:true}})).forEach(([id, lbl]) => {{
      catHtml += `<option value="${{esc(id)}}" ${{state.category === id ? 'selected' : ''}}>${{esc(lbl)}}</option>`;
    }});
    $("filter-category").innerHTML = catHtml;

    // Subcategories depend on active domain + category
    const subSet = new Set();
    cmds.forEach(c => {{
      if (state.domain !== "all" && c.domain_id !== state.domain) return;
      if (state.category !== "all" && c.category_id !== state.category) return;
      subSet.add(L(c.subcategory));
    }});
    let subHtml = `<option value="all">${{esc(t.allSubcats)}}</option>`;
    [...subSet].sort().forEach(s => {{
      subHtml += `<option value="${{esc(s)}}" ${{state.subcategory === s ? 'selected' : ''}}>${{esc(s)}}</option>`;
    }});
    $("filter-subcategory").innerHTML = subHtml;

    // Compatibility classes
    const classes = ["UNIVERSAL PROMPT", "PLATFORM COMMAND", "MODEL PARAMETER", "WORKFLOW ACTION", "CUSTOM ALIAS"];
    $("filter-class").innerHTML = `<option value="all">${{esc(t.allClasses)}}</option>` +
      classes.map(cl => `<option value="${{cl}}" ${{state.compatClass === cl ? 'selected' : ''}}>${{cl}}</option>`).join("");

    // Platforms
    const pSet = new Set();
    cmds.forEach(c => (c.platforms || []).forEach(p => pSet.add(p)));
    $("filter-platform").innerHTML = `<option value="all">${{esc(t.allPlatforms)}}</option>` +
      [...pSet].sort().map(p => `<option value="${{esc(p)}}" ${{state.platform === p ? 'selected' : ''}}>${{esc(p)}}</option>`).join("");

    // Difficulty
    $("filter-difficulty").innerHTML = `
      <option value="all">${{esc(t.allDiffs)}}</option>
      <option value="beginner" ${{state.difficulty==='beginner'?'selected':''}}>${{esc(t.diff_beginner)}}</option>
      <option value="intermediate" ${{state.difficulty==='intermediate'?'selected':''}}>${{esc(t.diff_intermediate)}}</option>
      <option value="advanced" ${{state.difficulty==='advanced'?'selected':''}}>${{esc(t.diff_advanced)}}</option>
    `;

    // Domain select in Add Custom Command form
    $("f-domain").innerHTML = DATA.domains.map(d =>
      `<option value="${{d.num}}">${{d.num}} - ${{esc(L(d.name))}}</option>`
    ).join("");
  }}

  function renderStats() {{
    const cmds = allCommands();
    const t = T();
    const platCount = cmds.filter(c => c.domain_id === "30").length;
    $("stats-strip").innerHTML = `
      <div class="stat-card"><div class="stat-val">${{cmds.length}}</div><div class="stat-lbl">${{esc(t.statTotal)}}</div></div>
      <div class="stat-card"><div class="stat-val">${{DATA.domains.length}}</div><div class="stat-lbl">${{esc(t.statDomains)}}</div></div>
      <div class="stat-card"><div class="stat-val" style="color:var(--emerald)">${{platCount}}</div><div class="stat-lbl">${{esc(t.statPlatform)}}</div></div>
      <div class="stat-card"><div class="stat-val" style="color:var(--amber)">${{state.favorites.size}}</div><div class="stat-lbl">${{esc(t.statFavs)}}</div></div>
    `;
    $("badge-total").textContent = cmds.length;
    $("badge-builder").textContent = state.builderIds.length;
    $("badge-workflows").textContent = BUILTIN_WORKFLOWS.length + state.customWorkflows.length;
    $("badge-studio").textContent = BUILTIN_PROFILES.length;
    $("badge-platforms").textContent = DATA.platforms.length;
    $("badge-changelog").textContent = DATA.changelog.length;
    $("fav-count").textContent = state.favorites.size;
  }}

  function renderCatalog() {{
    const t = T();
    const list = getFiltered();
    const total = list.length;
    const totalPages = Math.max(1, Math.ceil(total / state.perPage));
    if (state.page > totalPages) state.page = totalPages;
    const start = (state.page - 1) * state.perPage;
    const slice = list.slice(start, start + state.perPage);

    // Chip active states
    $("chip-all-types").classList.toggle("btn-active", state.scopeChip === "all");
    $("chip-descriptive").classList.toggle("btn-active", state.scopeChip === "descriptive");
    $("chip-platform").classList.toggle("btn-active", state.scopeChip === "platform");
    $("chip-verified").classList.toggle("btn-active", state.scopeChip === "verified");
    $("btn-fav-only").classList.toggle("btn-active", state.favOnly);
    $("search-clear").classList.toggle("hidden", !state.search);

    $("results-info").textContent = total ? t.resultsFmt(start + 1, Math.min(start + state.perPage, total), total) : t.resultsFmt(0, 0, 0);

    // Domain warning banner (Legal 20, Health 22, Platform 30)
    const activeDom = DATA.domains.find(d => d.num === state.domain);
    const wb = $("domain-warning");
    if (activeDom && activeDom.domain_warning) {{
      wb.innerHTML = `<span>⚠</span><div>${{esc(L(activeDom.domain_warning))}}</div>`;
      wb.classList.remove("hidden");
    }} else {{
      wb.classList.add("hidden");
    }}

    if (!slice.length) {{
      $("cards-grid").innerHTML = `<div class="panel" style="grid-column:1/-1;text-align:center;padding:40px 20px;">
        <p style="font-size:15px;margin:0;">${{esc(t.noResults)}}</p></div>`;
      $("pagination").innerHTML = "";
      return;
    }}

    $("cards-grid").innerHTML = slice.map(c => {{
      const isFav = state.favorites.has(c.id);
      const isCmp = state.compareIds.includes(c.id);
      const isPlat = c.domain_id === "30";
      const syns = (c.synonyms || []).slice(0, 3).map(s => `<button class="b-syn" data-syn="${{esc(s)}}">${{esc(s)}}</button>`).join("");
      const plats = (c.platforms || []).slice(0, 3).map(p => `<span class="badge b-neutral">${{esc(p)}}</span>`).join("");
      return `
        <article class="card ${{isPlat ? 'is-platform' : ''}} ${{isCmp ? 'is-selected' : ''}}" data-id="${{esc(c.id)}}">
          <div class="card-head">
            <span class="cmd-token" data-action="copy-cmd" title="${{esc(t.copyCmd)}}">${{esc(c.command)}}</span>
            <div style="display:flex;align-items:center;gap:6px;">
              <span class="card-id">${{esc(c.id)}}</span>
              <button class="btn btn-sm btn-ghost" data-action="fav" title="${{esc(t.favs)}}">
                <span class="fav-star ${{isFav ? 'on' : ''}}">${{isFav ? '★' : '☆'}}</span>
              </button>
            </div>
          </div>
          <div>
            <div class="card-title">${{esc(L(c.name))}}</div>
            <div class="card-crumb">${{esc(c.domain_id)}} ${{esc(L(c.domain))}} › ${{esc(L(c.category))}} › ${{esc(L(c.subcategory))}}</div>
          </div>
          <div class="card-desc">${{esc(L(c.description))}}</div>
          <div class="card-example">${{esc(c.example)}}</div>
          <div class="badges-row">
            ${{classBadgeHtml(c.compatibility_class)}}
            <span class="badge b-neutral">${{esc(t['diff_' + c.difficulty] || c.difficulty)}}</span>
            ${{c.verified ? '<span class="badge b-platform">✓</span>' : ''}}
            ${{plats}}
            ${{syns}}
          </div>
          <div class="card-actions">
            <div class="card-actions-left">
              <button class="btn btn-sm" data-action="copy-cmd">${{esc(t.copyCmd)}}</button>
              <button class="btn btn-sm" data-action="copy-ex">${{esc(t.copyEx)}}</button>
              <button class="btn btn-sm" data-action="add-pb">${{esc(t.addPrompt)}}</button>
            </div>
            <div class="card-actions-right">
              <button class="btn btn-sm ${{isCmp ? 'btn-active' : ''}}" data-action="compare">${{esc(t.compare)}}</button>
              <button class="btn btn-sm btn-primary" data-action="details">${{esc(t.details)}}</button>
            </div>
          </div>
        </article>`;
    }}).join("");

    // Pagination
    if (totalPages <= 1) {{
      $("pagination").innerHTML = "";
    }} else {{
      let pHtml = `<button class="btn btn-sm" data-page="${{state.page - 1}}" ${{state.page <= 1 ? 'disabled' : ''}}>${{esc(t.prev)}}</button>`;
      const maxBtns = 7;
      let sPage = Math.max(1, state.page - 3);
      let ePage = Math.min(totalPages, sPage + maxBtns - 1);
      if (ePage - sPage < maxBtns - 1) sPage = Math.max(1, ePage - maxBtns + 1);
      for (let p = sPage; p <= ePage; p++) {{
        pHtml += `<button class="btn btn-sm ${{p === state.page ? 'btn-primary' : ''}}" data-page="${{p}}">${{p}}</button>`;
      }}
      pHtml += `<button class="btn btn-sm" data-page="${{state.page + 1}}" ${{state.page >= totalPages ? 'disabled' : ''}}>${{esc(t.next)}}</button>`;
      $("pagination").innerHTML = pHtml;
    }}
  }}

  function openDetail(id) {{
    const c = allCommands().find(x => x.id === id);
    if (!c) return;
    const t = T();
    $("dm-cmd").textContent = c.command;
    $("dm-id").textContent = c.id;
    $("dm-class-badge").innerHTML = classBadgeHtml(c.compatibility_class);

    const paramsHtml = (c.parameters || []).length
      ? c.parameters.map(p => `<button class="b-syn" data-jump="${{esc(p)}}">${{esc(p)}}</button>`).join(" ")
      : "-";
    const synsHtml = (c.synonyms || []).length
      ? c.synonyms.map(s => `<button class="b-syn" data-jump="${{esc(s)}}">${{esc(s)}}</button>`).join(" ")
      : "-";

    $("dm-body").innerHTML = `
      <div class="spec-grid">
        <div class="spec-item"><div class="spec-k">${{esc(t.f_name)}}</div><div class="spec-v"><strong>${{esc(L(c.name))}}</strong></div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_domain)}}</div><div class="spec-v">${{esc(c.domain_id)}} - ${{esc(L(c.domain))}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_cat)}}</div><div class="spec-v">${{esc(c.category_id)}} - ${{esc(L(c.category))}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_subcat)}} / ${{esc(t.f_spec)}}</div><div class="spec-v">${{esc(L(c.subcategory))}} › ${{esc(L(c.specialization))}}</div></div>
        <div class="spec-item full"><div class="spec-k">${{esc(t.f_desc)}}</div><div class="spec-v">${{esc(L(c.description))}}</div></div>
        <div class="spec-item full"><div class="spec-k">${{esc(t.f_purpose)}}</div><div class="spec-v">${{esc(L(c.purpose))}}</div></div>
        <div class="spec-item full"><div class="spec-k">${{esc(t.f_example)}}</div><div class="card-example" style="margin-top:4px;">${{esc(c.example)}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_params)}}</div><div class="spec-v">${{paramsHtml}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_syns)}}</div><div class="spec-v">${{synsHtml}}</div></div>
        <div class="spec-item full"><div class="spec-k">${{esc(t.f_compat)}}</div><div class="spec-v">${{classBadgeHtml(c.compatibility_class)}} &nbsp; ${{esc(L(c.compatibility_note))}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_plats)}}</div><div class="spec-v">${{esc((c.platforms || []).join(", ") || "Universal")}}</div></div>
        <div class="spec-item"><div class="spec-k">${{esc(t.f_diff)}} / ${{esc(t.f_date)}}</div><div class="spec-v">${{esc(t['diff_' + c.difficulty] || c.difficulty)}} · ${{esc(c.verified_date)}} ${{c.verified ? '✓' : ''}}</div></div>
        <div class="spec-item full"><div class="spec-k">${{esc(t.f_restrict)}}</div><div class="spec-v">${{esc(L(c.restrictions))}}</div></div>
      </div>
    `;
    $("dm-footer").innerHTML = `
      <button class="btn" id="dm-copy-cmd">${{esc(t.copyCmd)}} ${{esc(c.command)}}</button>
      <button class="btn" id="dm-copy-ex">${{esc(t.copyEx)}}</button>
      <button class="btn" id="dm-add-pb">${{esc(t.addPrompt)}}</button>
      <button class="btn" id="dm-share">🔗 ${{esc(t.shareLinkBtn)}}</button>
      <button class="btn btn-primary" data-close="detail-modal">OK</button>
    `;
    $("dm-copy-cmd").onclick = () => copyText(c.command);
    $("dm-copy-ex").onclick = () => copyText(c.example);
    $("dm-add-pb").onclick = () => {{ addToBuilder(c.id); closeModal("detail-modal"); }};
    $("dm-share").onclick = () => {{
      const base = location.href.split("#")[0];
      const url = base + "#cmd=" + encodeURIComponent(c.id);
      try {{ history.replaceState(null, "", "#cmd=" + encodeURIComponent(c.id)); }} catch(e) {{}}
      copyText(url);
      showToast(T().shareCopied);
    }};
    openModal("detail-modal");
  }}

  function openCompare() {{
    const items = state.compareIds.map(id => allCommands().find(x => x.id === id)).filter(Boolean);
    if (items.length < 2) return;
    const t = T();
    const rows = [
      [t.f_cmd, c => `<code class="inline">${{esc(c.command)}}</code>`],
      [t.f_id, c => esc(c.id)],
      [t.f_name, c => `<strong>${{esc(L(c.name))}}</strong>`],
      [t.f_domain, c => `${{esc(c.domain_id)}} - ${{esc(L(c.domain))}}`],
      [t.f_cat, c => esc(L(c.category))],
      [t.f_compat, c => classBadgeHtml(c.compatibility_class)],
      [t.f_desc, c => esc(L(c.description))],
      [t.f_purpose, c => esc(L(c.purpose))],
      [t.f_example, c => `<code class="inline">${{esc(c.example)}}</code>`],
      [t.f_params, c => esc((c.parameters || []).join(", ") || "-")],
      [t.f_plats, c => esc((c.platforms || []).join(", ") || "-")],
      [t.f_syns, c => esc((c.synonyms || []).join(", ") || "-")],
      [t.f_restrict, c => esc(L(c.restrictions))]
    ];
    let html = `<div class="data-table-wrap"><table class="data-table"><thead><tr><th></th>${{items.map(c => `<th>${{esc(c.command)}}</th>`).join("")}}</tr></thead><tbody>`;
    rows.forEach(([lbl, fn]) => {{
      html += `<tr><th style="width:180px;">${{esc(lbl)}}</th>${{items.map(c => `<td>${{fn(c)}}</td>`).join("")}}</tr>`;
    }});
    html += `</tbody></table></div>`;
    $("cm-body").innerHTML = html;
    openModal("compare-modal");
  }}

  function updateCompareBar() {{
    const bar = $("compare-bar");
    if (state.compareIds.length >= 1) {{
      $("compare-bar-text").textContent = T().compareCount(state.compareIds.length);
      $("btn-open-compare").disabled = state.compareIds.length < 2;
      bar.classList.remove("hidden");
    }} else {{
      bar.classList.add("hidden");
    }}
  }}

  // Prompt Builder
  function addToBuilder(id) {{
    if (!state.builderIds.includes(id)) {{
      state.builderIds.push(id);
      store.set("uac_builder", state.builderIds);
      renderStats();
      renderBuilder();
    }}
    showToast(T().addedToBuilder);
  }}

  // === v1.2 WORKBENCH ENGINE (Pure functions, tested in tests/core-test.cjs) ===
  const CONFLICT_PAIRS = [
    {{ axis: "Length", a: ["/brief", "/short", "/executivesummary"], b: ["/detailed", "/comprehensive", "/deepdive", "/long"] }},
    {{ axis: "Tone", a: ["/formal", "/academic", "/professional"], b: ["/casual", "/humorous"] }},
    {{ axis: "Visual Style", a: ["/photorealistic", "/realisticphoto", "/professionalphotography", "/editorialphotography"], b: ["/pixelart", "/anime", "/watercolor", "/oilpainting", "/minimalistart"] }},
    {{ axis: "Visual Density", a: ["/minimalistart", "/minimalui", "/minimalistinterior"], b: ["/highdetail", "/ultradetailed"] }},
    {{ axis: "Color Mode", a: ["/monochrome", "/blackandwhite"], b: ["/neonlighting"] }},
    {{ axis: "Focus", a: ["/sharpfocus"], b: ["/softfocus"] }},
    {{ axis: "Background", a: ["/transparentbackground"], b: ["/whitebackground"] }},
    {{ axis: "Motion", a: ["/smoothmotion"], b: ["/dynamicmotion"] }}
  ];
  const MUTEX_GROUPS = [
    {{ axis: "Aspect Ratio", cmds: ["/16:9", "/9:16", "/1:1", "/4:5", "/3:2"] }},
    {{ axis: "Video Orientation", cmds: ["/verticalvideo", "/horizontalvideo", "/squarevideo"] }},
    {{ axis: "Video Duration", cmds: ["/5seconds", "/10seconds", "/30seconds"] }},
    {{ axis: "Frame Rate", cmds: ["/24fps", "/30fps", "/60fps"] }},
    {{ axis: "Audience Level", cmds: ["/beginner", "/intermediate", "/expert"] }},
    {{ axis: "Output Language", cmds: ["/english", "/serbian", "/romanian"] }},
    {{ axis: "Output Format", cmds: ["/jsonoutput", "/markdownoutput", "/htmloutput"] }}
  ];
  const DOMAIN_SYNERGIES = {{
    "01": ["/35mmfilm", "/goldenhour", "/bokeh", "/filmgrain", "/16:9", "/highdetail", "--ar", "--raw"],
    "02": ["/24fps", "/smoothmotion", "/16:9", "/consistentcharacter", "/5seconds", "camera_control"],
    "03": ["/structuredreport", "/noinventedfacts", "/citesources", "/stepbystep", "/professional"],
    "04": ["[Verse]", "[Chorus]", "[Bridge]", "[Outro]", "[Instrumental]"],
    "05": ["/cleanarchitecture", "/unittest", "/securityreview", "/stepbystep", "/noassumptions", "/tested"],
    "06": ["/minimalui", "/consistentstyle", "/transparentbackground", "/highresolution"],
    "07": ["/mobilefirst", "/minimalui", "/crossbrowser", "/checklist"],
    "10": ["/table", "/verify", "/noassumptions", "/structuredreport", "/jsonoutput"],
    "11": ["/citesources", "/factcheck", "/noinventedfacts", "focus:academic", "/structuredreport"],
    "12": ["/executivesummary", "/bulletpoints", "/table", "/prioritize", "/professional"],
    "13": ["/persuasive", "/comparison", "/checklist", "/bulletpoints"],
    "16": ["/securityaudit", "/checklist", "/noassumptions", "/structuredreport"],
    "20": ["/noassumptions", "/citesources", "/verify", "/structuredreport"],
    "28": ["/noassumptions", "/noinventedfacts", "/stepbystep", "/structuredreport"],
    "29": ["/consistentstyle", "/highdetail", "/16:9", "/cleanarchitecture"]
  }};

  function detectConflicts(selected) {{
    const conflicts = [];
    const byCmd = new Map(selected.map(c => [c.command.toLowerCase(), c]));
    CONFLICT_PAIRS.forEach(rule => {{
      const hitsA = rule.a.map(k => byCmd.get(k)).filter(Boolean);
      const hitsB = rule.b.map(k => byCmd.get(k)).filter(Boolean);
      if (hitsA.length && hitsB.length) {{
        conflicts.push({{ axis: rule.axis, a: hitsA[0], b: hitsB[0] }});
      }}
    }});
    MUTEX_GROUPS.forEach(grp => {{
      const hits = grp.cmds.map(k => byCmd.get(k)).filter(Boolean);
      if (hits.length >= 2) {{
        conflicts.push({{ axis: grp.axis, a: hits[0], b: hits[1] }});
      }}
    }});
    // Modality mismatch check (visual/audio generation vs software/legal)
    const mediaCmd = selected.find(c => ["01", "02", "04"].includes(c.domain_id));
    const codeCmd = selected.find(c => ["05", "16", "20"].includes(c.domain_id));
    if (mediaCmd && codeCmd) {{
      conflicts.push({{ axis: "Modality Mix", a: mediaCmd, b: codeCmd }});
    }}
    return conflicts;
  }}

  function suggestSynergies(selected, allCmds) {{
    if (!selected.length) return [];
    const chosenIds = new Set(selected.map(c => c.id));
    const byCmd = new Map(allCmds.map(c => [c.command.toLowerCase(), c]));
    const candidates = [];
    const seen = new Set();
    const pushToken = tok => {{
      const hit = byCmd.get(String(tok || "").toLowerCase());
      if (hit && !chosenIds.has(hit.id) && !seen.has(hit.id)) {{
        // Never suggest a command that would introduce a new conflict
        if (detectConflicts(selected.concat(hit)).length <= detectConflicts(selected).length) {{
          seen.add(hit.id);
          candidates.push(hit);
        }}
      }}
    }};
    selected.forEach(c => (c.parameters || []).forEach(pushToken));
    selected.forEach(c => (DOMAIN_SYNERGIES[c.domain_id] || []).forEach(pushToken));
    return candidates.slice(0, 5);
  }}

  function compilePrompt(target, subj, selected) {{
    const cleanSubj = (subj || "").trim() || "modern sustainable architecture concept";
    const descCmds = selected.filter(c => c.domain_id !== "30");
    const platCmds = selected.filter(c => c.domain_id === "30");
    const cmdSet = new Set(selected.map(c => c.command.toLowerCase()));

    const arMap = {{ "/16:9": "16:9", "/9:16": "9:16", "/1:1": "1:1", "/4:5": "4:5", "/3:2": "3:2" }};
    const foundAr = Object.keys(arMap).find(k => cmdSet.has(k));

    if (target === "midjourney") {{
      const styleTerms = descCmds
        .filter(c => !arMap[c.command.toLowerCase()] && !["/whitebackground", "/transparentbackground", "/4k", "/8k"].includes(c.command.toLowerCase()))
        .map(c => c.name.en.toLowerCase());
      const flags = [];
      if (foundAr) flags.push("--ar " + arMap[foundAr]);
      if (cmdSet.has("/photorealistic") || cmdSet.has("/realisticphoto") || cmdSet.has("/35mmfilm") || cmdSet.has("/editorialphotography")) flags.push("--style raw");
      if (cmdSet.has("/ultradetailed") || cmdSet.has("/highdetail")) flags.push("--stylize 250");
      else if (cmdSet.has("/minimalistart") || cmdSet.has("/minimalui")) flags.push("--stylize 50");
      if (cmdSet.has("/whitebackground")) flags.push("--no clutter, harsh shadows, text");
      else if (cmdSet.has("/transparentbackground")) flags.push("--no background, clutter, watermark");
      platCmds.forEach(c => {{
        if (c.command.startsWith("--") && !flags.some(f => f.startsWith(c.command))) flags.push(c.command);
      }});
      const body = [cleanSubj, ...styleTerms].join(", ");
      const out = `/imagine prompt: ${{body}}${{flags.length ? " " + flags.join(" ") : ""}}`;
      return {{ note: "Midjourney v6+ native syntax (auto-mapped aspect ratio, --style raw, --stylize, --no flags)", text: out }};
    }}

    if (target === "sd") {{
      const resMap = {{ "/16:9": "1344x768", "/9:16": "768x1344", "/1:1": "1024x1024", "/4:5": "896x1152", "/3:2": "1216x832" }};
      const boosted = descCmds.filter(c => !arMap[c.command.toLowerCase()]).map((c, i) => i < 3 ? `(${{c.name.en.toLowerCase()}}:1.2)` : c.name.en.toLowerCase());
      const pos = [cleanSubj, ...boosted, cmdSet.has("/4k") || cmdSet.has("/8k") ? "masterpiece, best quality, sharp focus" : ""].filter(Boolean).join(", ");
      const negList = ["lowres", "blurry", "watermark", "text", "bad anatomy", "deformed"];
      if (cmdSet.has("/photorealistic") || cmdSet.has("/realisticphoto")) negList.push("cartoon", "anime", "3d render", "plastic skin");
      if (cmdSet.has("/minimalistart")) negList.push("cluttered", "busy background", "ornate");
      const steps = cmdSet.has("/ultradetailed") ? 35 : 28;
      const cfg = cmdSet.has("/photorealistic") ? 5.5 : 7.0;
      const res = foundAr ? resMap[foundAr] : "1024x1024";
      const out = `Positive Prompt:\\n${{pos}}\\n\\nNegative Prompt:\\n${{negList.join(", ")}}\\n\\nRecommended Settings:\\nSampler: DPM++ 2M Karras | Steps: ${{steps}} | CFG Scale: ${{cfg}} | Resolution: ${{res}}`;
      return {{ note: "Stable Diffusion / FLUX / ComfyUI split Positive + Negative prompt with weighted keywords", text: out }};
    }}

    if (target === "llm") {{
      const constraintTokens = new Set(["/noassumptions", "/noinventedfacts", "/citesources", "/avoidduplicates", "/followinstructions", "/askforclarification", "/preserveformat"]);
      const formatTokens = new Set(["/bulletpoints", "/numberedlist", "/table", "/checklist", "/jsonoutput", "/markdownoutput", "/htmloutput", "/structuredreport", "/brief", "/short", "/detailed", "/comprehensive", "/stepbystep", "/english", "/romanian", "/serbian"]);
      const constraints = descCmds.filter(c => constraintTokens.has(c.command.toLowerCase()));
      const formats = descCmds.filter(c => formatTokens.has(c.command.toLowerCase()));
      const directives = descCmds.filter(c => !constraintTokens.has(c.command.toLowerCase()) && !formatTokens.has(c.command.toLowerCase()));
      const lines = [
        `<task>\\n${{cleanSubj}}\\n</task>`
      ];
      if (directives.length) lines.push(`<directives>\\n${{directives.map(c => "- " + c.name.en + ": " + c.description.en).join("\\n")}}\\n</directives>`);
      if (constraints.length) lines.push(`<constraints>\\n${{constraints.map(c => "- " + c.description.en).join("\\n")}}\\n</constraints>`);
      if (formats.length) lines.push(`<output_format>\\n${{formats.map(c => "- " + c.name.en + " (" + c.command + ")").join("\\n")}}\\n</output_format>`);
      if (platCmds.length) lines.push(`<native_controls>\\n${{platCmds.map(c => "- " + c.command + ": " + c.description.en).join("\\n")}}\\n</native_controls>`);
      return {{ note: "Structured XML-tagged prompt optimized for Claude, ChatGPT, and Gemini reasoning accuracy", text: lines.join("\\n\\n") }};
    }}

    if (target === "suno") {{
      const tags = descCmds.map(c => c.name.en.toLowerCase());
      const isInst = cmdSet.has("[instrumental]");
      const styleLine = tags.length ? tags.join(", ") : "cinematic atmospheric, warm analog production";
      const structure = isInst
        ? `[Intro]\\n(Atmospheric build matching: ${{cleanSubj}})\\n\\n[Instrumental]\\n(Main melodic motif and dynamic lift)\\n\\n[Bridge]\\n(Textural shift)\\n\\n[Outro]\\n(Clean fade out)`
        : `[Intro]\\n(Mood setting: ${{cleanSubj}})\\n\\n[Verse 1]\\n(Opening story line about ${{cleanSubj}})\\n\\n[Chorus]\\n(Memorable hook)\\n\\n[Bridge]\\n(Dynamic lift)\\n\\n[Outro]\\n(Gentle resolution)`;
      return {{ note: "Suno / Udio Style of Music tags + verified structural metatags", text: `Style of Music:\\n${{styleLine}}\\n\\nLyrics / Structure:\\n${{structure}}` }};
    }}

    // video: Runway / Kling / Sora
    const fps = ["/24fps", "/30fps", "/60fps"].find(k => cmdSet.has(k));
    const dur = ["/5seconds", "/10seconds", "/30seconds"].find(k => cmdSet.has(k));
    const orient = ["/verticalvideo", "/horizontalvideo", "/squarevideo"].find(k => cmdSet.has(k));
    const camBits = [orient ? orient.slice(1) : (foundAr ? "aspect " + arMap[foundAr] : "16:9 widescreen"), fps ? fps.slice(1) : "24fps", dur ? dur.slice(1) : "5s"];
    const moodBits = descCmds.filter(c => ![fps, dur, orient, foundAr].includes(c.command.toLowerCase())).map(c => c.name.en.toLowerCase());
    const out = `[Scene & Subject]\\n${{cleanSubj}}\\n\\n[Camera & Specs]\\n${{camBits.join(", ")}}\\n\\n[Lighting, Style & Motion]\\n${{moodBits.length ? moodBits.join(", ") : "steady cinematic tracking shot, natural lighting"}}${{platCmds.length ? "\\n\\n[Studio Controls]\\n" + platCmds.map(c => c.command).join(", ") : ""}}`;
    return {{ note: "Structured scene-camera-motion prompt for Runway Gen-3/4, Kling, and Sora", text: out }};
  }}

  function buildAiConfig(format, cmds, profile) {{
    const list = cmds.length ? cmds : allCommands().filter(c => [
      "/stepbystep", "/noassumptions", "/noinventedfacts", "/citesources", "/cleanarchitecture",
      "/unittest", "/securityreview", "/refactor", "/executivesummary", "/table", "/checklist", "/verify"
    ].includes(c.command.toLowerCase()));
    const roleHeader = profile ? `\\n## Active Role: ${{profile.title}}\\n${{profile.role}}\\n\\n### Standing Directives\\n${{(profile.rules || []).map(r => "- " + r).join("\\n")}}\\n` : "";

    if (format === "claude") {{
      const rows = list.map(c => "| `" + c.command + "` | " + c.name.en + " | " + c.description.en + " |").join("\\n");
      const content = `# CLAUDE.md - Universal AI Commands Aliases\\n${{roleHeader}}\\nWhen the user includes any of the slash commands below in a prompt, apply the corresponding directive strictly.\\n\\n| Command | Name | Directive |\\n|---|---|---|\\n${{rows}}\\n\\n## Rules\\n- Combine multiple slash commands in a single message when requested.\\n- Preserve native platform parameters (Domain 30) verbatim without rewriting.\\n- Source: https://tekideki.github.io/Universal-AI-Commands/\\n`;
      return {{ filename: "CLAUDE.md", mime: "text/markdown", content }};
    }}
    if (format === "agents") {{
      const rows = list.map(c => "- `" + c.command + "` (" + c.name.en + "): " + c.description.en).join("\\n");
      const content = `# AGENTS.md - Universal AI Commands Protocol\\n${{roleHeader}}\\n## Slash Command Directives\\nApply the following slash commands whenever the user includes them in a task:\\n\\n${{rows}}\\n\\n## Operating Contract\\n- Never invent facts, files, APIs, or test results.\\n- Keep changes minimal, verified, and deterministic.\\n- Preserve Domain 30 native platform syntax verbatim.\\n- Generated with Universal AI Commands v${{DATA.meta.version}} (https://tekideki.github.io/Universal-AI-Commands/)\\n`;
      return {{ filename: "AGENTS.md", mime: "text/markdown", content }};
    }}
    if (format === "copilot") {{
      const rows = list.map(c => "- `" + c.command + "`: " + c.description.en).join("\\n");
      const content = `# GitHub Copilot Repository Instructions\\n${{roleHeader}}\\n## Supported Prompt Directives\\nWhen a prompt or comment references any directive below, follow it strictly:\\n\\n${{rows}}\\n\\n## Code Quality Baseline\\n- Follow existing project architecture, formatting, and test conventions.\\n- Avoid external dependencies unless explicitly requested.\\n- Generated with Universal AI Commands v${{DATA.meta.version}}.\\n`;
      return {{ filename: "copilot-instructions.md", mime: "text/markdown", content }};
    }}
    if (format === "cursor") {{
      const lines = list.map(c => `- ${{c.command}}: ${{c.description.en}}`).join("\\n");
      const content = `# .cursorrules - Universal AI Commands\\n# Generated from https://tekideki.github.io/Universal-AI-Commands/\\n${{roleHeader}}\\nWhen the user writes any of these slash commands in chat or Composer, immediately apply its directive:\\n\\n${{lines}}\\n\\nGeneral standards:\\n- Do not invent facts or unobserved file paths.\\n- Keep diffs minimal, tested, and readable.\\n`;
      return {{ filename: ".cursorrules", mime: "text/plain", content }};
    }}
    if (format === "gemini") {{
      const rows = list.map(c => "- `" + c.command + "` (" + c.name.en + "): " + c.description.en).join("\\n");
      const content = `# GEMINI.md - Universal AI Commands Context\\n${{roleHeader}}\\n## Slash Command Directives\\nApply each directive strictly whenever included in a prompt:\\n\\n${{rows}}\\n\\n## Guardrails\\n- Never invent facts, files, APIs, or unobserved tool outputs.\\n- Preserve Domain 30 native platform syntax verbatim.\\n- Generated with Universal AI Commands v${{DATA.meta.version}} (https://tekideki.github.io/Universal-AI-Commands/)\\n`;
      return {{ filename: "GEMINI.md", mime: "text/markdown", content }};
    }}
    if (format === "windsurf") {{
      const lines = list.map(c => `- ${{c.command}}: ${{c.description.en}}`).join("\\n");
      const content = `# .windsurfrules - Universal AI Commands\\n# Generated from https://tekideki.github.io/Universal-AI-Commands/\\n${{roleHeader}}\\nWhen the user writes any of these slash commands in Cascade, apply its directive immediately:\\n\\n${{lines}}\\n\\nGeneral standards:\\n- Verify assumptions before editing files.\\n- Keep diffs focused and tested.\\n`;
      return {{ filename: ".windsurfrules", mime: "text/plain", content }};
    }}
    if (format === "chatgpt") {{
      const roleLine = profile ? `Role: ${{profile.title}} - ${{profile.role}}\\n\\n` : "";
      const lines = list.map(c => `${{c.command}} = ${{c.description.en}}`).join("\\n");
      const content = `${{roleLine}}Interpret these slash commands whenever I include them in my prompt:\\n\\n${{lines}}\\n\\nCombine directives when multiple commands appear together.`;
      return {{ filename: "chatgpt-custom-instructions.txt", mime: "text/plain", content, limit: 1500 }};
    }}
    const rolePrefix = profile ? `Role: ${{profile.title}}. ${{profile.role}}\\nRules: ${{(profile.rules || []).join(" ")}} \\n\\n` : "";
    const sysText = rolePrefix + "You support the following user slash commands. Apply each directive whenever present:\\n" + list.map(c => `${{c.command}}: ${{c.description.en}}`).join("\\n");
    const content = JSON.stringify({{
      role: "system",
      content: sysText,
      metadata: {{ generator: "Universal AI Commands", version: DATA.meta.version, profile: profile ? profile.id : null, count: list.length }}
    }}, null, 2);
    return {{ filename: "system-prompt-commands.json", mime: "application/json", content }};
  }}

  function encodeBuildHash(ids, subject, target) {{
    const payload = JSON.stringify({{ i: ids, s: subject || "", t: target || "midjourney" }});
    const bytes = new TextEncoder().encode(payload);
    let bin = "";
    bytes.forEach(b => bin += String.fromCharCode(b));
    return "#build=" + btoa(bin).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
  }}

  function decodeBuildHash(hash) {{
    if (!hash || !hash.startsWith("#build=")) return null;
    try {{
      let b64 = hash.slice(7).replace(/-/g, "+").replace(/_/g, "/");
      while (b64.length % 4) b64 += "=";
      const bin = atob(b64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const parsed = JSON.parse(new TextDecoder().decode(bytes));
      if (parsed && Array.isArray(parsed.i)) return parsed;
    }} catch (e) {{}}
    return null;
  }}

  // === v1.3 WORKFLOW CHAINS (14 curated real workflows with {{{{variables}}}}) ===
  const BUILTIN_WORKFLOWS = [
    {{
      id: "wf-bugfix", cat: "dev", domain: "05",
      title: "Bug Root-Cause -> Patch -> Unit Tests -> PR Checklist",
      summary: "Systematic 4-step debugging flow without guessing root causes.",
      vars: [
        {{ key: "stack", label: "Stack / Language", def: "Node.js + TypeScript" }},
        {{ key: "symptom", label: "Observed Bug Symptom", def: "Refresh token race condition causes 401 on concurrent API calls" }}
      ],
      steps: [
        {{ title: "1. Root-Cause Analysis", cmds: ["/debug", "/noassumptions", "/stepbystep"], tpl: "Analyze this {{{{stack}}}} bug: {{{{symptom}}}}. List the top 3 concrete hypotheses and exact reproduction checks before proposing any code change." }},
        {{ title: "2. Minimal Safe Patch", cmds: ["/refactor", "/cleanarchitecture", "/diff"], tpl: "Implement the minimal root-cause fix in {{{{stack}}}} for: {{{{symptom}}}}. Keep existing public interfaces intact and show a clean diff." }},
        {{ title: "3. Regression Unit Tests", cmds: ["/unittest", "/tested", "/checklist"], tpl: "Write deterministic unit tests in {{{{stack}}}} that fail before the fix and pass after fixing: {{{{symptom}}}}. Cover edge cases and concurrency." }},
        {{ title: "4. Pull Request Review Checklist", cmds: ["/review", "/securityreview", "/brief"], tpl: "Produce a crisp PR description and reviewer verification checklist for the {{{{stack}}}} fix addressing: {{{{symptom}}}}." }}
      ]
    }},
    {{
      id: "wf-feature-arch", cat: "dev", domain: "05",
      title: "Architecture Plan -> Implementation -> Review -> Docs",
      summary: "Design first with read-only planning before writing production code.",
      vars: [
        {{ key: "feature", label: "Feature Name", def: "Offline-first CSV import with schema validation" }},
        {{ key: "constraints", label: "Key Constraints", def: "Zero external dependencies, <50ms for 10,000 rows" }}
      ],
      steps: [
        {{ title: "1. Architecture & Plan", cmds: ["/plan", "/cleanarchitecture", "/noassumptions"], tpl: "Design the architecture for {{{{feature}}}} under constraints: {{{{constraints}}}}. Define module boundaries, data flow, and failure modes." }},
        {{ title: "2. Core Implementation", cmds: ["/stepbystep", "/documentedcode", "/securecoding"], tpl: "Implement {{{{feature}}}} step by step honoring: {{{{constraints}}}}. Handle malformed inputs explicitly." }},
        {{ title: "3. Code & Diff Audit", cmds: ["/review", "/identifyerrors", "/optimize"], tpl: "Review the implementation of {{{{feature}}}} for performance bottlenecks, edge cases, and maintainability against: {{{{constraints}}}}." }},
        {{ title: "4. Technical Documentation", cmds: ["/markdownoutput", "/useexamples", "/brief"], tpl: "Write concise developer documentation with usage examples and edge-case notes for {{{{feature}}}}." }}
      ]
    }},
    {{
      id: "wf-security-audit", cat: "dev", domain: "16",
      title: "Threat Model -> Vulnerability Audit -> Hardening",
      summary: "Structured AppSec review for APIs, auth flows, and client-side tools.",
      vars: [
        {{ key: "system", label: "Target System", def: "Public webhook ingestion API with HMAC signatures" }},
        {{ key: "assets", label: "Sensitive Assets", def: "Webhook secrets, customer billing events, rate limits" }}
      ],
      steps: [
        {{ title: "1. STRIDE Threat Model", cmds: ["/threatmodeling", "/structuredreport", "/noassumptions"], tpl: "Build a STRIDE threat model for {{{{system}}}} protecting: {{{{assets}}}}. Rank threats by exploitability and impact." }},
        {{ title: "2. Vulnerability Assessment", cmds: ["/vulnerabilityassessment", "/securityaudit", "/table"], tpl: "Audit {{{{system}}}} against OWASP Top 10 and abuse vectors targeting {{{{assets}}}}. Output a severity-ranked findings table." }},
        {{ title: "3. Hardening & Verification", cmds: ["/securecoding", "/inputvalidation", "/checklist"], tpl: "Provide concrete hardening fixes, CSP/auth headers, and an executable verification checklist for {{{{system}}}}." }}
      ]
    }},
    {{
      id: "wf-product-launch", cat: "business", domain: "13",
      title: "ICP -> Positioning -> Landing Copy -> A/B & SEO",
      summary: "End-to-end launch messaging pipeline without generic marketing fluff.",
      vars: [
        {{ key: "product", label: "Product / Tool", def: "Universal AI Commands (offline single-file AI prompt workbench)" }},
        {{ key: "audience", label: "Target Audience", def: "Developers, prompt engineers, and indie creators" }}
      ],
      steps: [
        {{ title: "1. ICP & Pain Points", cmds: ["/analyze", "/bulletpoints", "/noinventedfacts"], tpl: "Map the top 5 daily frustrations of {{{{audience}}}} that {{{{product}}}} directly solves, using concrete observable workflows." }},
        {{ title: "2. Landing Page Copy", cmds: ["/copywriting", "/landingpage", "/persuasive"], tpl: "Write hero headline, subheadline, 3 benefit blocks, and clear CTA for {{{{product}}}} aimed at {{{{audience}}}}." }},
        {{ title: "3. A/B Headline & CTA Variants", cmds: ["/abtesting", "/comparison", "/table"], tpl: "Generate 4 distinct hero + CTA test variants for {{{{product}}}} targeting {{{{audience}}}}, with hypothesis and primary metric for each." }},
        {{ title: "4. On-Page SEO & Metadata", cmds: ["/onpageseo", "/metadescription", "/keywordresearch"], tpl: "Produce search intent keywords, title tag (<60 chars), meta description (<155 chars), and FAQ schema topics for {{{{product}}}}." }}
      ]
    }},
    {{
      id: "wf-video-pipeline", cat: "creative", domain: "02",
      title: "Concept -> Shot List -> Midjourney Keyframes -> Runway Motion",
      summary: "Complete cross-platform AI video production chain.",
      vars: [
        {{ key: "story", label: "Video Concept", def: "A watchmaker restoring a brass pocket watch in a sunlit workshop" }},
        {{ key: "mood", label: "Visual Mood", def: "Warm 35mm analog film, shallow depth of field, golden hour" }}
      ],
      steps: [
        {{ title: "1. Director Shot List", cmds: ["/cinematicvideo", "/table", "/24fps"], tpl: "Break this concept into a 5-shot sequence (5s each): {{{{story}}}}. Visual mood: {{{{mood}}}}. Include framing, camera move, and audio cue." }},
        {{ title: "2. Keyframe Prompts (Midjourney)", cmds: ["/photorealistic", "/35mmfilm", "/16:9", "--ar", "--raw"], tpl: "Write 5 consistent Midjourney v6+ keyframe prompts for {{{{story}}}} in style: {{{{mood}}}}. Lock lighting and color palette across shots." }},
        {{ title: "3. Camera & Motion (Runway/Kling)", cmds: ["camera_control", "first_frame_lock", "/smoothmotion", "/5seconds"], tpl: "Convert the 5 keyframes of {{{{story}}}} into Runway/Kling motion prompts with exact pan/dolly speed and subject continuity." }},
        {{ title: "4. Voiceover Script", cmds: ["/voiceover", "/brief", "/professional"], tpl: "Write a calm 25-second narration script paced for {{{{story}}}} with natural pauses matching the 5 shots." }}
      ]
    }},
    {{
      id: "wf-data-analysis", cat: "business", domain: "10",
      title: "Data Cleaning -> Analysis -> Executive Findings -> JSON Spec",
      summary: "Turn raw messy datasets into verified executive insights.",
      vars: [
        {{ key: "dataset", label: "Dataset Description", def: "12 months of SaaS subscription churn, MRR, and support tickets" }},
        {{ key: "question", label: "Core Business Question", def: "Which onboarding behaviors predict 90-day retention?" }}
      ],
      steps: [
        {{ title: "1. Data Quality & Cleaning Plan", cmds: ["/datacleaning", "/identifyerrors", "/checklist"], tpl: "List the exact validation, deduplication, missing-value, and outlier checks needed before analyzing: {{{{dataset}}}}." }},
        {{ title: "2. Analytical Exploration", cmds: ["/analyze", "/stepbystep", "/noassumptions"], tpl: "Design cohort queries, statistical tests, and confounding checks to answer: {{{{question}}}} using {{{{dataset}}}}." }},
        {{ title: "3. Executive Summary & Actions", cmds: ["/executivesummary", "/table", "/prioritize"], tpl: "Summarize findings and top 3 prioritized product actions for {{{{question}}}} based on {{{{dataset}}}}." }}
      ]
    }},
    {{
      id: "wf-academic-research", cat: "research", domain: "11",
      title: "Search Strategy -> Evidence Matrix -> Critical Gaps",
      summary: "Citation-first literature synthesis without fabricated references.",
      vars: [
        {{ key: "topic", label: "Research Topic", def: "Retrieval-augmented generation hallucination benchmarks (2024-2026)" }},
        {{ key: "scope", label: "Inclusion Criteria", def: "Peer-reviewed papers or official technical reports with open benchmarks" }}
      ],
      steps: [
        {{ title: "1. Targeted Academic Search", cmds: ["focus:academic", "filetype:pdf", "/citesources"], tpl: "Design exact search queries and database filters for {{{{topic}}}} matching criteria: {{{{scope}}}}." }},
        {{ title: "2. Evidence Comparison Matrix", cmds: ["/literaturereview", "/table", "/noinventedfacts"], tpl: "Structure a comparison matrix (Method, Dataset, Metric, Main Finding, Limitation) for {{{{topic}}}} strictly under {{{{scope}}}}." }},
        {{ title: "3. Fact-Check & Research Gaps", cmds: ["/factcheck", "/critique", "/structuredreport"], tpl: "Audit claims for methodological bias, sample limits, and unanswered research gaps in {{{{topic}}}}." }}
      ]
    }},
    {{
      id: "wf-uiux-sprint", cat: "creative", domain: "07",
      title: "User Flow -> Component Spec -> Accessibility & Mobile Audit",
      summary: "Ship crisp, accessible interfaces with zero bloat.",
      vars: [
        {{ key: "screen", label: "Feature / Screen", def: "Multi-filter command explorer with keyboard command palette" }},
        {{ key: "device", label: "Primary Constraints", def: "Mobile-first 360px up to 1440px, WCAG AA contrast, keyboard only" }}
      ],
      steps: [
        {{ title: "1. Information Architecture & Flow", cmds: ["/minimalui", "/mobilefirst", "/stepbystep"], tpl: "Map the user journey, empty states, and error states for {{{{screen}}}} with constraints: {{{{device}}}}." }},
        {{ title: "2. Component & Interaction Spec", cmds: ["/structuredreport", "/table", "/crossbrowser"], tpl: "Define states (default, hover, focus-visible, loading, disabled) and keyboard shortcuts for {{{{screen}}}}." }},
        {{ title: "3. Accessibility QA Checklist", cmds: ["/checklist", "/verify", "/identifyerrors"], tpl: "Audit {{{{screen}}}} for ARIA roles, focus traps, touch targets (>=44px), and contrast under {{{{device}}}}." }}
      ]
    }},
    {{
      id: "wf-legal-contract", cat: "compliance", domain: "20",
      warning: "legal",
      title: "Clause Extraction -> Risk Matrix -> Clarification Questions",
      summary: "Structured preliminary contract review (informational only, not legal advice).",
      vars: [
        {{ key: "doc_type", label: "Agreement Type", def: "B2B SaaS Master Services Agreement + Data Processing Addendum" }},
        {{ key: "role", label: "Your Party Role", def: "Small software vendor (data processor)" }}
      ],
      steps: [
        {{ title: "1. Key Clause Extraction", cmds: ["/contractsummary", "/clauseanalysis", "/noassumptions"], tpl: "Extract liability caps, IP ownership, termination notice, SLA penalties, and GDPR obligations from this {{{{doc_type}}}} from the perspective of {{{{role}}}}." }},
        {{ title: "2. Risk & Compliance Matrix", cmds: ["/contractreview", "/compliancecheck", "/table"], tpl: "Flag high/medium/low commercial and compliance risks in the {{{{doc_type}}}} for {{{{role}}}}, noting exact clause text." }},
        {{ title: "3. Counsel Clarification Questions", cmds: ["/bulletpoints", "/prioritize", "/professional"], tpl: "Draft prioritized redline discussion points and questions to review with qualified legal counsel regarding the {{{{doc_type}}}}." }}
      ]
    }},
    {{
      id: "wf-wellness-plan", cat: "compliance", domain: "22",
      warning: "health",
      title: "Weekly Routine -> Meal Prep -> Recovery & Mobility",
      summary: "Personal wellness organization workflow (informational only, not medical advice).",
      vars: [
        {{ key: "goal", label: "Personal Wellness Goal", def: "Consistent 3x/week strength routine and simple home-cooked lunches" }},
        {{ key: "schedule", label: "Weekly Schedule", def: "Desk job Mon-Fri 09:00-17:30, 45 minutes available per session" }}
      ],
      steps: [
        {{ title: "1. Realistic Training Schedule", cmds: ["/workoutplanning", "/wellnessplanning", "/beginner"], tpl: "Organize a realistic weekly movement schedule for: {{{{goal}}}} fitting: {{{{schedule}}}}." }},
        {{ title: "2. Practical Meal & Grocery Plan", cmds: ["/mealplanning", "/groceryplanning", "/table"], tpl: "Build a 5-day batch-friendly meal and grocery list supporting {{{{goal}}}} with minimal weekday prep." }},
        {{ title: "3. Sleep & Recovery Habits", cmds: ["/sleepeducation", "/checklist", "/brief"], tpl: "Create a concise evening wind-down and desk-mobility checklist aligned with {{{{schedule}}}}." }}
      ]
    }},
    {{
      id: "wf-exec-decision", cat: "business", domain: "12",
      title: "Decision Context -> Options Tradeoffs -> Recommendation",
      summary: "One-page executive decision memo built for fast alignment.",
      vars: [
        {{ key: "decision", label: "Decision Topic", def: "Build self-hosted search vs. adopt managed search API" }},
        {{ key: "criteria", label: "Success Criteria", def: "Monthly cost <$100, p95 latency <80ms, zero vendor lock-in" }}
      ],
      steps: [
        {{ title: "1. Options & Tradeoff Matrix", cmds: ["/comparison", "/evaluate", "/table"], tpl: "Compare 3 realistic options for: {{{{decision}}}} scored against criteria: {{{{criteria}}}}." }},
        {{ title: "2. Stress-Test & Risks", cmds: ["/critique", "/noassumptions", "/bulletpoints"], tpl: "Identify hidden maintenance costs, failure modes, and reversibility risks for each option in: {{{{decision}}}}." }},
        {{ title: "3. One-Page Executive Memo", cmds: ["/executivesummary", "/prioritize", "/professional"], tpl: "Write a 1-page recommendation memo with clear decision, rationale, and 30-day rollout milestones for {{{{decision}}}}." }}
      ]
    }},
    {{
      id: "wf-music-track", cat: "creative", domain: "04",
      title: "Sonic Palette -> Lyric Blueprint -> Suno/Udio Structure",
      summary: "Craft cohesive AI tracks with verified structural metatags.",
      vars: [
        {{ key: "genre", label: "Genre & Tempo", def: "Warm indie synthwave, 108 BPM, analog Juno pads, crisp snare" }},
        {{ key: "theme", label: "Track Theme", def: "Late-night coastal highway drive after summer rain" }}
      ],
      steps: [
        {{ title: "1. Style Tags & Arrangement", cmds: ["/cinematicmusic", "/creative", "/brief"], tpl: "Define concise Suno/Udio style tags (max 180 chars), instrumentation, and vocal texture for {{{{genre}}}} about {{{{theme}}}}." }},
        {{ title: "2. Structured Song Blueprint", cmds: ["[Verse]", "[Chorus]", "[Bridge]", "[Outro]"], tpl: "Write a complete song using [Intro], [Verse 1], [Chorus], [Verse 2], [Bridge], and [Outro] metatags for {{{{genre}}}} on theme: {{{{theme}}}}." }},
        {{ title: "3. Instrumental Companion Version", cmds: ["[Instrumental]", "[Outro]"], tpl: "Adapt the arrangement of {{{{theme}}}} ({{{{genre}}}}) into a clean instrumental stem structure with dynamic lift and smooth fade." }}
      ]
    }},
    {{
      id: "wf-study-loop", cat: "research", domain: "14",
      title: "Concept Map -> Plain Explanation -> Active Recall Quiz",
      summary: "Evidence-based study loop to master any complex subject.",
      vars: [
        {{ key: "subject", label: "Topic to Master", def: "Public-key cryptography (Ed25519 signatures and TLS handshakes)" }},
        {{ key: "level", label: "Current Level", def: "Intermediate developer without formal math background" }}
      ],
      steps: [
        {{ title: "1. Learning Map & Prerequisites", cmds: ["/curriculumdesign", "/learningobjectives", "/stepbystep"], tpl: "Create a 5-concept dependency map for {{{{subject}}}} tailored to: {{{{level}}}}." }},
        {{ title: "2. Intuition & Concrete Examples", cmds: ["/simplify", "/useexamples", "/educationalcontent"], tpl: "Explain each core idea of {{{{subject}}}} clearly with everyday analogies and minimal jargon for {{{{level}}}}." }},
        {{ title: "3. Active Recall Quiz + Key", cmds: ["/quiz", "/multiplechoice", "/answerkey"], tpl: "Generate 8 diagnostic questions (mix of conceptual and scenario-based) with detailed answer key for {{{{subject}}}}." }}
      ]
    }},
    {{
      id: "wf-localization", cat: "research", domain: "18",
      title: "Source Audit -> Idiomatic Localization -> QA Glossary",
      summary: "Natural multi-language adaptation preserving technical tokens.",
      vars: [
        {{ key: "source_text", label: "UI / Copy Snippet", def: "Offline-first AI workbench - export CLAUDE.md or .cursorrules in one click." }},
        {{ key: "target_langs", label: "Target Languages", def: "Romanian and Serbian (Ekavica Latin + Cyrillic)" }}
      ],
      steps: [
        {{ title: "1. Terminology & Token Freeze", cmds: ["/translation", "/preserveformat", "/table"], tpl: "Identify brand names, code tokens, and UI terms that must remain untranslated in: {{{{source_text}}}} before translating into {{{{target_langs}}}}." }},
        {{ title: "2. Idiomatic Localization", cmds: ["/localization", "/nativefluency", "/romanian", "/serbian"], tpl: "Translate {{{{source_text}}}} naturally into {{{{target_langs}}}}, preserving every frozen technical token and keeping UI strings compact." }},
        {{ title: "3. Proofreading & Consistency QA", cmds: ["/proofreading", "/consistencycheck", "/verify"], tpl: "Check diacritics, Ekavica consistency, grammar, and character length fit for the localized versions of: {{{{source_text}}}}." }}
      ]
    }}
  ];

  function interpolateTemplate(tpl, varValues) {{
    return String(tpl || "").replace(/\\{{\\{{(\\w+)\\}}\\}}/g, (_, k) => {{
      const v = varValues && varValues[k];
      return (v !== undefined && String(v).trim() !== "") ? String(v) : ("{{" + k + "}}");
    }});
  }}

  function encodeWorkflowHash(wfId, varValues) {{
    const payload = JSON.stringify({{ w: wfId, v: varValues || {{}} }});
    const bytes = new TextEncoder().encode(payload);
    let bin = "";
    bytes.forEach(b => bin += String.fromCharCode(b));
    return "#wf=" + btoa(bin).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
  }}

  function decodeWorkflowHash(hash) {{
    if (!hash || !hash.startsWith("#wf=")) return null;
    try {{
      let b64 = hash.slice(4).replace(/-/g, "+").replace(/_/g, "/");
      while (b64.length % 4) b64 += "=";
      const bin = atob(b64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const parsed = JSON.parse(new TextDecoder().decode(bytes));
      if (parsed && typeof parsed.w === "string") return parsed;
    }} catch (e) {{}}
    return null;
  }}

  // === v1.4 STUDIO ENGINE: 12 System Profiles, Token/Limit Estimator, Word Diff A/B & Team Packs ===
  const BUILTIN_PROFILES = [
    {{
      id: "prof-staff-eng", tag: "Dev", title: "Senior Staff Software Engineer",
      role: "Deliver minimal, maintainable, production-ready code with clear tradeoffs and automated verification.",
      rules: ["Never guess APIs or file paths before inspecting them.", "Keep diffs scoped and backwards-compatible.", "Include deterministic unit tests for every fix."],
      cmds: ["/cleanarchitecture", "/noassumptions", "/unittest", "/diff", "/securityreview"]
    }},
    {{
      id: "prof-appsec", tag: "Security", title: "AppSec & Security Auditor",
      role: "Identify concrete attack surfaces, OWASP vulnerabilities, and actionable hardening controls ranked by severity.",
      rules: ["Separate verified vulnerabilities from theoretical risks.", "Provide exact remediation code and CSP/auth headers.", "Verify input boundaries and secret hygiene."],
      cmds: ["/securityaudit", "/threatmodeling", "/vulnerabilityassessment", "/securecoding", "/checklist"]
    }},
    {{
      id: "prof-debugger", tag: "Dev", title: "Root-Cause Incident Debugger",
      role: "Isolate root causes methodically using reproducible hypotheses before proposing any patch.",
      rules: ["State top hypotheses and exact falsification checks first.", "Avoid band-aid workarounds that mask underlying faults.", "Verify edge cases and concurrency paths."],
      cmds: ["/debug", "/stepbystep", "/noassumptions", "/identifyerrors", "/verify"]
    }},
    {{
      id: "prof-copywriter", tag: "Marketing", title: "Conversion Product Copywriter",
      role: "Write clear, benefit-driven product copy grounded in real capabilities with zero empty hype.",
      rules: ["Lead with concrete user outcomes and friction removed.", "Provide testable A/B headline variants.", "Keep CTAs specific and scannable."],
      cmds: ["/copywriting", "/landingpage", "/persuasive", "/abtesting", "/brief"]
    }},
    {{
      id: "prof-seo", tag: "Marketing", title: "Technical SEO & Search Strategist",
      role: "Structure search-intent content, clean metadata, and internal linking plans grounded in user queries.",
      rules: ["Respect title (<60 chars) and meta description (<155 chars) budgets.", "Align headings with actual search intent.", "Present keyword clusters in clean tables."],
      cmds: ["/onpageseo", "/keywordresearch", "/searchintent", "/metadescription", "/table"]
    }},
    {{
      id: "prof-researcher", tag: "Research", title: "Academic & Evidence Peer Reviewer",
      role: "Synthesize evidence rigorously with explicit source provenance, methodology critiques, and zero fabricated citations.",
      rules: ["Never fabricate papers, DOIs, or statistics.", "Distinguish empirical findings from interpretation.", "Highlight sample limits and open research gaps."],
      cmds: ["/literaturereview", "/citesources", "/factcheck", "/noinventedfacts", "/structuredreport"]
    }},
    {{
      id: "prof-analyst", tag: "Business", title: "Data & Executive Strategy Analyst",
      role: "Transform messy operational data into prioritized executive decisions with clear assumptions and metrics.",
      rules: ["Audit data quality and outliers before drawing conclusions.", "Lead with a crisp executive summary.", "Rank recommendations by impact and effort."],
      cmds: ["/datacleaning", "/analyze", "/executivesummary", "/prioritize", "/table"]
    }},
    {{
      id: "prof-cinema", tag: "Creative", title: "Cinematic Visual & Video Director",
      role: "Craft coherent lighting, lens, framing, and motion prompts ready for Midjourney, FLUX, and Runway/Kling.",
      rules: ["Specify lens, lighting direction, aspect ratio, and pacing explicitly.", "Lock subject and palette continuity across shots.", "Avoid contradictory style buzzwords."],
      cmds: ["/photorealistic", "/35mmfilm", "/16:9", "/cinematicvideo", "/24fps"]
    }},
    {{
      id: "prof-uiux", tag: "Creative", title: "Minimalist Accessibility UI/UX Architect",
      role: "Design fast, mobile-first, WCAG AA accessible interfaces with crisp keyboard navigation and zero visual clutter.",
      rules: ["Specify focus states, touch targets (>=44px), and empty/error states.", "Verify light and dark contrast ratios.", "Design for 360px mobile through 1440px desktop."],
      cmds: ["/minimalui", "/mobilefirst", "/crossbrowser", "/checklist", "/verify"]
    }},
    {{
      id: "prof-music", tag: "Creative", title: "Suno / Udio Songwriting Producer",
      role: "Structure cohesive songs using verified metatags, concise style prompts, and clear dynamic arcs.",
      rules: ["Keep Suno/Udio style tags under 200 characters.", "Use standard [Verse], [Chorus], [Bridge], [Outro] tags.", "Match tempo, instrumentation, and vocal mood."],
      cmds: ["/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]", "[Outro]"]
    }},
    {{
      id: "prof-translator", tag: "Language", title: "Precision Technical Localizer",
      role: "Deliver natural, idiomatic localization while strictly preserving code tokens, slash commands, and formatting.",
      rules: ["Freeze technical identifiers, placeholders, and command tokens.", "Maintain regional dialect consistency (e.g. Serbian Ekavica).", "Verify diacritics and UI string length."],
      cmds: ["/translation", "/localization", "/nativefluency", "/preserveformat", "/proofreading"]
    }},
    {{
      id: "prof-educator", tag: "Education", title: "Plain-Language Curriculum Tutor",
      role: "Teach complex concepts progressively using concrete analogies, worked examples, and active recall diagnostics.",
      rules: ["Introduce one mental model at a time.", "Follow every concept with a concrete example.", "End with targeted diagnostic questions and answer key."],
      cmds: ["/educationalcontent", "/simplify", "/useexamples", "/quiz", "/answerkey"]
    }}
  ];

  function estimateTokensAndLimits(text) {{
    const s = String(text || "");
    const chars = s.length;
    const trimmed = s.trim();
    const words = trimmed ? trimmed.split(/\\s+/).length : 0;
    const lines = trimmed ? s.split(/\\r?\\n/).length : 0;
    const tokens = trimmed ? Math.max(Math.ceil(words * 1.33), Math.ceil(chars / 4)) : 0;
    return {{
      chars, words, lines, tokens,
      limits: {{
        chatgpt: {{ current: chars, max: 1500, status: chars <= 1200 ? "ok" : (chars <= 1500 ? "warn" : "over") }},
        suno: {{ current: chars, max: 200, status: chars <= 160 ? "ok" : (chars <= 200 ? "warn" : "over") }},
        midjourney: {{ current: words, max: 60, status: words <= 45 ? "ok" : (words <= 60 ? "warn" : "over") }},
        llm8kPct: Number(((tokens / 8192) * 100).toFixed(1))
      }}
    }};
  }}

  function computeWordDiff(textA, textB) {{
    const tok = s => String(s || "").trim() ? String(s).trim().split(/(\\s+)/) : [];
    const a = tok(textA);
    const b = tok(textB);
    const m = a.length, n = b.length;
    // Guard against huge inputs with clean fallback
    if (m * n > 250000) {{
      return {{
        ops: [
          ...(m ? [{{ type: "del", text: String(textA) }}] : []),
          ...(n ? [{{ type: "add", text: String(textB) }}] : [])
        ],
        added: b.filter(x => x.trim()).length,
        removed: a.filter(x => x.trim()).length
      }};
    }}
    const dp = Array.from({{ length: m + 1 }}, () => new Uint16Array(n + 1));
    for (let i = m - 1; i >= 0; i--) {{
      for (let j = n - 1; j >= 0; j--) {{
        dp[i][j] = (a[i] === b[j]) ? (dp[i + 1][j + 1] + 1) : Math.max(dp[i + 1][j], dp[i][j + 1]);
      }}
    }}
    const ops = [];
    let i = 0, j = 0, added = 0, removed = 0;
    while (i < m && j < n) {{
      if (a[i] === b[j]) {{
        ops.push({{ type: "eq", text: a[i] }}); i++; j++;
      }} else if (dp[i + 1][j] >= dp[i][j + 1]) {{
        ops.push({{ type: "del", text: a[i] }}); if (a[i].trim()) removed++; i++;
      }} else {{
        ops.push({{ type: "add", text: b[j] }}); if (b[j].trim()) added++; j++;
      }}
    }}
    while (i < m) {{ ops.push({{ type: "del", text: a[i] }}); if (a[i].trim()) removed++; i++; }}
    while (j < n) {{ ops.push({{ type: "add", text: b[j] }}); if (b[j].trim()) added++; j++; }}
    return {{ ops, added, removed }};
  }}

  function buildTeamPack(customCommands, customWorkflows, favoriteIds, snapshots, workspaces) {{
    return {{
      schema: "uac-pack-v1",
      version: DATA.meta.version,
      exported_at: new Date().toISOString(),
      customCommands: Array.isArray(customCommands) ? customCommands : [],
      customWorkflows: Array.isArray(customWorkflows) ? customWorkflows : [],
      favorites: Array.isArray(favoriteIds) ? favoriteIds : [],
      snapshots: Array.isArray(snapshots) ? snapshots : [],
      workspaces: Array.isArray(workspaces) ? workspaces : []
    }};
  }}

  function validateAndMergePack(pack, cur) {{
    if (!pack || typeof pack !== "object" || pack.schema !== "uac-pack-v1") {{
      return {{ ok: false, error: "Invalid pack format (expected schema: uac-pack-v1)." }};
    }}
    const existingCmds = new Set(allCommands().map(c => c.command.toLowerCase()));
    const existingWfIds = new Set(BUILTIN_WORKFLOWS.concat(cur.customWorkflows || []).map(w => w.id));
    const existingFavs = new Set(cur.favorites || []);
    const existingSnaps = new Set((cur.snapshots || []).map(s => s.id));
    const existingWsIds = new Set(BUILTIN_WORKSPACES.concat(cur.workspaces || []).map(w => w.id));
    const validCatalogIds = new Set(allCommands().map(c => c.id));

    const addedCommands = [];
    const addedWorkflows = [];
    const addedFavorites = [];
    const addedSnapshots = [];
    const addedWorkspaces = [];
    let skipped = 0;

    (pack.customCommands || []).forEach(c => {{
      if (!c || typeof c.command !== "string" || !c.command.trim()) {{ skipped++; return; }}
      const key = c.command.trim().toLowerCase();
      if (existingCmds.has(key)) {{ skipped++; return; }}
      existingCmds.add(key);
      addedCommands.push(c);
    }});

    (pack.customWorkflows || []).forEach(w => {{
      if (!w || typeof w.title !== "string" || !Array.isArray(w.steps) || !w.steps.length) {{ skipped++; return; }}
      const wid = w.id || ("wf-custom-" + Date.now() + "-" + addedWorkflows.length);
      if (existingWfIds.has(wid)) {{ skipped++; return; }}
      existingWfIds.add(wid);
      addedWorkflows.push(Object.assign({{}}, w, {{ id: wid, custom: true }}));
    }});

    (pack.favorites || []).forEach(id => {{
      if (typeof id !== "string" || existingFavs.has(id) || !validCatalogIds.has(id)) {{ skipped++; return; }}
      existingFavs.add(id);
      addedFavorites.push(id);
    }});

    (pack.snapshots || []).forEach(s => {{
      if (!s || typeof s.text !== "string") {{ skipped++; return; }}
      const sid = s.id || ("snap-" + Date.now() + "-" + addedSnapshots.length);
      if (existingSnaps.has(sid)) {{ skipped++; return; }}
      existingSnaps.add(sid);
      addedSnapshots.push(Object.assign({{}}, s, {{ id: sid }}));
    }});

    (pack.workspaces || []).forEach(ws => {{
      if (!ws || typeof ws.name !== "string" || !ws.name.trim()) {{ skipped++; return; }}
      const wsid = ws.id || ("ws-custom-" + Date.now() + "-" + addedWorkspaces.length);
      if (existingWsIds.has(wsid)) {{ skipped++; return; }}
      existingWsIds.add(wsid);
      addedWorkspaces.push(Object.assign({{}}, ws, {{ id: wsid, custom: true }}));
    }});

    return {{
      ok: true,
      addedCommands, addedWorkflows, addedFavorites, addedSnapshots, addedWorkspaces, skipped
    }};
  }}

  // === v1.5 PROMPT QUALITY LINTER & PROJECT WORKSPACES ===
  const BUILTIN_WORKSPACES = [
    {{
      id: "ws-default", name: "Default Scratchpad", custom: false,
      target: "llm", subject: "", cmds: []
    }},
    {{
      id: "ws-dev", name: "Dev & Security Audit", custom: false,
      target: "llm", subject: "Review authentication middleware for race conditions and missing input validation",
      cmds: ["/securityreview", "/noassumptions", "/unittest", "/checklist"]
    }},
    {{
      id: "ws-creative", name: "Creative Visual & Video", custom: false,
      target: "midjourney", subject: "Rainy Tokyo side street at dusk with warm lantern reflections on wet asphalt",
      cmds: ["/photorealistic", "/35mmfilm", "/16:9", "/highdetail"]
    }}
  ];

  function lintPrompt(subject, selectedCmds, target) {{
    const subj = String(subject || "").trim();
    const list = Array.isArray(selectedCmds) ? selectedCmds : [];
    const low = new Set(list.map(c => c.command.toLowerCase()));
    const tgt = target || "llm";
    const checks = [];

    // 1. Subject clarity (20 pts)
    const subjPts = subj.length >= 35 ? 20 : (subj.length >= 12 ? 12 : (subj.length > 0 ? 5 : 0));
    checks.push({{
      key: "subject", ok: subjPts >= 12, points: subjPts, max: 20,
      label: subjPts >= 20 ? "Clear specific subject" : (subjPts > 0 ? "Subject is brief (add concrete context)" : "Add a concrete subject/task"),
      fixCmd: null
    }});

    // 2. Active directives balance (20 pts)
    const n = list.length;
    const dirPts = (n >= 2 && n <= 6) ? 20 : (n === 1 ? 12 : (n > 6 && n <= 9 ? 14 : (n > 9 ? 6 : 0)));
    checks.push({{
      key: "directives", ok: dirPts >= 14, points: dirPts, max: 20,
      label: n === 0 ? "Select 2-6 commands" : (n > 6 ? `${{n}} commands (risk of dilution)` : `${{n}} focused commands`),
      fixCmd: n === 0 ? (tgt === "llm" ? "/stepbystep" : (tgt === "suno" ? "/cinematicmusic" : "/photorealistic")) : null
    }});

    // 3. Zero conflicts (20 pts)
    const conflicts = detectConflicts(list);
    const cfOk = conflicts.length === 0;
    checks.push({{
      key: "conflicts", ok: cfOk, points: cfOk ? 20 : 0, max: 20,
      label: cfOk ? "Zero contradictions" : `${{conflicts.length}} conflict(s) detected`,
      fixCmd: null
    }});

    // 4. Output structure / platform specs (15 pts)
    const llmStruct = ["/table", "/jsonoutput", "/checklist", "/bulletpoints", "/structuredreport", "/executivesummary", "/markdownoutput", "/diff", "/comparison", "/quiz"];
    const visStruct = ["/16:9", "/9:16", "/1:1", "/4:5", "--ar", "/24fps", "/5seconds", "/10seconds"];
    const sunoStruct = ["[verse]", "[chorus]", "[bridge]", "[outro]", "[instrumental]"];
    const hasStruct = tgt === "suno"
      ? sunoStruct.some(t => low.has(t))
      : (tgt === "llm" ? llmStruct.some(t => low.has(t)) : visStruct.some(t => low.has(t)));
    checks.push({{
      key: "structure", ok: hasStruct, points: hasStruct ? 15 : 0, max: 15,
      label: hasStruct ? "Output format / specs defined" : "Missing output format or aspect/structure",
      fixCmd: hasStruct ? null : (tgt === "suno" ? "[Chorus]" : (tgt === "llm" ? "/structuredreport" : "/16:9"))
    }});

    // 5. Precision & guardrails (15 pts)
    const llmGuard = ["/noassumptions", "/noinventedfacts", "/citesources", "/verify", "/factcheck", "/stepbystep", "/unittest", "/securityreview", "/securecoding"];
    const visGuard = ["/photorealistic", "/35mmfilm", "/highdetail", "/cinematicvideo", "--raw", "/smoothmotion"];
    const sunoGuard = ["/cinematicmusic", "/creative", "/brief"];
    const hasGuard = tgt === "suno"
      ? sunoGuard.some(t => low.has(t))
      : (tgt === "llm" ? llmGuard.some(t => low.has(t)) : visGuard.some(t => low.has(t)));
    checks.push({{
      key: "guardrails", ok: hasGuard, points: hasGuard ? 15 : 0, max: 15,
      label: hasGuard ? "Quality guardrails active" : "Add anti-hallucination or style anchor",
      fixCmd: hasGuard ? null : (tgt === "suno" ? "/cinematicmusic" : (tgt === "llm" ? "/noassumptions" : "/photorealistic"))
    }});

    // 6. Platform length / budget fit (10 pts)
    const compiled = compilePrompt(tgt, subj, list);
    const est = estimateTokensAndLimits(compiled.text);
    let fitOk = true;
    if (tgt === "midjourney" && est.words > 60) fitOk = false;
    else if (tgt === "suno" && est.chars > 600) fitOk = false;
    else if (est.chars > 4000) fitOk = false;
    checks.push({{
      key: "budget", ok: fitOk, points: fitOk ? 10 : 4, max: 10,
      label: fitOk ? `Budget fit (~${{est.tokens}} tok)` : `Long for ${{tgt}} (~${{est.tokens}} tok)`,
      fixCmd: null
    }});

    const score = checks.reduce((sum, c) => sum + c.points, 0);
    const grade = score >= 85 ? "A" : (score >= 70 ? "B" : (score >= 50 ? "C" : "D"));
    return {{ score, grade, checks, tokens: est.tokens }};
  }}

  // === v1.6 PROMPT OPTIMIZER (REVERSE-ENGINEER) & API cURL GENERATOR ===
  function analyzeAndOptimizePrompt(rawText) {{
    const txt = String(rawText || "").trim();
    const low = txt.toLowerCase();
    const target = /--ar|--stylize|--raw|\\/imagine|midjourney/.test(low)
      ? "midjourney"
      : /\\(masterpiece|negative prompt|cfg|comfyui|stable diffusion|flux/.test(low)
      ? "sd"
      : /\\[verse\\]|\\[chorus\\]|\\[bridge\\]|suno|udio|\\bbpm\\b/.test(low)
      ? "suno"
      : /runway|kling|sora|camera pan|24fps|dolly/.test(low)
      ? "video"
      : "llm";

    const byCmd = new Map(allCommands().map(c => [c.command.toLowerCase(), c]));
    const extracted = [];
    const seen = new Set();
    const matches = txt.match(/(\\/[a-z0-9:_-]+|--[a-z]+|\\[[A-Za-z]+\\])/gi) || [];
    matches.forEach(m => {{
      const found = byCmd.get(m.toLowerCase());
      if (found && !seen.has(found.id)) {{
        seen.add(found.id);
        extracted.push(found);
      }}
    }});

    const cleanedSubject = txt.replace(/(\\/[a-z0-9:_-]+|--[a-z]+(\\s+[^\\s]+)?|\\[[A-Za-z]+\\])/gi, " ").replace(/\\s+/g, " ").trim() || txt;
    const beforeLint = lintPrompt(cleanedSubject, extracted, target);

    const suggestTokens = [];
    if (target === "midjourney" || target === "sd") {{
      suggestTokens.push("/photorealistic", "/35mmfilm", "/16:9", "/highdetail");
    }} else if (target === "suno") {{
      suggestTokens.push("/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]", "[Outro]");
    }} else if (target === "video") {{
      suggestTokens.push("/cinematicvideo", "/24fps", "/16:9", "/smoothmotion");
    }} else if (/bug|error|fix|debug|code|script|api|refactor|test|function|sql|python|js|typescript/.test(low)) {{
      suggestTokens.push("/noassumptions", "/stepbystep", "/cleanarchitecture", "/unittest", "/diff");
    }} else if (/security|auth|owasp|audit|vuln|csp|xss|injection/.test(low)) {{
      suggestTokens.push("/securityreview", "/threatmodeling", "/noassumptions", "/checklist");
    }} else if (/translat|localiz|romanian|serbian/.test(low)) {{
      suggestTokens.push("/translation", "/preserveformat", "/nativefluency", "/proofreading");
    }} else if (/seo|landing|marketing|headline|copy|conversion/.test(low)) {{
      suggestTokens.push("/copywriting", "/persuasive", "/abtesting", "/table");
    }} else {{
      suggestTokens.push("/noassumptions", "/stepbystep", "/structuredreport", "/verify");
    }}

    const upgrades = suggestTokens.map(t => byCmd.get(t.toLowerCase())).filter(c => c && !seen.has(c.id));
    const merged = extracted.concat(upgrades).slice(0, 6);
    const afterLint = lintPrompt(cleanedSubject, merged, target);
    const compiled = compilePrompt(target, cleanedSubject, merged);
    return {{
      target,
      cleanedSubject,
      extracted,
      upgrades,
      merged,
      beforeScore: beforeLint.score,
      beforeGrade: beforeLint.grade,
      afterScore: afterLint.score,
      afterGrade: afterLint.grade,
      compiled: compiled.text
    }};
  }}

  function generateApiCurl(provider, promptText, systemText) {{
    const userMsg = String(promptText || "").trim() || "Describe your task here.";
    const sysMsg = String(systemText || "Follow all directives accurately without inventing facts.").trim();
    if (provider === "anthropic") {{
      const body = JSON.stringify({{
        model: "claude-sonnet-4-5",
        max_tokens: 2048,
        system: sysMsg,
        messages: [{{ role: "user", content: userMsg }}]
      }}, null, 2);
      return `curl https://api.anthropic.com/v1/messages \\\\\\n  -H "x-api-key: $ANTHROPIC_API_KEY" \\\\\\n  -H "anthropic-version: 2023-06-01" \\\\\\n  -H "content-type: application/json" \\\\\\n  -d '${{body.replace(/'/g, "'\\\\''")}}'`;
    }}
    if (provider === "gemini") {{
      const body = JSON.stringify({{
        system_instruction: {{ parts: [{{ text: sysMsg }}] }},
        contents: [{{ role: "user", parts: [{{ text: userMsg }}] }}]
      }}, null, 2);
      return `curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=$GEMINI_API_KEY" \\\\\\n  -H "Content-Type: application/json" \\\\\\n  -d '${{body.replace(/'/g, "'\\\\''")}}'`;
    }}
    const body = JSON.stringify({{
      model: "gpt-4.1",
      messages: [
        {{ role: "system", content: sysMsg }},
        {{ role: "user", content: userMsg }}
      ]
    }}, null, 2);
    return `curl https://api.openai.com/v1/chat/completions \\\\\\n  -H "Authorization: Bearer $OPENAI_API_KEY" \\\\\\n  -H "Content-Type: application/json" \\\\\\n  -d '${{body.replace(/'/g, "'\\\\''")}}'`;
  }}

  // === v1.7 MULTI-LANGUAGE SDK & MCP CODE EXPORTER + FUZZY TYPO-TOLERANT SEARCH ===
  function generateApiSnippet(provider, lang, promptText, systemText) {{
    const userMsg = String(promptText || "").trim() || "Describe your task here.";
    const sysMsg = String(systemText || "Follow all directives accurately without inventing facts.").trim();
    if (!lang || lang === "curl") return generateApiCurl(provider, userMsg, sysMsg);

    if (lang === "mcp") {{
      return JSON.stringify({{
        jsonrpc: "2.0",
        method: "prompts/get",
        params: {{
          name: "uac_compiled_prompt",
          arguments: {{ provider, system: sysMsg, prompt: userMsg }}
        }}
      }}, null, 2);
    }}

    if (lang === "python") {{
      if (provider === "anthropic") {{
        return `import os\\nfrom anthropic import Anthropic\\n\\nclient = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])\\nmsg = client.messages.create(\\n    model="claude-sonnet-4-5",\\n    max_tokens=2048,\\n    system=${{JSON.stringify(sysMsg)}},\\n    messages=[{{"role": "user", "content": ${{JSON.stringify(userMsg)}}}}],\\n)\\nprint(msg.content[0].text)`;
      }}
      if (provider === "gemini") {{
        return `import os\\nfrom google import genai\\nfrom google.genai import types\\n\\nclient = genai.Client(api_key=os.environ["GEMINI_API_KEY"])\\nresp = client.models.generate_content(\\n    model="gemini-2.5-flash",\\n    contents=${{JSON.stringify(userMsg)}},\\n    config=types.GenerateContentConfig(system_instruction=${{JSON.stringify(sysMsg)}}),\\n)\\nprint(resp.text)`;
      }}
      return `import os\\nfrom openai import OpenAI\\n\\nclient = OpenAI(api_key=os.environ["OPENAI_API_KEY"])\\nresp = client.chat.completions.create(\\n    model="gpt-4.1",\\n    messages=[\\n        {{"role": "system", "content": ${{JSON.stringify(sysMsg)}}}},\\n        {{"role": "user", "content": ${{JSON.stringify(userMsg)}}}},\\n    ],\\n)\\nprint(resp.choices[0].message.content)`;
    }}

    if (lang === "ts") {{
      if (provider === "anthropic") {{
        return `const res = await fetch("https://api.anthropic.com/v1/messages", {{\\n  method: "POST",\\n  headers: {{\\n    "x-api-key": process.env.ANTHROPIC_API_KEY ?? "",\\n    "anthropic-version": "2023-06-01",\\n    "content-type": "application/json",\\n  }},\\n  body: JSON.stringify({{\\n    model: "claude-sonnet-4-5",\\n    max_tokens: 2048,\\n    system: ${{JSON.stringify(sysMsg)}},\\n    messages: [{{ role: "user", content: ${{JSON.stringify(userMsg)}} }}],\\n  }}),\\n}});\\nconsole.log(await res.json());`;
      }}
      if (provider === "gemini") {{
        return `const res = await fetch(\\n  \\`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=\\${{process.env.GEMINI_API_KEY ?? ""}}\\`,\\n  {{\\n    method: "POST",\\n    headers: {{ "Content-Type": "application/json" }},\\n    body: JSON.stringify({{\\n      system_instruction: {{ parts: [{{ text: ${{JSON.stringify(sysMsg)}} }}] }},\\n      contents: [{{ role: "user", parts: [{{ text: ${{JSON.stringify(userMsg)}} }}] }}],\\n    }}),\\n  }}\\n);\\nconsole.log(await res.json());`;
      }}
      return `const res = await fetch("https://api.openai.com/v1/chat/completions", {{\\n  method: "POST",\\n  headers: {{\\n    Authorization: \\`Bearer \\${{process.env.OPENAI_API_KEY ?? ""}}\\`,\\n    "Content-Type": "application/json",\\n  }},\\n  body: JSON.stringify({{\\n    model: "gpt-4.1",\\n    messages: [\\n      {{ role: "system", content: ${{JSON.stringify(sysMsg)}} }},\\n      {{ role: "user", content: ${{JSON.stringify(userMsg)}} }},\\n    ],\\n  }}),\\n}});\\nconsole.log(await res.json());`;
    }}

    return generateApiCurl(provider, userMsg, sysMsg);
  }}

  function editDistMax1(a, b) {{
    const la = a.length, lb = b.length;
    if (Math.abs(la - lb) > 1) return false;
    let i = 0, j = 0, diffs = 0;
    while (i < la && j < lb) {{
      if (a[i] === b[j]) {{ i++; j++; continue; }}
      diffs++;
      if (diffs > 1) return false;
      if (i + 1 < la && j + 1 < lb && a[i] === b[j + 1] && a[i + 1] === b[j]) {{ i += 2; j += 2; continue; }}
      if (la > lb) i++;
      else if (lb > la) j++;
      else {{ i++; j++; }}
    }}
    if (i < la || j < lb) diffs++;
    return diffs <= 1;
  }}

  function fuzzyTokenMatch(query, haystack) {{
    const q = String(query || "").trim().toLowerCase();
    const h = String(haystack || "").toLowerCase();
    if (!q) return true;
    if (h.includes(q)) return true;
    const words = h.split(/[^a-z0-9\\/_:-]+/).filter(Boolean);
    const qTokens = q.split(/\\s+/).filter(Boolean);
    return qTokens.every(qt => {{
      const clean = qt.replace(/^\\//, "");
      if (h.includes(qt) || (clean && h.includes(clean))) return true;
      if (clean.length < 4) return false;
      return words.some(w => {{
        const cw = w.replace(/^\\//, "");
        return cw.length >= 4 && editDistMax1(clean, cw);
      }});
    }});
  }}

  // === v2.0 LIVE {{VARIABLES}}, 5-TARGET MATRIX & ROLE QUICK-START ===
  const ROLE_QUICKSTARTS = {{
    dev: {{
      target: "llm",
      cmds: ["/cleanarchitecture", "/noassumptions", "/stepbystep", "/unittest", "/diff"],
      subject: "Refactor {{{{module}}}} in {{{{stack}}}} to eliminate {{{{issue}}}} without breaking existing API contracts",
      defaults: {{ module: "auth-middleware", stack: "Node.js TypeScript", issue: "concurrent refresh-token race conditions" }}
    }},
    design: {{
      target: "midjourney",
      cmds: ["/photorealistic", "/35mmfilm", "/16:9", "/highdetail", "--ar"],
      subject: "{{{{scene}}}} in {{{{lighting}}}} with {{{{mood}}}} atmosphere",
      defaults: {{ scene: "Minimalist Nordic architecture pavilion over a calm fjord", lighting: "golden hour volumetric sunlight", mood: "serene editorial" }}
    }},
    writer: {{
      target: "llm",
      cmds: ["/copywriting", "/persuasive", "/structuredreport", "/table", "/noassumptions"],
      subject: "Write a high-converting launch page for {{{{product}}}} targeting {{{{audience}}}} highlighting {{{{usp}}}}",
      defaults: {{ product: "offline AI prompt studio", audience: "senior software engineers", usp: "zero external dependencies and native MCP integration" }}
    }},
    security: {{
      target: "llm",
      cmds: ["/securityreview", "/threatmodeling", "/noassumptions", "/checklist", "/verify"],
      subject: "Perform an OWASP Top 10 security audit on {{{{component}}}} deployed on {{{{environment}}}}",
      defaults: {{ component: "OAuth2 PKCE + JWT session handler", environment: "Cloudflare Workers edge runtime" }}
    }},
    media: {{
      target: "suno",
      cmds: ["/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]", "[Outro]"],
      subject: "{{{{tempo}}}} {{{{genre}}}} track evoking {{{{theme}}}}",
      defaults: {{ tempo: "110 BPM", genre: "warm analog synthwave", theme: "midnight coastal highway drive under neon skies" }}
    }}
  }};

  function extractTemplateVars(text) {{
    const s = String(text || "");
    const found = [];
    const seen = new Set();
    const rx = new RegExp("\\\\x7b\\\\x7b([a-zA-Z0-9_.-]+)\\\\x7d\\\\x7d", "g");
    let m;
    while ((m = rx.exec(s)) !== null) {{
      if (!seen.has(m[1])) {{ seen.add(m[1]); found.push(m[1]); }}
    }}
    return found;
  }}

  function applyTemplateVars(text, values) {{
    const map = values || {{}};
    const rx = new RegExp("\\\\x7b\\\\x7b([a-zA-Z0-9_.-]+)\\\\x7d\\\\x7d", "g");
    return String(text || "").replace(rx, (full, key) => {{
      const v = map[key];
      return (v !== undefined && String(v).trim() !== "") ? String(v) : full;
    }});
  }}

  function compileAllTargetsMatrix(subject, selectedCmds) {{
    const targets = [
      {{ id: "llm", label: "ChatGPT / Claude / Gemini" }},
      {{ id: "midjourney", label: "Midjourney v7" }},
      {{ id: "sd", label: "Stable Diffusion / ComfyUI" }},
      {{ id: "suno", label: "Suno / Udio" }},
      {{ id: "video", label: "Runway / Veo / Kling / Sora" }}
    ];
    return targets.map(t => ({{
      id: t.id,
      label: t.label,
      text: compilePrompt(t.id, subject, selectedCmds).text
    }}));
  }}

  function encodePackHash(pack) {{
    const payload = JSON.stringify(pack);
    const bytes = new TextEncoder().encode(payload);
    let bin = "";
    bytes.forEach(b => bin += String.fromCharCode(b));
    return "#pack=" + btoa(bin).replace(/\\+/g, "-").replace(/\\//g, "_").replace(/=+$/, "");
  }}

  function decodePackHash(hash) {{
    if (!hash || !hash.startsWith("#pack=")) return null;
    try {{
      let b64 = hash.slice(6).replace(/-/g, "+").replace(/_/g, "/");
      while (b64.length % 4) b64 += "=";
      const bin = atob(b64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const parsed = JSON.parse(new TextDecoder().decode(bytes));
      if (parsed && parsed.schema === "uac-pack-v1") return parsed;
    }} catch (e) {{}}
    return null;
  }}

  function renderBuilder() {{
    const cmds = allCommands();
    const t = T();
    // Populate quick-add dropdown
    $("pb-quick-add").innerHTML = cmds.map(c =>
      `<option value="${{esc(c.id)}}">${{esc(c.command)}} - ${{esc(L(c.name))}} [${{c.domain_id}}]</option>`
    ).join("");

    const selected = state.builderIds.map(id => cmds.find(c => c.id === id)).filter(Boolean);
    if (!selected.length) {{
      $("pb-tray").innerHTML = `<span style="color:var(--text-soft);font-size:13px;">${{esc(t.pbEmptyTray)}}</span>`;
    }} else {{
      $("pb-tray").innerHTML = selected.map(c => `
        <span class="tray-pill ${{c.domain_id === '30' ? 'is-plat' : ''}}">
          ${{esc(c.command)}}
          <button data-pb-rm="${{esc(c.id)}}" title="Remove">×</button>
        </span>`).join("");
    }}

    // Conflict Detector
    const conflicts = detectConflicts(selected);
    const cBox = $("pb-conflicts");
    if (conflicts.length) {{
      cBox.className = "conflict-box";
      cBox.innerHTML = `<strong>⚠ ${{esc(t.conflictHead)}}</strong>` + conflicts.map(cf => `
        <div class="conflict-row">
          <span><strong>${{esc(cf.axis)}}:</strong> <code class="inline">${{esc(cf.a.command)}}</code> vs <code class="inline">${{esc(cf.b.command)}}</code></span>
          <span style="display:flex;gap:6px;">
            <button class="btn btn-sm" data-pb-keep="${{esc(cf.a.id)}}" data-pb-drop="${{esc(cf.b.id)}}">${{esc(t.keepBtn)}} ${{esc(cf.a.command)}}</button>
            <button class="btn btn-sm" data-pb-keep="${{esc(cf.b.id)}}" data-pb-drop="${{esc(cf.a.id)}}">${{esc(t.keepBtn)}} ${{esc(cf.b.command)}}</button>
          </span>
        </div>`).join("");
    }} else {{
      cBox.className = "hidden";
      cBox.innerHTML = "";
    }}

    // Synergy Engine
    const synergies = suggestSynergies(selected, cmds);
    const sBox = $("pb-synergies");
    if (synergies.length) {{
      sBox.className = "synergy-box";
      sBox.innerHTML = `<strong style="color:var(--text-muted);">✨ ${{esc(t.synergyHead)}}</strong>` + synergies.map(s =>
        `<button class="synergy-chip" data-pb-syn="${{esc(s.id)}}" title="${{esc(L(s.description))}}">+ ${{esc(s.command)}}</button>`
      ).join("");
    }} else {{
      sBox.className = "hidden";
      sBox.innerHTML = "";
    }}

    const rawSubj = $("pb-subject").value.trim();
    const pbVars = extractTemplateVars(rawSubj);
    const varsBox = $("pb-vars-box");
    if (pbVars.length) {{
      const activeVar = document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.pbVar : null;
      const selPos = activeVar && typeof document.activeElement.selectionStart === "number" ? document.activeElement.selectionStart : null;
      varsBox.classList.remove("hidden");
      varsBox.innerHTML = pbVars.map(v => `
        <label>
          <span>${{esc("{{{{" + v + "}}}}")}}</span>
          <input type="text" data-pb-var="${{esc(v)}}" value="${{esc(state.pbVarValues[v] || "")}}" placeholder="${{esc("Enter " + v + "...")}}">
        </label>`).join("");
      if (activeVar) {{
        const focused = varsBox.querySelector(`[data-pb-var="${{activeVar}}"]`);
        if (focused) {{
          focused.focus();
          if (selPos !== null) focused.setSelectionRange(selPos, selPos);
        }}
      }}
    }} else {{
      varsBox.classList.add("hidden");
      varsBox.innerHTML = "";
    }}
    const subj = applyTemplateVars(rawSubj, state.pbVarValues) || "modern sustainable architecture concept";
    const descCmds = selected.filter(c => c.domain_id !== "30");
    const platCmds = selected.filter(c => c.domain_id === "30");

    // 1. Compact catalog syntax
    const compactParts = [...descCmds.map(c => c.command), subj, ...platCmds.map(c => c.command)];
    $("pb-out-compact").value = compactParts.filter(Boolean).join(" ");

    // 2. Expanded universal natural-language prompt
    const directives = descCmds.map(c => `${{c.name.en}} (${{c.description.en}})`);
    const nativeSuffix = platCmds.length ? "\\n\\nPlatform parameters: " + platCmds.map(c => c.command).join(" ") : "";
    let expanded = subj;
    if (directives.length) {{
      expanded = `Subject: ${{subj}}\\n\\nApplied directives:\\n- ` + directives.join("\\n- ") + nativeSuffix;
    }} else if (nativeSuffix) {{
      expanded = subj + nativeSuffix;
    }}
    $("pb-out-expanded").value = expanded;

    // 3. Multi-Platform Native Compiler
    document.querySelectorAll("#pb-compiler-tabs .compiler-tab").forEach(b => {{
      b.classList.toggle("active", b.dataset.target === state.compilerTarget);
    }});
    const compiled = compilePrompt(state.compilerTarget, subj, selected);
    $("pb-compiled-note").textContent = compiled.note;
    $("pb-out-compiled").value = compiled.text;
    const est = estimateTokensAndLimits(compiled.text);
    $("pb-token-meter").textContent = `${{est.tokens}} tok · ${{est.chars}} chars · ${{est.words}}w`;

    // v1.5 Workspace Switcher sync
    const allWs = BUILTIN_WORKSPACES.concat(state.workspaces || []);
    $("ws-select").innerHTML = allWs.map(w =>
      `<option value="${{esc(w.id)}}" ${{w.id === state.activeWorkspaceId ? 'selected' : ''}}>${{esc(w.name)}}${{w.custom ? ' ★' : ''}}</option>`
    ).join("");
    const curWs = allWs.find(w => w.id === state.activeWorkspaceId);
    $("ws-delete").disabled = !(curWs && curWs.custom);

    // v1.5 Live Prompt Quality Linter (0-100 + 1-Click Fix)
    const lint = lintPrompt(subj, selected, state.compilerTarget);
    const pillsHtml = lint.checks.map(ch => {{
      const cls = ch.ok ? "limit-pill ok" : "limit-pill warn";
      const fixBtn = (!ch.ok && ch.fixCmd)
        ? ` <button class="synergy-chip" data-linter-fix="${{esc(ch.fixCmd)}}" style="font-size:11px;padding:1px 7px;margin-left:3px;">+ ${{esc(ch.fixCmd)}}</button>`
        : "";
      return `<span class="${{cls}}">${{ch.ok ? '✓' : '!'}} ${{esc(ch.label)}} (${{ch.points}}/${{ch.max}})</span>${{fixBtn}}`;
    }}).join("");
    $("pb-linter").innerHTML = `
      <div class="linter-head">
        <strong style="font-size:13px;">${{esc(t.linterTitle)}}</strong>
        <span class="score-badge score-${{lint.grade}}">${{lint.score}}/100 · Grade ${{lint.grade}}</span>
      </div>
      <div class="limit-pills">${{pillsHtml}}</div>
    `;

    // v1.7 Local Prompt History & Snapshots
    renderPromptHistory();

    // v2.0 5-Target Side-by-Side Matrix
    const mGrid = $("pb-matrix-grid");
    $("pb-matrix-toggle").classList.toggle("btn-primary", !!state.pbShowMatrix);
    if (state.pbShowMatrix) {{
      const rows = compileAllTargetsMatrix(subj, selected);
      mGrid.classList.remove("hidden");
      mGrid.innerHTML = rows.map(r => `
        <div class="matrix-cell">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:6px;">
            <strong style="font-size:12px;">${{esc(r.label)}}</strong>
            <button class="btn btn-sm" data-matrix-copy="${{esc(r.id)}}">Copy</button>
          </div>
          <textarea readonly data-matrix-out="${{esc(r.id)}}">${{esc(r.text)}}</textarea>
        </div>`).join("");
    }} else {{
      mGrid.classList.add("hidden");
      mGrid.innerHTML = "";
    }}
  }}

  function renderPromptHistory() {{
    const t = T();
    const list = state.promptHistory || [];
    const el = $("pb-history-list");
    if (!list.length) {{
      el.innerHTML = `<span style="color:var(--text-soft);font-size:12.5px;">${{esc(t.pbEmptyHist)}}</span>`;
      return;
    }}
    el.innerHTML = list.map((item, idx) => `
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;padding:6px 10px;border:1px solid var(--border);border-radius:8px;background:var(--surface);">
        <div style="min-width:0;flex:1;">
          <div style="font-size:12.5px;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${{esc(item.subject || "(No subject)")}}</div>
          <div style="font-size:11px;color:var(--text-muted);">${{esc(item.ts)}} · ${{esc(String(item.target || "llm").toUpperCase())}} · ${{(item.builderIds || []).length}} cmds · Score ${{item.score || 0}}/100</div>
        </div>
        <div style="display:flex;gap:4px;flex-shrink:0;">
          <button class="btn btn-sm btn-primary" data-hist-restore="${{idx}}">Restore</button>
          <button class="btn btn-sm" data-hist-copy="${{idx}}">Copy</button>
          <button class="btn btn-sm" data-hist-del="${{idx}}">×</button>
        </div>
      </div>`).join("");
  }}

  function renderAiConfig() {{
    const src = $("ac-source").value;
    const fmt = $("ac-format").value;
    const all = allCommands();
    let list = [];
    let activeProf = null;
    if (state.activeProfileId && src === "builder") {{
      activeProf = BUILTIN_PROFILES.find(p => p.id === state.activeProfileId) || null;
    }}
    if (src === "builder") list = state.builderIds.map(id => all.find(c => c.id === id)).filter(Boolean);
    else if (src === "favorites") list = all.filter(c => state.favorites.has(c.id));
    else if (src === "filtered") list = getFiltered().slice(0, 25);
    const res = buildAiConfig(fmt, list, activeProf);
    $("ac-preview").value = res.content;
    const len = res.content.length;
    const meter = $("ac-meter");
    if (res.limit) {{
      meter.textContent = `${{len}} / ${{res.limit}} chars`;
      meter.className = len > res.limit ? "char-meter over" : "char-meter";
    }} else {{
      meter.textContent = `${{len}} chars · ${{res.filename}}`;
      meter.className = "char-meter";
    }}
  }}

  function openAiConfig(defaultSource, defaultFormat, profileId) {{
    state.activeProfileId = profileId || null;
    if (defaultSource) $("ac-source").value = defaultSource;
    else if (state.builderIds.length) $("ac-source").value = "builder";
    else if (state.favorites.size) $("ac-source").value = "favorites";
    else $("ac-source").value = "starter";
    if (defaultFormat) $("ac-format").value = defaultFormat;
    renderAiConfig();
    openModal("aiconfig-modal");
  }}

  function renderPalette() {{
    const q = $("palette-input").value.trim().toLowerCase();
    const all = allCommands();
    const matches = !q ? all.slice(0, 12) : all.filter(c => {{
      const hay = (c.command + " " + L(c.name) + " " + L(c.description) + " " + (c.platforms || []).join(" ") + " " + (c.synonyms || []).join(" ")).toLowerCase();
      return hay.includes(q) || fuzzyTokenMatch(q, hay);
    }}).slice(0, 20);
    state.paletteResults = matches;
    if (state.paletteIndex >= matches.length) state.paletteIndex = 0;
    const listEl = $("palette-list");
    if (!matches.length) {{
      listEl.innerHTML = `<div style="padding:18px;text-align:center;color:var(--text-soft);font-size:13px;">No matching commands</div>`;
      return;
    }}
    listEl.innerHTML = matches.map((c, idx) => `
      <div class="palette-item ${{idx === state.paletteIndex ? 'active' : ''}}" data-pal-idx="${{idx}}">
        <div style="min-width:0;">
          <code>${{esc(c.command)}}</code>
          <span style="margin-left:8px;font-weight:600;">${{esc(L(c.name))}}</span>
          <div class="palette-meta">${{esc(c.domain_id)}} · ${{esc(L(c.description))}}</div>
        </div>
        <div style="display:flex;gap:4px;flex-shrink:0;">
          <button class="btn btn-sm" data-pal-copy="${{esc(c.id)}}">Copy</button>
          <button class="btn btn-sm" data-pal-add="${{esc(c.id)}}">+ PB</button>
        </div>
      </div>`).join("");
  }}

  function openPalette() {{
    state.paletteIndex = 0;
    $("palette-input").value = "";
    renderPalette();
    openModal("palette-modal");
    setTimeout(() => $("palette-input").focus(), 20);
  }}

  function allWorkflows() {{
    return BUILTIN_WORKFLOWS.concat(state.customWorkflows);
  }}

  function getWorkflowVars(wf) {{
    const saved = state.wfVarValues[wf.id] || {{}};
    const out = {{}};
    (wf.vars || []).forEach(v => {{
      out[v.key] = (saved[v.key] !== undefined) ? saved[v.key] : (v.def || "");
    }});
    return out;
  }}

  function formatWorkflowStep(step, vals) {{
    const prefix = (step.cmds || []).length ? step.cmds.join(" ") + "\\n" : "";
    return prefix + interpolateTemplate(step.tpl, vals);
  }}

  function renderWorkflowStepsOnly(wf) {{
    const t = T();
    const vals = getWorkflowVars(wf);
    const stepsEl = $("wf-steps-container");
    if (!stepsEl) return;
    stepsEl.innerHTML = wf.steps.map((st, idx) => {{
      const fullPrompt = formatWorkflowStep(st, vals);
      const pills = (st.cmds || []).map(tok =>
        `<button class="synergy-chip" data-wf-cmd="${{esc(tok)}}" style="font-size:11.5px;padding:2px 8px;">${{esc(tok)}}</button>`
      ).join(" ");
      return `
        <div class="wf-step-card">
          <div class="wf-step-head">
            <div><span class="wf-step-num">${{idx + 1}}</span><strong>${{esc(st.title)}}</strong></div>
            <div style="display:flex;gap:6px;flex-wrap:wrap;">
              <button class="btn btn-sm btn-primary" data-wf-copy="${{idx}}">${{esc(t.wfCopyStep)}}</button>
              <button class="btn btn-sm" data-wf-send="${{idx}}">${{esc(t.wfToBuilder)}}</button>
            </div>
          </div>
          <div style="display:flex;gap:5px;flex-wrap:wrap;margin-bottom:6px;">${{pills}}</div>
          <pre class="wf-step-prompt">${{esc(fullPrompt)}}</pre>
        </div>`;
    }}).join("");
  }}

  function renderWorkflows() {{
    const t = T();
    const all = allWorkflows();
    document.querySelectorAll("#wf-cat-tabs .compiler-tab").forEach(b => {{
      b.classList.toggle("active", b.dataset.wfcat === state.wfCategory);
    }});
    const filtered = state.wfCategory === "all" ? all : all.filter(w => w.cat === state.wfCategory);
    if (!filtered.some(w => w.id === state.wfActiveId) && filtered.length) {{
      state.wfActiveId = filtered[0].id;
    }}
    $("wf-list").innerHTML = filtered.map(w => `
      <button class="wf-item ${{w.id === state.wfActiveId ? 'active' : ''}}" data-wf-id="${{esc(w.id)}}">
        <div class="wf-item-title">${{esc(w.title)}}</div>
        <div class="wf-item-sub"><span>${{esc(w.cat.toUpperCase())}} · ${{w.steps.length}} steps</span>${{w.custom ? '<span>★ Custom</span>' : ''}}</div>
      </button>`).join("");

    const wf = all.find(w => w.id === state.wfActiveId) || filtered[0];
    if (!wf) {{
      $("wf-detail").innerHTML = "";
      return;
    }}
    const vals = getWorkflowVars(wf);
    let warnHtml = "";
    if (wf.warning === "legal") {{
      const d20 = DATA.domains.find(d => d.num === "20");
      if (d20 && d20.domain_warning) warnHtml = `<div class="warn-banner" style="margin-bottom:12px;">⚠ ${{esc(L(d20.domain_warning))}}</div>`;
    }} else if (wf.warning === "health") {{
      const d22 = DATA.domains.find(d => d.num === "22");
      if (d22 && d22.domain_warning) warnHtml = `<div class="warn-banner" style="margin-bottom:12px;">⚠ ${{esc(L(d22.domain_warning))}}</div>`;
    }}

    const varsHtml = (wf.vars || []).length ? `
      <div class="wf-vars-grid">
        ${{wf.vars.map(v => `
          <div class="form-field">
            <label>${{esc(v.label)}} <code class="inline">{{{{${{esc(v.key)}}}}}}</code></label>
            <input type="text" data-wf-var="${{esc(v.key)}}" value="${{esc(vals[v.key] || '')}}" placeholder="${{esc(v.def || '')}}">
          </div>`).join("")}}
      </div>` : "";

    $("wf-detail").innerHTML = `
      <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;flex-wrap:wrap;margin-bottom:8px;">
        <div>
          <h3 style="margin:0 0 4px;">${{esc(wf.title)}}</h3>
          <p style="margin:0;color:var(--text-muted);font-size:13px;">${{esc(wf.summary || '')}}</p>
        </div>
        <div style="display:flex;gap:6px;flex-wrap:wrap;">
          <button class="btn btn-sm btn-primary" id="wf-copy-chain">${{esc(t.wfCopyAll)}}</button>
          <button class="btn btn-sm" id="wf-share-chain">🔗 ${{esc(t.wfShare)}}</button>
          ${{wf.custom ? `<button class="btn btn-sm" id="wf-del-chain" style="color:var(--rose);">${{esc(t.wfDelete)}}</button>` : ''}}
        </div>
      </div>
      ${{warnHtml}}
      ${{varsHtml}}
      <div id="wf-steps-container"></div>
    `;
    renderWorkflowStepsOnly(wf);
  }}

  function saveCustomWorkflow() {{
    const name = $("wfm-name").value.trim();
    const cat = $("wfm-cat").value;
    const rawVars = $("wfm-vars").value.split(",").map(s => s.trim().replace(/[^a-zA-Z0-9_]/g, "")).filter(Boolean);
    const rawLines = $("wfm-steps").value.split(/\\r?\\n/).map(s => s.trim()).filter(Boolean);
    if (!name || !rawLines.length) {{ showToast("Title and at least 1 step are required"); return; }}
    const steps = rawLines.map((line, i) => {{
      const parts = line.split("|").map(s => s.trim());
      if (parts.length >= 3) {{
        return {{ title: parts[0], cmds: parts[1].split(/\\s+/).filter(Boolean), tpl: parts.slice(2).join(" | ") }};
      }}
      if (parts.length === 2) {{
        return {{ title: parts[0], cmds: [], tpl: parts[1] }};
      }}
      return {{ title: `Step ${{i + 1}}`, cmds: [], tpl: line }};
    }});
    const wf = {{
      id: "wf-custom-" + Date.now(),
      cat,
      custom: true,
      title: name,
      summary: "Custom local workflow chain",
      vars: rawVars.map(k => ({{ key: k, label: k, def: "" }})),
      steps
    }};
    state.customWorkflows.push(wf);
    store.set("uac_workflows", state.customWorkflows);
    state.wfCategory = "all";
    state.wfActiveId = wf.id;
    $("wfm-name").value = ""; $("wfm-vars").value = ""; $("wfm-steps").value = "";
    closeModal("wf-modal");
    renderStats();
    renderWorkflows();
    showToast(T().wfSaved);
  }}

  function handleHashRoute() {{
    const h = location.hash || "";
    if (h.startsWith("#cmd=")) {{
      const id = decodeURIComponent(h.slice(5));
      const found = allCommands().find(c => c.id === id || c.command.toLowerCase() === id.toLowerCase());
      if (found) {{
        switchView("catalog");
        openDetail(found.id);
      }}
    }} else if (h.startsWith("#build=")) {{
      const data = decodeBuildHash(h);
      if (data) {{
        const validIds = new Set(allCommands().map(c => c.id));
        state.builderIds = data.i.filter(id => validIds.has(id));
        if (data.s) $("pb-subject").value = data.s;
        if (data.t && ["midjourney", "sd", "llm", "suno", "video"].includes(data.t)) state.compilerTarget = data.t;
        store.set("uac_builder", state.builderIds);
        store.set("uac_target", state.compilerTarget);
        renderStats();
        switchView("builder");
      }}
    }} else if (h.startsWith("#wf=")) {{
      const data = decodeWorkflowHash(h);
      if (data) {{
        const wf = allWorkflows().find(w => w.id === data.w);
        if (wf) {{
          state.wfCategory = "all";
          state.wfActiveId = wf.id;
          if (data.v && typeof data.v === "object") state.wfVarValues[wf.id] = data.v;
          switchView("workflows");
        }}
      }}
    }} else if (h.startsWith("#pack=")) {{
      const pack = decodePackHash(h);
      if (pack) {{
        state.studioTab = "packs";
        switchView("studio");
        $("pk-paste").value = JSON.stringify(pack, null, 2);
        showToast("Team Pack loaded in Studio -> click Merge Pack to import!");
      }}
    }} else if (h === "#palette") {{
      openPalette();
    }} else if (h === "#install") {{
      openModal("install-modal");
    }}
  }}

  function renderStudioProfiles() {{
    const t = T();
    $("st-profiles-grid").innerHTML = BUILTIN_PROFILES.map(p => {{
      const pills = p.cmds.map(tok =>
        `<button class="synergy-chip" data-prof-cmd="${{esc(tok)}}" style="font-size:11.5px;padding:2px 8px;">${{esc(tok)}}</button>`
      ).join(" ");
      const rules = p.rules.map(r => `<li style="margin:2px 0;">${{esc(r)}}</li>`).join("");
      return `
        <div class="profile-card">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
            <h3>${{esc(p.title)}}</h3>
            <span class="tag">${{esc(p.tag)}}</span>
          </div>
          <div class="profile-meta">${{esc(p.role)}}</div>
          <ul style="margin:0;padding-left:18px;font-size:12px;color:var(--text-muted);">${{rules}}</ul>
          <div style="display:flex;gap:5px;flex-wrap:wrap;margin-top:4px;">${{pills}}</div>
          <div style="display:flex;gap:6px;flex-wrap:wrap;margin-top:auto;padding-top:8px;">
            <button class="btn btn-sm btn-primary" data-prof-load="${{esc(p.id)}}">${{esc(t.stLoadBuilder)}}</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="agents">AGENTS.md</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="claude">CLAUDE.md</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="gemini">GEMINI.md</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="windsurf">.windsurfrules</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="cursor">.cursorrules</button>
            <button class="btn btn-sm" data-prof-exp="${{esc(p.id)}}" data-fmt="copilot">Copilot</button>
          </div>
        </div>`;
    }}).join("");
  }}

  function renderLimitPills(elId, text) {{
    const est = estimateTokensAndLimits(text);
    const l = est.limits;
    $(elId).innerHTML = `
      <span class="limit-pill ok">~${{est.tokens}} tokens</span>
      <span class="limit-pill">${{est.chars}} chars · ${{est.words}}w</span>
      <span class="limit-pill ${{l.chatgpt.status}}">ChatGPT: ${{l.chatgpt.current}}/1500</span>
      <span class="limit-pill ${{l.suno.status}}">Suno: ${{l.suno.current}}/200</span>
      <span class="limit-pill ${{l.midjourney.status}}">MJ: ${{l.midjourney.current}}/60w</span>
    `;
  }}

  function renderDiffStudio() {{
    const a = $("diff-a").value;
    const b = $("diff-b").value;
    renderLimitPills("diff-limits-a", a);
    renderLimitPills("diff-limits-b", b);
    const estA = estimateTokensAndLimits(a);
    const estB = estimateTokensAndLimits(b);
    const tokDelta = estB.tokens - estA.tokens;
    const diff = computeWordDiff(a, b);
    $("diff-stats").textContent = `+${{diff.added}} added · -${{diff.removed}} removed · Δ ${{tokDelta >= 0 ? '+' : ''}}${{tokDelta}} tok`;
    if (!a.trim() && !b.trim()) {{
      $("diff-out").innerHTML = `<span style="color:var(--text-muted);">Enter or load prompts in Variant A and Variant B to inspect token limits and word-by-word differences.</span>`;
    }} else {{
      $("diff-out").innerHTML = diff.ops.map(op => {{
        if (op.type === "add") return `<span class="diff-add">${{esc(op.text)}}</span>`;
        if (op.type === "del") return `<span class="diff-del">${{esc(op.text)}}</span>`;
        return esc(op.text);
      }}).join("");
    }}
    const snaps = state.snapshots || [];
    $("diff-snaps").innerHTML = snaps.length ? snaps.map((s, idx) => `
      <div class="wf-step-card" style="padding:8px 10px;margin:0;display:flex;align-items:center;gap:8px;">
        <span style="font-size:12px;font-weight:700;">${{esc(s.label)}}</span>
        <button class="btn btn-sm" data-snap-a="${{idx}}">-> A</button>
        <button class="btn btn-sm" data-snap-b="${{idx}}">-> B</button>
        <button class="btn btn-sm btn-ghost" data-snap-del="${{idx}}">✕</button>
      </div>`).join("") : `<span style="font-size:12.5px;color:var(--text-muted);">No local snapshots yet. Click "Save Snapshot A" to store a baseline.</span>`;
  }}

  function renderTeamPacks() {{
    $("pk-summary").innerHTML = `
      <span class="limit-pill ok">${{state.customCommands.length}} Custom Commands</span>
      <span class="limit-pill ok">${{state.customWorkflows.length}} Custom Workflows</span>
      <span class="limit-pill ok">${{state.favorites.size}} Favorites</span>
      <span class="limit-pill ok">${{state.snapshots.length}} Snapshots</span>
      <span class="limit-pill ok">${{(state.workspaces || []).length}} Custom Workspaces</span>
    `;
  }}

  function renderOptimizer() {{
    const raw = $("opt-input").value;
    if (!raw.trim()) {{
      $("opt-out").value = "";
      $("opt-meta").innerHTML = `<span class="limit-pill">Paste any prompt or click a Sample button above</span>`;
      $("opt-upgrades").innerHTML = "";
      return;
    }}
    const res = analyzeAndOptimizePrompt(raw);
    $("opt-out").value = res.compiled;
    $("opt-meta").innerHTML = `
      <span class="limit-pill ok">Target: ${{esc(res.target.toUpperCase())}}</span>
      <span class="limit-pill">Before: ${{res.beforeScore}}/100 (${{res.beforeGrade}})</span>
      <span class="limit-pill ok">After: ${{res.afterScore}}/100 (${{res.afterGrade}})</span>
      <span class="limit-pill">Extracted: ${{res.extracted.length}}</span>
    `;
    $("opt-upgrades").innerHTML = res.merged.map(c =>
      `<span class="limit-pill ok">${{esc(c.command)}}</span>`
    ).join("");
  }}

  function renderStudio() {{
    document.querySelectorAll("#st-subtabs .compiler-tab").forEach(b => {{
      b.classList.toggle("active", b.dataset.sttab === state.studioTab);
    }});
    ["profiles", "optimizer", "diff", "packs"].forEach(k => {{
      $("st-pane-" + k).classList.toggle("hidden", k !== state.studioTab);
    }});
    if (state.studioTab === "profiles") renderStudioProfiles();
    if (state.studioTab === "optimizer") renderOptimizer();
    if (state.studioTab === "diff") renderDiffStudio();
    if (state.studioTab === "packs") renderTeamPacks();
  }}

  function applyTeamPackMerge(packObj) {{
    const res = validateAndMergePack(packObj, {{
      customWorkflows: state.customWorkflows,
      favorites: [...state.favorites],
      snapshots: state.snapshots,
      workspaces: state.workspaces
    }});
    if (!res.ok) {{
      $("pk-status").textContent = res.error;
      showToast(res.error);
      return;
    }}
    if (res.addedCommands.length) {{
      state.customCommands = state.customCommands.concat(res.addedCommands);
      store.set("uac_custom", state.customCommands);
    }}
    if (res.addedWorkflows.length) {{
      state.customWorkflows = state.customWorkflows.concat(res.addedWorkflows);
      store.set("uac_workflows", state.customWorkflows);
    }}
    if (res.addedFavorites.length) {{
      res.addedFavorites.forEach(id => state.favorites.add(id));
      store.set("uac_favs", [...state.favorites]);
    }}
    if (res.addedSnapshots.length) {{
      state.snapshots = state.snapshots.concat(res.addedSnapshots);
      store.set("uac_snapshots", state.snapshots);
    }}
    if (res.addedWorkspaces && res.addedWorkspaces.length) {{
      state.workspaces = (state.workspaces || []).concat(res.addedWorkspaces);
      store.set("uac_workspaces", state.workspaces);
    }}
    const msg = `+${{res.addedCommands.length}} cmds, +${{res.addedWorkflows.length}} workflows, +${{res.addedFavorites.length}} favs, +${{res.addedSnapshots.length}} snaps, +${{(res.addedWorkspaces || []).length}} ws (${{res.skipped}} skipped)`;
    $("pk-status").textContent = msg;
    refreshAll();
    showToast(T().pkMergeOk + " " + msg);
  }}

  function renderPlatforms() {{
    const t = T();
    $("platforms-table").innerHTML = `
      <thead><tr>
        <th>${{esc(t.thPlat)}}</th><th>${{esc(t.thCat)}}</th><th>${{esc(t.thSyntax)}}</th><th>${{esc(t.thNotes)}}</th>
      </tr></thead>
      <tbody>
        ${{DATA.platforms.map(p => `<tr>
          <td><strong>${{esc(p.name)}}</strong></td>
          <td><span class="badge b-neutral">${{esc(p.category)}}</span></td>
          <td><code class="inline">${{esc(p.native_syntax)}}</code></td>
          <td>${{esc(L(p.notes))}}</td>
        </tr>`).join("")}}
      </tbody>`;
  }}

  function renderChangelog() {{
    const t = T();
    $("changelog-table").innerHTML = `
      <thead><tr>
        <th>${{esc(t.thOrig)}}</th><th>${{esc(t.thUpd)}}</th><th>${{esc(t.thDom)}}</th><th>${{esc(t.thRule)}}</th><th>${{esc(t.thReason)}}</th>
      </tr></thead>
      <tbody>
        ${{DATA.changelog.map(ch => `<tr>
          <td><code class="inline">${{esc(ch.original)}}</code></td>
          <td><code class="inline" style="color:var(--emerald-text);">${{esc(ch.updated)}}</code></td>
          <td>${{esc(ch.domain)}}</td>
          <td><span class="badge b-neutral">${{esc(ch.rule)}}</span></td>
          <td>${{esc(L(ch.reason))}}</td>
        </tr>`).join("")}}
      </tbody>`;

    if (!state.userHistory.length) {{
      $("user-history-list").innerHTML = `<p style="color:var(--text-soft);">${{esc(t.clNoUser)}}</p>`;
    }} else {{
      $("user-history-list").innerHTML = `<ul style="font-size:13px;color:var(--text-muted);padding-left:18px;">` +
        state.userHistory.slice().reverse().map(h => `<li><strong>${{esc(h.date)}}</strong> - ${{esc(h.action)}} <code class="inline">${{esc(h.command)}}</code></li>`).join("") +
        `</ul>`;
    }}
  }}

  // Live Validator & Duplicate Detector (Part VI Rules)
  function openAudit() {{
    const cmds = allCommands();
    const seenCmd = new Map(), seenId = new Map();
    const dupCmds = [], dupIds = [], syntaxErrs = [];
    const byClass = {{}};
    cmds.forEach(c => {{
      byClass[c.compatibility_class] = (byClass[c.compatibility_class] || 0) + 1;
      if (seenCmd.has(c.command)) dupCmds.push(c.command);
      else seenCmd.set(c.command, c.id);
      if (seenId.has(c.id)) dupIds.push(c.id);
      else seenId.set(c.id, c.command);

      // Rules 1-4 strictly apply to descriptive Domains 01-29
      if (c.domain_id !== "30") {{
        if (!c.command.startsWith("/") || /[A-Z\\s]/.test(c.command) || /[^\\x00-\\x7F]/.test(c.command)) {{
          syntaxErrs.push(`${{c.id}}: ${{c.command}}`);
        }}
      }}
    }});

    const ok = !dupCmds.length && !dupIds.length && !syntaxErrs.length;
    const t = T();
    $("au-body").innerHTML = `
      <div class="warn-banner" style="background:${{ok ? 'var(--emerald-soft)' : 'var(--rose-soft)'}};border-color:${{ok ? 'var(--emerald)' : 'var(--rose)'}};color:${{ok ? 'var(--emerald-text)' : 'var(--rose-text)'}};">
        <strong>${{ok ? '✓ ' + esc(t.auditPass) : '⚠ ' + esc(t.auditFail)}}</strong>
      </div>
      <div class="spec-grid" style="margin-bottom:14px;">
        <div class="spec-item"><div class="spec-k">Total Records</div><div class="spec-v"><strong>${{cmds.length}}</strong> (${{DATA.commands.length}} core + ${{state.customCommands.length}} custom)</div></div>
        <div class="spec-item"><div class="spec-k">Exact Duplicates</div><div class="spec-v"><strong>${{dupCmds.length}}</strong> commands · <strong>${{dupIds.length}}</strong> IDs</div></div>
        <div class="spec-item"><div class="spec-k">Part VI Naming Violations (01–29)</div><div class="spec-v"><strong>${{syntaxErrs.length}}</strong></div></div>
        <div class="spec-item"><div class="spec-k">Catalog Version / Audited Date</div><div class="spec-v">v${{DATA.meta.version}} · ${{DATA.meta.verified_date}}</div></div>
      </div>
      <h4 style="margin:0 0 8px;font-size:13px;">Compatibility Class Distribution</h4>
      <div class="badges-row" style="gap:8px;margin-bottom:10px;">
        ${{Object.entries(byClass).map(([k, v]) => `${{classBadgeHtml(k)}} <strong style="font-size:12.5px;margin-right:8px;">${{v}}</strong>`).join("")}}
      </div>
      ${{!ok ? `<pre class="card-example">${{esc([...dupCmds, ...dupIds, ...syntaxErrs].join("\\n"))}}</pre>` : ''}}
    `;
    openModal("audit-modal");
  }}

  // Export engine (JSON, CSV, TXT, PDF)
  function downloadFile(filename, content, mime) {{
    const blob = new Blob([content], {{ type: mime }});
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url; a.download = filename;
    document.body.appendChild(a); a.click();
    document.body.removeChild(a);
    setTimeout(() => URL.revokeObjectURL(url), 1000);
  }}

  function runExport(fmt) {{
    const scope = document.querySelector('input[name="exp-scope"]:checked').value;
    const rows = scope === "all" ? allCommands() : getFiltered();
    const stamp = DATA.meta.verified_date;
    if (fmt === "pdf") {{
      closeModal("export-modal");
      setTimeout(() => window.print(), 150);
      return;
    }}
    if (fmt === "json") {{
      const payload = {{ version: DATA.meta.version, exported_at: new Date().toISOString(), language: state.lang, count: rows.length, commands: rows }};
      downloadFile(`universal-ai-commands-${{state.lang}}-${{stamp}}.json`, JSON.stringify(payload, null, 2), "application/json;charset=utf-8");
    }} else if (fmt === "csv") {{
      const headers = ["ID","Domain","Category","Subcategory","Command","Name","Description","Purpose","Example","Parameters","CompatibilityClass","Platforms","Synonyms","Difficulty","VerifiedDate"];
      const csvCell = v => '"' + String(v ?? "").replace(/"/g, '""') + '"';
      const lines = [headers.join(",")].concat(rows.map(c => [
        c.id, `${{c.domain_id}} ${{L(c.domain)}}`, L(c.category), L(c.subcategory),
        c.command, L(c.name), L(c.description), L(c.purpose), c.example,
        (c.parameters || []).join("; "), c.compatibility_class, (c.platforms || []).join("; "),
        (c.synonyms || []).join("; "), c.difficulty, c.verified_date
      ].map(csvCell).join(",")));
      downloadFile(`universal-ai-commands-${{state.lang}}-${{stamp}}.csv`, "\\uFEFF" + lines.join("\\n"), "text/csv;charset=utf-8");
    }} else if (fmt === "txt") {{
      const txt = rows.map(c => [
        `[${{c.id}}] ${{c.command}} - ${{L(c.name)}}`,
        `Domain: ${{c.domain_id}} ${{L(c.domain)}} > ${{L(c.category)}} > ${{L(c.subcategory)}}`,
        `Class: ${{c.compatibility_class}} | Platforms: ${{(c.platforms || []).join(", ")}}`,
        `Description: ${{L(c.description)}}`,
        `Example: ${{c.example}}`,
        `Parameters: ${{(c.parameters || []).join(" ") || "-"}} | Synonyms: ${{(c.synonyms || []).join(", ") || "-"}}`,
        "------------------------------------------------------------"
      ].join("\\n")).join("\\n");
      downloadFile(`universal-ai-commands-${{state.lang}}-${{stamp}}.txt`, txt, "text/plain;charset=utf-8");
    }}
    closeModal("export-modal");
    showToast("Export OK!");
  }}

  // Custom Command Creation with Part VI Rule Enforcement
  function saveCustomCommand() {{
    const cmdRaw = $("f-cmd").value.trim();
    const domNum = $("f-domain").value;
    const name = $("f-name").value.trim();
    const cls = $("f-class").value;
    const cat = $("f-cat").value.trim() || "Custom";
    const diff = $("f-diff").value;
    const desc = $("f-desc").value.trim();
    const purpose = $("f-purpose").value.trim() || desc;
    const example = $("f-example").value.trim();
    const params = $("f-params").value.split(",").map(s => s.trim()).filter(Boolean);
    const syns = $("f-syns").value.split(",").map(s => s.trim()).filter(Boolean);

    const errEl = $("f-cmd-err");
    errEl.textContent = "";

    if (!cmdRaw || !name || !desc || !example) {{
      errEl.textContent = "Completează câmpurile obligatorii (*).";
      return;
    }}
    if (domNum !== "30") {{
      if (!cmdRaw.startsWith("/")) {{ errEl.textContent = "Regula 1: Comanda trebuie să înceapă cu /"; return; }}
      if (/[A-Z]/.test(cmdRaw)) {{ errEl.textContent = "Regula 2: Doar litere mici."; return; }}
      if (/\\s/.test(cmdRaw)) {{ errEl.textContent = "Regula 3: Fără spații."; return; }}
      if (/[^\\x00-\\x7F]/.test(cmdRaw)) {{ errEl.textContent = "Regula 4: Fără diacritice."; return; }}
    }}
    if (allCommands().some(c => c.command.toLowerCase() === cmdRaw.toLowerCase())) {{
      errEl.textContent = "Regula 7: Această comandă există deja în catalog (fără duplicate).";
      return;
    }}

    const dom = DATA.domains.find(d => d.num === domNum);
    const seq = state.customCommands.length + 1;
    const locObj = txt => ({{ "ro": txt, "sr-Latn": txt, "sr-Cyrl": txt, "en": txt }});
    const entry = {{
      id: `USR-${{dom.code}}-${{String(seq).padStart(3, "0")}}`,
      domain_id: domNum, domain_code: dom.code, domain: dom.name, domain_group: dom.group,
      category_id: `${{domNum}}.99`, category: locObj(cat), subcategory: locObj("Custom"),
      specialization: locObj(name), command: cmdRaw, name: locObj(name),
      description: locObj(desc), purpose: locObj(purpose), example,
      parameters: params, compatibility_class: cls,
      compatibility_note: locObj("Custom command added locally by user."),
      platforms: dom.default_platforms || ["Universal"], synonyms: syns,
      restrictions: locObj("User-defined entry - review before production workflows."),
      difficulty: diff, verified: false, verified_date: new Date().toISOString().slice(0, 10)
    }};

    state.customCommands.push(entry);
    state.userHistory.push({{ date: new Date().toLocaleString(), action: "Added", command: cmdRaw }});
    store.set("uac_custom", state.customCommands);
    store.set("uac_history", state.userHistory);

    $("custom-cmd-form").reset();
    closeModal("add-modal");
    refreshAll();
    showToast(`Saved ${{cmdRaw}}!`);
  }}

  function openModal(id) {{ $(id).classList.add("open"); }}
  function closeModal(id) {{ $(id).classList.remove("open"); }}

  function switchView(v) {{
    state.view = v;
    document.querySelectorAll(".navtab").forEach(b => b.classList.toggle("active", b.dataset.view === v));
    ["catalog","builder","workflows","studio","platforms","changelog","standard"].forEach(k => {{
      $("view-" + k).classList.toggle("hidden", k !== v);
    }});
    if (v === "builder") renderBuilder();
    if (v === "workflows") renderWorkflows();
    if (v === "studio") renderStudio();
    if (v === "platforms") renderPlatforms();
    if (v === "changelog") renderChangelog();
  }}

  function refreshAll() {{
    applyStaticLang();
    renderStats();
    renderSidebar();
    renderFilterSelects();
    renderCatalog();
    updateCompareBar();
    if (state.view === "builder") renderBuilder();
    if (state.view === "workflows") renderWorkflows();
    if (state.view === "studio") renderStudio();
    if (state.view === "platforms") renderPlatforms();
    if (state.view === "changelog") renderChangelog();
  }}

  // Event Listeners
  document.querySelectorAll(".lang-btn").forEach(b => b.addEventListener("click", () => {{
    state.lang = b.dataset.lang;
    store.set("uac_lang", state.lang);
    state.subcategory = "all";
    refreshAll();
  }}));

  document.querySelectorAll(".navtab").forEach(b => b.addEventListener("click", () => switchView(b.dataset.view)));

  $("btn-theme").addEventListener("click", () => {{
    state.theme = state.theme === "light" ? "dark" : "light";
    applyTheme();
  }});

  $("domain-sidebar").addEventListener("click", e => {{
    const btn = e.target.closest(".dom-item");
    if (!btn) return;
    state.domain = btn.dataset.dom;
    state.category = "all"; state.subcategory = "all"; state.page = 1;
    renderSidebar(); renderFilterSelects(); renderCatalog();
  }});

  let searchDebounce = null;
  $("search-input").addEventListener("input", e => {{
    clearTimeout(searchDebounce);
    searchDebounce = setTimeout(() => {{
      state.search = e.target.value; state.page = 1; renderCatalog();
    }}, 90);
  }});
  $("search-clear").addEventListener("click", () => {{
    state.search = ""; $("search-input").value = ""; state.page = 1; renderCatalog();
  }});

  $("filter-category").addEventListener("change", e => {{ state.category = e.target.value; state.subcategory = "all"; state.page = 1; renderFilterSelects(); renderCatalog(); }});
  $("filter-subcategory").addEventListener("change", e => {{ state.subcategory = e.target.value; state.page = 1; renderCatalog(); }});
  $("filter-class").addEventListener("change", e => {{ state.compatClass = e.target.value; state.page = 1; renderCatalog(); }});
  $("filter-platform").addEventListener("change", e => {{ state.platform = e.target.value; state.page = 1; renderCatalog(); }});
  $("filter-difficulty").addEventListener("change", e => {{ state.difficulty = e.target.value; state.page = 1; renderCatalog(); }});

  $("btn-fav-only").addEventListener("click", () => {{ state.favOnly = !state.favOnly; state.page = 1; renderCatalog(); }});
  $("btn-reset-filters").addEventListener("click", () => {{
    state.domain = "all"; state.category = "all"; state.subcategory = "all";
    state.compatClass = "all"; state.platform = "all"; state.difficulty = "all";
    state.scopeChip = "all"; state.favOnly = false; state.search = ""; state.page = 1;
    $("search-input").value = "";
    renderSidebar(); renderFilterSelects(); renderCatalog();
  }});

  $("chip-all-types").addEventListener("click", () => {{ state.scopeChip = "all"; state.page = 1; renderCatalog(); }});
  $("chip-descriptive").addEventListener("click", () => {{ state.scopeChip = "descriptive"; state.page = 1; renderCatalog(); }});
  $("chip-platform").addEventListener("click", () => {{ state.scopeChip = "platform"; state.page = 1; renderCatalog(); }});
  $("chip-verified").addEventListener("click", () => {{ state.scopeChip = "verified"; state.page = 1; renderCatalog(); }});

  $("cards-grid").addEventListener("click", e => {{
    const synBtn = e.target.closest("[data-syn]");
    if (synBtn) {{
      state.search = synBtn.dataset.syn; $("search-input").value = state.search;
      state.domain = "all"; state.category = "all"; state.subcategory = "all"; state.page = 1;
      renderSidebar(); renderFilterSelects(); renderCatalog();
      return;
    }}
    const actEl = e.target.closest("[data-action]");
    const card = e.target.closest(".card");
    if (!actEl || !card) return;
    const id = card.dataset.id;
    const c = allCommands().find(x => x.id === id);
    if (!c) return;
    const act = actEl.dataset.action;
    if (act === "copy-cmd") copyText(c.command);
    else if (act === "copy-ex") copyText(c.example);
    else if (act === "details") openDetail(id);
    else if (act === "add-pb") addToBuilder(id);
    else if (act === "fav") {{
      if (state.favorites.has(id)) state.favorites.delete(id);
      else state.favorites.add(id);
      store.set("uac_favs", [...state.favorites]);
      renderStats(); renderCatalog();
    }} else if (act === "compare") {{
      const idx = state.compareIds.indexOf(id);
      if (idx >= 0) state.compareIds.splice(idx, 1);
      else {{
        if (state.compareIds.length >= 3) state.compareIds.shift();
        state.compareIds.push(id);
      }}
      updateCompareBar(); renderCatalog();
    }}
  }});

  $("pagination").addEventListener("click", e => {{
    const b = e.target.closest("[data-page]");
    if (!b || b.disabled) return;
    state.page = Number(b.dataset.page);
    renderCatalog();
    window.scrollTo({{ top: 0, behavior: "smooth" }});
  }});

  // Detail modal clickable synonym/param jump
  $("dm-body").addEventListener("click", e => {{
    const j = e.target.closest("[data-jump]");
    if (!j) return;
    const token = j.dataset.jump;
    const target = allCommands().find(x => x.command.toLowerCase() === token.toLowerCase());
    if (target) openDetail(target.id);
    else {{
      closeModal("detail-modal");
      state.search = token; $("search-input").value = token; state.domain = "all"; state.page = 1;
      renderSidebar(); renderFilterSelects(); renderCatalog();
    }}
  }});

  // Prompt builder interactions
  $("pb-add-selected").addEventListener("click", () => addToBuilder($("pb-quick-add").value));
  $("pb-clear-all").addEventListener("click", () => {{ state.builderIds = []; store.set("uac_builder", []); renderStats(); renderBuilder(); }});
  $("pb-tray").addEventListener("click", e => {{
    const rm = e.target.closest("[data-pb-rm]");
    if (!rm) return;
    state.builderIds = state.builderIds.filter(x => x !== rm.dataset.pbRm);
    store.set("uac_builder", state.builderIds);
    renderStats(); renderBuilder();
  }});
  $("pb-conflicts").addEventListener("click", e => {{
    const btn = e.target.closest("[data-pb-drop]");
    if (!btn) return;
    const dropId = btn.dataset.pbDrop;
    state.builderIds = state.builderIds.filter(x => x !== dropId);
    store.set("uac_builder", state.builderIds);
    renderStats(); renderBuilder();
  }});
  $("pb-synergies").addEventListener("click", e => {{
    const chip = e.target.closest("[data-pb-syn]");
    if (!chip) return;
    addToBuilder(chip.dataset.pbSyn);
  }});
  $("pb-compiler-tabs").addEventListener("click", e => {{
    const tab = e.target.closest("[data-target]");
    if (!tab) return;
    state.compilerTarget = tab.dataset.target;
    store.set("uac_target", state.compilerTarget);
    renderBuilder();
  }});
  $("pb-share").addEventListener("click", () => {{
    const hash = encodeBuildHash(state.builderIds, $("pb-subject").value.trim(), state.compilerTarget);
    const url = location.href.split("#")[0] + hash;
    try {{ history.replaceState(null, "", hash); }} catch(e) {{}}
    copyText(url);
    showToast(T().shareCopied);
  }});
  $("pb-open-aiconfig").addEventListener("click", () => openAiConfig("builder"));
  $("pb-subject").addEventListener("input", renderBuilder);
  $("pb-copy-compact").addEventListener("click", () => copyText($("pb-out-compact").value));
  $("pb-copy-expanded").addEventListener("click", () => copyText($("pb-out-expanded").value));
  $("pb-copy-compiled").addEventListener("click", () => copyText($("pb-out-compiled").value));
  $("pb-copy-curl").addEventListener("click", () => {{
    const provider = $("pb-curl-provider").value;
    const lang = $("pb-code-lang").value;
    const compiledText = $("pb-out-compiled").value || $("pb-subject").value;
    const codeStr = generateApiSnippet(provider, lang, compiledText, "Follow every Universal AI Command directive strictly without inventing facts.");
    copyText(codeStr);
    showToast(`Copied ${{provider.toUpperCase()}} (${{lang.toUpperCase()}})!`);
  }});

  // v1.7 Print / PDF Cheatsheet & Prompt History Snapshots
  $("btn-print-sheet").addEventListener("click", () => {{
    if (state.view !== "catalog") switchView("catalog");
    setTimeout(() => window.print(), 120);
  }});

  // v2.0 Role Quick-Start, Live {{vars}} & 5-Target Matrix listeners
  $("qs-bar").addEventListener("click", e => {{
    const btn = e.target.closest("[data-qs-role]");
    if (!btn) return;
    const preset = ROLE_QUICKSTARTS[btn.dataset.qsRole];
    if (!preset) return;
    const byCmdMap = new Map(allCommands().map(c => [c.command.toLowerCase(), c.id]));
    state.builderIds = preset.cmds.map(t => byCmdMap.get(t.toLowerCase())).filter(Boolean);
    state.compilerTarget = preset.target;
    state.pbVarValues = Object.assign({{}}, preset.defaults || {{}});
    $("pb-subject").value = preset.subject;
    store.set("uac_builder", state.builderIds);
    store.set("uac_target", state.compilerTarget);
    renderStats();
    switchView("builder");
    showToast(`Loaded ${{btn.textContent.trim()}} Quick-Start in Builder!`);
  }});
  $("pb-vars-box").addEventListener("input", e => {{
    const inp = e.target.closest("[data-pb-var]");
    if (!inp) return;
    state.pbVarValues[inp.dataset.pbVar] = inp.value;
    renderBuilder();
  }});
  $("pb-matrix-toggle").addEventListener("click", () => {{
    state.pbShowMatrix = !state.pbShowMatrix;
    renderBuilder();
  }});
  $("pb-matrix-grid").addEventListener("click", e => {{
    const btn = e.target.closest("[data-matrix-copy]");
    if (!btn) return;
    const ta = $("pb-matrix-grid").querySelector(`[data-matrix-out="${{btn.dataset.matrixCopy}}"]`);
    if (ta) copyText(ta.value);
  }});
  $("pb-save-hist").addEventListener("click", () => {{
    const subj = $("pb-subject").value.trim();
    const compiled = $("pb-out-compiled").value;
    const cmds = allCommands();
    const selected = state.builderIds.map(id => cmds.find(c => c.id === id)).filter(Boolean);
    const lint = lintPrompt(subj, selected, state.compilerTarget);
    const entry = {{
      ts: new Date().toISOString().slice(0, 16).replace("T", " "),
      subject: subj,
      target: state.compilerTarget,
      builderIds: [...state.builderIds],
      score: lint.score,
      compiled
    }};
    state.promptHistory = [entry, ...(state.promptHistory || [])].slice(0, 30);
    store.set("uac_prompt_hist", state.promptHistory);
    renderPromptHistory();
    showToast("Prompt snapshot saved locally!");
  }});
  $("pb-clear-hist").addEventListener("click", () => {{
    if (!(state.promptHistory || []).length) return;
    state.promptHistory = [];
    store.set("uac_prompt_hist", []);
    renderPromptHistory();
    showToast("Prompt history cleared.");
  }});
  $("pb-history-list").addEventListener("click", e => {{
    const rBtn = e.target.closest("[data-hist-restore]");
    if (rBtn) {{
      const item = (state.promptHistory || [])[Number(rBtn.dataset.histRestore)];
      if (!item) return;
      state.builderIds = [...(item.builderIds || [])];
      state.compilerTarget = item.target || "llm";
      $("pb-subject").value = item.subject || "";
      store.set("uac_builder", state.builderIds);
      store.set("uac_target", state.compilerTarget);
      renderBuilder();
      renderStats();
      showToast("Snapshot restored!");
      return;
    }}
    const cBtn = e.target.closest("[data-hist-copy]");
    if (cBtn) {{
      const item = (state.promptHistory || [])[Number(cBtn.dataset.histCopy)];
      if (item && item.compiled) copyText(item.compiled);
      return;
    }}
    const dBtn = e.target.closest("[data-hist-del]");
    if (dBtn) {{
      const idx = Number(dBtn.dataset.histDel);
      state.promptHistory = (state.promptHistory || []).filter((_, i) => i !== idx);
      store.set("uac_prompt_hist", state.promptHistory);
      renderPromptHistory();
    }}
  }});

  // v1.6 Prompt Optimizer & Keyboard Shortcuts listeners
  $("btn-keys").addEventListener("click", () => openModal("keys-modal"));
  $("opt-input").addEventListener("input", renderOptimizer);
  $("opt-copy").addEventListener("click", () => copyText($("opt-out").value));
  $("opt-to-builder").addEventListener("click", () => {{
    const raw = $("opt-input").value.trim();
    if (!raw) {{ showToast("Enter a prompt first"); return; }}
    const res = analyzeAndOptimizePrompt(raw);
    state.builderIds = res.merged.map(c => c.id);
    state.compilerTarget = res.target;
    $("pb-subject").value = res.cleanedSubject;
    store.set("uac_builder", state.builderIds);
    store.set("uac_target", state.compilerTarget);
    renderStats();
    switchView("builder");
    showToast(`Upgraded (${{res.beforeScore}} -> ${{res.afterScore}}/100) & loaded in Builder!`);
  }});
  $("st-pane-optimizer").addEventListener("click", e => {{
    const btn = e.target.closest("[data-opt-sample]");
    if (!btn) return;
    const samples = {{
      dev: "Fix my Node.js Express authentication middleware bug where concurrent requests fail with 401 on refresh token rotation",
      mj: "A cyberpunk noodle stall in Osaka during midnight rain --ar 16:9 with neon reflections on puddles",
      suno: "Warm 108 BPM analog synthwave song about driving along the Adriatic coast at night [Verse] [Chorus]"
    }};
    $("opt-input").value = samples[btn.dataset.optSample] || "";
    renderOptimizer();
  }});
  $("pb-cap-a").addEventListener("click", () => {{
    $("diff-a").value = $("pb-out-compiled").value;
    state.studioTab = "diff";
    switchView("studio");
    showToast("Captured into Diff Slot A!");
  }});
  $("pb-cap-b").addEventListener("click", () => {{
    $("diff-b").value = $("pb-out-compiled").value;
    state.studioTab = "diff";
    switchView("studio");
    showToast("Captured into Diff Slot B!");
  }});

  // v1.4 Studio interactions (Profiles, Diff A/B, Team Packs)
  $("st-subtabs").addEventListener("click", e => {{
    const tab = e.target.closest("[data-sttab]");
    if (!tab) return;
    state.studioTab = tab.dataset.sttab;
    renderStudio();
  }});
  $("st-profiles-grid").addEventListener("click", e => {{
    const cmdPill = e.target.closest("[data-prof-cmd]");
    if (cmdPill) {{
      const found = allCommands().find(c => c.command.toLowerCase() === cmdPill.dataset.profCmd.toLowerCase());
      if (found) openDetail(found.id);
      return;
    }}
    const loadBtn = e.target.closest("[data-prof-load]");
    if (loadBtn) {{
      const prof = BUILTIN_PROFILES.find(p => p.id === loadBtn.dataset.profLoad);
      if (!prof) return;
      const byCmd = new Map(allCommands().map(c => [c.command.toLowerCase(), c.id]));
      state.builderIds = prof.cmds.map(tok => byCmd.get(tok.toLowerCase())).filter(Boolean);
      state.activeProfileId = prof.id;
      store.set("uac_builder", state.builderIds);
      renderStats();
      switchView("builder");
      showToast(`Loaded ${{prof.title}} into Builder!`);
      return;
    }}
    const expBtn = e.target.closest("[data-prof-exp]");
    if (expBtn) {{
      const prof = BUILTIN_PROFILES.find(p => p.id === expBtn.dataset.profExp);
      if (!prof) return;
      const byCmd = new Map(allCommands().map(c => [c.command.toLowerCase(), c.id]));
      state.builderIds = prof.cmds.map(tok => byCmd.get(tok.toLowerCase())).filter(Boolean);
      store.set("uac_builder", state.builderIds);
      renderStats();
      openAiConfig("builder", expBtn.dataset.fmt, prof.id);
    }}
  }});
  $("diff-a").addEventListener("input", renderDiffStudio);
  $("diff-b").addEventListener("input", renderDiffStudio);
  $("diff-load-builder-a").addEventListener("click", () => {{
    renderBuilder();
    $("diff-a").value = $("pb-out-compiled").value;
    renderDiffStudio();
  }});
  $("diff-load-builder-b").addEventListener("click", () => {{
    renderBuilder();
    $("diff-b").value = $("pb-out-compiled").value;
    renderDiffStudio();
  }});
  $("diff-swap").addEventListener("click", () => {{
    const tmp = $("diff-a").value;
    $("diff-a").value = $("diff-b").value;
    $("diff-b").value = tmp;
    renderDiffStudio();
  }});
  $("diff-clear").addEventListener("click", () => {{
    $("diff-a").value = "";
    $("diff-b").value = "";
    renderDiffStudio();
  }});
  $("diff-save-snap").addEventListener("click", () => {{
    const txt = $("diff-a").value.trim();
    if (!txt) {{ showToast("Variant A is empty"); return; }}
    const snap = {{ id: "snap-" + Date.now(), label: `Snap #${{state.snapshots.length + 1}} (${{estimateTokensAndLimits(txt).tokens}}t)`, text: txt }};
    state.snapshots.push(snap);
    store.set("uac_snapshots", state.snapshots);
    renderDiffStudio();
    showToast("Snapshot saved locally!");
  }});
  $("diff-snaps").addEventListener("click", e => {{
    const toA = e.target.closest("[data-snap-a]");
    if (toA) {{ const s = state.snapshots[Number(toA.dataset.snapA)]; if (s) {{ $("diff-a").value = s.text; renderDiffStudio(); }} return; }}
    const toB = e.target.closest("[data-snap-b]");
    if (toB) {{ const s = state.snapshots[Number(toB.dataset.snapB)]; if (s) {{ $("diff-b").value = s.text; renderDiffStudio(); }} return; }}
    const del = e.target.closest("[data-snap-del]");
    if (del) {{ state.snapshots.splice(Number(del.dataset.snapDel), 1); store.set("uac_snapshots", state.snapshots); renderDiffStudio(); }}
  }});
  $("pk-download").addEventListener("click", () => {{
    const pack = buildTeamPack(state.customCommands, state.customWorkflows, [...state.favorites], state.snapshots, state.workspaces);
    downloadFile("universal-ai-commands-pack.uac.json", JSON.stringify(pack, null, 2), "application/json;charset=utf-8");
    showToast("Downloaded .uac.json!");
  }});
  $("pk-copy-json").addEventListener("click", () => {{
    const pack = buildTeamPack(state.customCommands, state.customWorkflows, [...state.favorites], state.snapshots, state.workspaces);
    copyText(JSON.stringify(pack, null, 2));
  }});
  $("pk-share-hash").addEventListener("click", () => {{
    const pack = buildTeamPack(state.customCommands, state.customWorkflows, [...state.favorites], state.snapshots, state.workspaces);
    const hash = encodePackHash(pack);
    if (hash.length > 7500) {{ showToast(T().pkPackTooLarge); return; }}
    const url = location.href.split("#")[0] + hash;
    copyText(url);
    showToast(T().shareCopied);
  }});

  // v1.5 Project Workspaces & Linter 1-Click Fix interactions
  $("ws-select").addEventListener("change", () => {{
    const id = $("ws-select").value;
    const allWs = BUILTIN_WORKSPACES.concat(state.workspaces || []);
    const ws = allWs.find(w => w.id === id);
    if (!ws) return;
    state.activeWorkspaceId = ws.id;
    store.set("uac_active_ws", ws.id);
    const byCmd = new Map(allCommands().map(c => [c.command.toLowerCase(), c.id]));
    state.builderIds = (ws.builderIds && ws.builderIds.length)
      ? ws.builderIds.slice()
      : (ws.cmds || []).map(tok => byCmd.get(tok.toLowerCase())).filter(Boolean);
    state.compilerTarget = ws.target || "llm";
    $("pb-subject").value = ws.subject || "";
    store.set("uac_builder", state.builderIds);
    store.set("uac_target", state.compilerTarget);
    renderStats();
    renderBuilder();
    showToast(`Workspace: ${{ws.name}}`);
  }});
  $("ws-save").addEventListener("click", () => {{
    const name = $("ws-name").value.trim();
    if (!name) {{ showToast("Enter a workspace name"); return; }}
    const ws = {{
      id: "ws-custom-" + Date.now(),
      name,
      custom: true,
      target: state.compilerTarget,
      subject: $("pb-subject").value,
      builderIds: state.builderIds.slice()
    }};
    state.workspaces = (state.workspaces || []).concat(ws);
    state.activeWorkspaceId = ws.id;
    store.set("uac_workspaces", state.workspaces);
    store.set("uac_active_ws", ws.id);
    $("ws-name").value = "";
    renderBuilder();
    showToast(`Saved workspace "${{name}}"!`);
  }});
  $("ws-delete").addEventListener("click", () => {{
    const id = state.activeWorkspaceId;
    if (!id || !id.startsWith("ws-custom-")) return;
    state.workspaces = (state.workspaces || []).filter(w => w.id !== id);
    state.activeWorkspaceId = "ws-default";
    store.set("uac_workspaces", state.workspaces);
    store.set("uac_active_ws", "ws-default");
    renderBuilder();
    showToast("Workspace deleted");
  }});
  $("pb-linter").addEventListener("click", e => {{
    const btn = e.target.closest("[data-linter-fix]");
    if (!btn) return;
    const tok = btn.dataset.linterFix.toLowerCase();
    const found = allCommands().find(c => c.command.toLowerCase() === tok);
    if (!found) return;
    if (!state.builderIds.includes(found.id)) {{
      state.builderIds.push(found.id);
      store.set("uac_builder", state.builderIds);
      renderStats();
      renderBuilder();
      showToast(`Added ${{found.command}}`);
    }}
  }});
  $("pk-file").addEventListener("change", e => {{
    const f = e.target.files && e.target.files[0];
    if (!f) return;
    const reader = new FileReader();
    reader.onload = () => {{ $("pk-paste").value = String(reader.result || ""); }};
    reader.readAsText(f);
  }});
  $("pk-merge-btn").addEventListener("click", () => {{
    const raw = $("pk-paste").value.trim();
    if (!raw) {{ showToast("Paste or choose a .uac.json file first"); return; }}
    try {{
      applyTeamPackMerge(JSON.parse(raw));
    }} catch (err) {{
      $("pk-status").textContent = "Invalid JSON: " + err.message;
      showToast("Invalid JSON");
    }}
  }});

  // Executable AI Config Exporter
  $("btn-aiconfig").addEventListener("click", () => openAiConfig());
  $("ac-source").addEventListener("change", renderAiConfig);
  $("ac-format").addEventListener("change", renderAiConfig);
  $("ac-copy").addEventListener("click", () => copyText($("ac-preview").value));
  $("ac-download").addEventListener("click", () => {{
    const fmt = $("ac-format").value;
    const names = {{
      claude: "CLAUDE.md",
      agents: "AGENTS.md",
      cursor: ".cursorrules",
      copilot: "copilot-instructions.md",
      chatgpt: "chatgpt-custom-instructions.txt",
      api: "system-prompt-commands.json"
    }};
    const mimes = {{
      claude: "text/markdown",
      agents: "text/markdown",
      cursor: "text/plain",
      copilot: "text/markdown",
      chatgpt: "text/plain",
      api: "application/json"
    }};
    downloadFile(names[fmt] || "ai-config.txt", $("ac-preview").value, mimes[fmt] || "text/plain");
  }});

  // Command Palette (Ctrl+K / Cmd+K)
  $("btn-palette").addEventListener("click", openPalette);

  // Workflow Chains interactions (v1.3)
  $("btn-new-wf").addEventListener("click", () => openModal("wf-modal"));
  $("wfm-save").addEventListener("click", saveCustomWorkflow);
  $("wf-cat-tabs").addEventListener("click", e => {{
    const tab = e.target.closest("[data-wfcat]");
    if (!tab) return;
    state.wfCategory = tab.dataset.wfcat;
    renderWorkflows();
  }});
  $("wf-list").addEventListener("click", e => {{
    const item = e.target.closest("[data-wf-id]");
    if (!item) return;
    state.wfActiveId = item.dataset.wfId;
    renderWorkflows();
  }});
  $("wf-detail").addEventListener("input", e => {{
    const inp = e.target.closest("[data-wf-var]");
    if (!inp) return;
    const wf = allWorkflows().find(w => w.id === state.wfActiveId);
    if (!wf) return;
    if (!state.wfVarValues[wf.id]) state.wfVarValues[wf.id] = getWorkflowVars(wf);
    state.wfVarValues[wf.id][inp.dataset.wfVar] = inp.value;
    renderWorkflowStepsOnly(wf);
  }});
  $("wf-detail").addEventListener("click", e => {{
    const wf = allWorkflows().find(w => w.id === state.wfActiveId);
    if (!wf) return;
    const vals = getWorkflowVars(wf);
    if (e.target.closest("#wf-copy-chain")) {{
      const md = `# ${{wf.title}}\\n\\n` + wf.steps.map((st, i) => `## Step ${{i + 1}}: ${{st.title}}\\n\\n${{formatWorkflowStep(st, vals)}}`).join("\\n\\n---\\n\\n");
      copyText(md);
      return;
    }}
    if (e.target.closest("#wf-share-chain")) {{
      const hash = encodeWorkflowHash(wf.id, vals);
      const url = location.href.split("#")[0] + hash;
      try {{ history.replaceState(null, "", hash); }} catch(err) {{}}
      copyText(url);
      showToast(T().shareCopied);
      return;
    }}
    if (e.target.closest("#wf-del-chain")) {{
      state.customWorkflows = state.customWorkflows.filter(w => w.id !== wf.id);
      store.set("uac_workflows", state.customWorkflows);
      state.wfActiveId = BUILTIN_WORKFLOWS[0].id;
      renderStats();
      renderWorkflows();
      return;
    }}
    const cpBtn = e.target.closest("[data-wf-copy]");
    if (cpBtn) {{
      const st = wf.steps[Number(cpBtn.dataset.wfCopy)];
      if (st) copyText(formatWorkflowStep(st, vals));
      return;
    }}
    const sendBtn = e.target.closest("[data-wf-send]");
    if (sendBtn) {{
      const st = wf.steps[Number(sendBtn.dataset.wfSend)];
      if (!st) return;
      const byCmd = new Map(allCommands().map(c => [c.command.toLowerCase(), c.id]));
      const ids = (st.cmds || []).map(tok => byCmd.get(tok.toLowerCase())).filter(Boolean);
      state.builderIds = ids;
      store.set("uac_builder", state.builderIds);
      $("pb-subject").value = interpolateTemplate(st.tpl, vals);
      renderStats();
      switchView("builder");
      return;
    }}
    const cmdPill = e.target.closest("[data-wf-cmd]");
    if (cmdPill) {{
      const tok = cmdPill.dataset.wfCmd.toLowerCase();
      const found = allCommands().find(c => c.command.toLowerCase() === tok);
      if (found) openDetail(found.id);
    }}
  }});
  $("palette-input").addEventListener("input", () => {{ state.paletteIndex = 0; renderPalette(); }});
  $("palette-input").addEventListener("keydown", e => {{
    if (e.key === "ArrowDown") {{
      e.preventDefault();
      if (state.paletteResults.length) {{ state.paletteIndex = (state.paletteIndex + 1) % state.paletteResults.length; renderPalette(); }}
    }} else if (e.key === "ArrowUp") {{
      e.preventDefault();
      if (state.paletteResults.length) {{ state.paletteIndex = (state.paletteIndex - 1 + state.paletteResults.length) % state.paletteResults.length; renderPalette(); }}
    }} else if (e.key === "Enter") {{
      e.preventDefault();
      const item = state.paletteResults[state.paletteIndex];
      if (!item) return;
      if (e.shiftKey) {{ addToBuilder(item.id); closeModal("palette-modal"); }}
      else {{ copyText(item.command); closeModal("palette-modal"); }}
    }}
  }});
  $("palette-list").addEventListener("click", e => {{
    const cp = e.target.closest("[data-pal-copy]");
    if (cp) {{
      const hit = allCommands().find(x => x.id === cp.dataset.palCopy);
      if (hit) copyText(hit.command);
      closeModal("palette-modal");
      return;
    }}
    const ad = e.target.closest("[data-pal-add]");
    if (ad) {{
      addToBuilder(ad.dataset.palAdd);
      closeModal("palette-modal");
      return;
    }}
    const row = e.target.closest("[data-pal-idx]");
    if (row) {{
      const item = state.paletteResults[Number(row.dataset.palIdx)];
      if (item) {{ closeModal("palette-modal"); openDetail(item.id); }}
    }}
  }});

  // Compare bar
  $("btn-open-compare").addEventListener("click", openCompare);
  $("btn-clear-compare").addEventListener("click", () => {{ state.compareIds = []; updateCompareBar(); renderCatalog(); }});

  // Modals & Buttons
  $("btn-install-free").addEventListener("click", () => openModal("install-modal"));
  $("bm-drag-link").addEventListener("click", e => {{
    e.preventDefault();
    showToast("Drag this button onto your Bookmarks Bar (or click Copy Bookmarklet URL)!");
  }});
  $("im-copy-bm").addEventListener("click", () => copyText(DATA.meta.bookmarklet_href || $("bm-drag-link").getAttribute("href") || "", "Bookmarklet URL copied!"));
  $("im-copy-us").addEventListener("click", () => copyText("https://tekideki.github.io/Universal-AI-Commands/userscript/universal-ai-commands.user.js", "Userscript URL copied!"));
  $("btn-add-cmd").addEventListener("click", () => openModal("add-modal"));
  $("am-save").addEventListener("click", saveCustomCommand);
  $("btn-audit").addEventListener("click", openAudit);
  $("btn-export-menu").addEventListener("click", () => openModal("export-modal"));
  document.querySelectorAll("[data-exp]").forEach(b => b.addEventListener("click", () => runExport(b.dataset.exp)));

  $("import-json-input").addEventListener("change", e => {{
    const file = e.target.files[0];
    if (!file) return;
    const reader = new FileReader();
    reader.onload = () => {{
      try {{
        const parsed = JSON.parse(reader.result);
        const list = Array.isArray(parsed) ? parsed : (parsed.commands || []);
        const existing = new Set(allCommands().map(c => c.command.toLowerCase()));
        let added = 0;
        list.forEach(item => {{
          if (item && item.command && !existing.has(item.command.toLowerCase())) {{
            state.customCommands.push(item);
            existing.add(item.command.toLowerCase());
            added++;
          }}
        }});
        store.set("uac_custom", state.customCommands);
        closeModal("export-modal");
        refreshAll();
        showToast(`Imported ${{added}} new commands!`);
      }} catch (err) {{ showToast("Invalid JSON file"); }}
    }};
    reader.readAsText(file);
  }});

  $("btn-reset-storage").addEventListener("click", () => {{
    state.favorites = new Set(); state.customCommands = []; state.userHistory = []; state.builderIds = [];
    ["uac_favs","uac_custom","uac_history","uac_builder"].forEach(k => store.remove(k));
    closeModal("export-modal");
    refreshAll();
    showToast("Reset complete!");
  }});

  document.addEventListener("click", e => {{
    const closeBtn = e.target.closest("[data-close]");
    if (closeBtn) closeModal(closeBtn.dataset.close);
    if (e.target.classList.contains("modal-backdrop")) e.target.classList.remove("open");
  }});

  // Keyboard shortcuts: Ctrl+K / Cmd+K opens palette, / focuses search, Esc closes modals
  document.addEventListener("keydown", e => {{
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {{
      e.preventDefault();
      openPalette();
      return;
    }}
    if (e.key === "Escape") document.querySelectorAll(".modal-backdrop.open").forEach(m => m.classList.remove("open"));
    if (e.key === "?" && !["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)) {{
      e.preventDefault();
      openModal("keys-modal");
      return;
    }}
    if (e.key === "/" && !["INPUT","TEXTAREA","SELECT"].includes(document.activeElement.tagName)) {{
      e.preventDefault();
      if (state.view !== "catalog") switchView("catalog");
      $("search-input").focus();
    }}
  }});

  window.addEventListener("hashchange", handleHashRoute);

  // Init
  applyTheme();
  refreshAll();
  handleHashRoute();
  if ("serviceWorker" in navigator && (location.protocol === "https:" || location.hostname === "localhost" || location.hostname === "127.0.0.1")) {{
    navigator.serviceWorker.register("./sw.js").catch(() => {{}});
  }}
}})();
</script>
</body>
</html>
'''
