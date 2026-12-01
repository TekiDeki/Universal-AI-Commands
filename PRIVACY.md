# Privacy Policy - Universal AI Commands

**Effective date:** December 1, 2026  
**Applies to:** Universal AI Commands Web App, Offline Browser Extension (Firefox & Edge/Chromium MV3), Userscript, Bookmarklet, CLI, and MCP Server.

## Summary

**Universal AI Commands collects, transmits, sells, or shares zero personal data.** All 1,060 commands and 102 native platform flags are bundled locally inside the extension (`commands-mini.json`) and inside the standalone web application.

## Information We Do Not Collect

- No personal identifiers, names, emails, IP addresses, or browser fingerprints.
- No telemetry, analytics, crash reporting, advertising trackers, or third-party scripts.
- No chat prompts, conversation history, API keys, or page contents are read, stored remotely, or transmitted.

## Browser Extension Permissions Explained

- `activeTab`: Used strictly when you click the toolbar icon or press `Alt+K` on a supported AI chat page to insert your selected command into the active text input.
- `clipboardWrite`: Used strictly when you click **Copy** (or as a fallback when no editable input is focused) so you can paste the selected command.
- **Host matches (`content_scripts`)**: Scoped exclusively to supported AI web apps (ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, Microsoft Copilot) so the local `Alt+K` command picker can open on demand. No external network requests are made.

## Open Source & Contact

Full auditable source code (Apache-2.0): https://github.com/TekiDeki/Universal-AI-Commands  
Contact: `tekideki.pro@gmail.com`
