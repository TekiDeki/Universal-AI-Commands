# Zero-Cost Browser Install ($0): Userscript & Bookmarklet

Use **Universal AI Commands (1,060 commands + 102 native flags)** directly inside ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, and Microsoft Copilot without paying any extension store fees or installing anything from Chrome Web Store.

---

## Option A: 1-Click Userscript (Full 1,060 Commands, Offline Cache)

Works in **Chrome, Edge, Brave, Firefox, Opera, and Safari** via any free open-source userscript manager ([Violentmonkey](https://violentmonkey.github.io/), [Tampermonkey](https://www.tampermonkey.net/), or [Userscripts for Safari](https://github.com/quoid/userscripts)).

1. Install **Violentmonkey** (open-source, free) or **Tampermonkey**.
2. Open the direct install link:  
   **`https://tekideki.github.io/Universal-AI-Commands/userscript/universal-ai-commands.user.js`**
3. Click **Install**.
4. Open ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, or Copilot and press **`Alt+K`**.

### Highlights
- Fetches `extension/commands-mini.json` once via `GM_xmlhttpRequest` (bypasses page CSP/CORS) and caches it locally for 7 days -> **instant offline search**.
- Shadow DOM overlay (zero CSS conflicts), keyboard navigation (`Up`/`Down`/`Enter` to insert, `Shift+Enter` to copy, `Esc` to close), and quick filters (`All`, `Native Flags D30`, `Universal 01-29`).
- Ready to publish directly to **[GreasyFork](https://greasyfork.org/)** (100% free) with zero modifications.

---

## Option B: Zero-Extension Bookmarklet (Drag & Drop, Any Browser)

Works in **every desktop browser** with **zero extensions installed** and **zero external requests** (CSP-safe even on strict AI chat apps):

1. Open **`https://tekideki.github.io/Universal-AI-Commands/`** and click **`Install ($0)`** in the top bar.
2. Drag **`UAC Quick Palette`** onto your browser's Bookmarks Bar (or copy the `javascript:` URL from `userscript/bookmarklet.txt`).
3. Click the bookmark on any AI chat page to open the instant 42-command quick palette, or click **Open All 1,060 Commands** to launch the full Studio palette in a floating window.
