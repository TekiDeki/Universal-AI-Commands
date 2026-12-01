# Universal AI Commands - Offline Browser Extension (Manifest V3)

100% offline Firefox (AMO), Microsoft Edge, Chrome, and Brave (MV3) companion extension for **Universal AI Commands v2.0.0**.

## Features
- Search all **1,060 commands** (including **102 verified native flags** in Domain 30) offline with fuzzy typo-tolerant matching.
- Press **`Alt+K`** directly inside **ChatGPT**, **Claude**, **Gemini**, **Perplexity**, **Suno**, **Midjourney**, **DeepSeek**, **Grok**, or **Microsoft Copilot** to open the floating Shadow-DOM command picker and insert commands straight into the active chat box.
- Zero external network requests, zero analytics, zero `innerHTML`, zero `eval`, zero API keys stored. See [PRIVACY.md](../PRIVACY.md).

## Free Store Packages ($0)
Build both ready-to-upload store packages and official store graphics (`300x300`, `440x280`, `1280x800`) locally with:

```bash
python3 scripts/build_store_assets.py
```

- **Firefox Add-ons (AMO - $0)**: uses `manifest.firefox.json` (includes `browser_specific_settings.gecko` and `data_collection_permissions: { required: ["none"] }`).
- **Microsoft Edge Add-ons ($0)**: uses `manifest.json` (clean Chromium MV3).

## Install Locally (Load Unpacked)
1. Open Chrome / Edge / Brave -> `chrome://extensions` (or `edge://extensions`) and enable **Developer mode**.
2. Click **Load unpacked** and select the `extension/` folder.
3. For Firefox temporary testing: open `about:debugging#/runtime/this-firefox` -> **Load Temporary Add-on** -> select `extension/manifest.firefox.json`.
4. Open ChatGPT, Claude, or Gemini and press **`Alt+K`** (or click the `/AI` toolbar icon).
