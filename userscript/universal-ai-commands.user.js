// ==UserScript==
// @name         Universal AI Commands - Offline Alt+K Palette
// @namespace    https://tekideki.github.io/Universal-AI-Commands/
// @version      2.0.0
// @description  1,060 standardized AI commands & 102 verified native flags (Alt+K palette) inside ChatGPT, Claude, Gemini, Perplexity, Suno, Midjourney, DeepSeek, Grok, and Copilot. 100% free, zero tracking.
// @author       TekiDeki
// @license      MIT
// @homepageURL  https://tekideki.github.io/Universal-AI-Commands/
// @supportURL   https://github.com/TekiDeki/Universal-AI-Commands/issues
// @downloadURL  https://tekideki.github.io/Universal-AI-Commands/userscript/universal-ai-commands.user.js
// @updateURL    https://tekideki.github.io/Universal-AI-Commands/userscript/universal-ai-commands.user.js
// @match        https://chatgpt.com/*
// @match        https://chat.openai.com/*
// @match        https://claude.ai/*
// @match        https://gemini.google.com/*
// @match        https://www.perplexity.ai/*
// @match        https://perplexity.ai/*
// @match        https://suno.com/*
// @match        https://www.midjourney.com/*
// @match        https://chat.deepseek.com/*
// @match        https://grok.com/*
// @match        https://copilot.microsoft.com/*
// @connect      tekideki.github.io
// @connect      raw.githubusercontent.com
// @grant        GM_xmlhttpRequest
// @grant        GM_getValue
// @grant        GM_setValue
// @grant        GM_registerMenuCommand
// @run-at       document-idle
// ==/UserScript==

(() => {
  "use strict";

  const DATA_URLS = [
    "https://tekideki.github.io/Universal-AI-Commands/extension/commands-mini.json",
    "https://raw.githubusercontent.com/TekiDeki/Universal-AI-Commands/main/extension/commands-mini.json"
  ];
  const STUDIO_URL = "https://tekideki.github.io/Universal-AI-Commands/";
  const CACHE_KEY = "uac_userscript_cache_v2";
  const CACHE_TTL_MS = 7 * 24 * 60 * 60 * 1000;

  let memItems = null;
  let hostEl = null;
  let activeIndex = 0;
  let filterMode = "all";

  function esc(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function readCache() {
    try {
      const raw = typeof GM_getValue === "function"
        ? GM_getValue(CACHE_KEY, "")
        : localStorage.getItem(CACHE_KEY);
      if (!raw) return null;
      const parsed = JSON.parse(raw);
      if (!parsed || !Array.isArray(parsed.items) || !parsed.items.length) return null;
      if (Date.now() - (parsed.ts || 0) > CACHE_TTL_MS) return null;
      return parsed.items;
    } catch {
      return null;
    }
  }

  function writeCache(items) {
    const payload = JSON.stringify({ ts: Date.now(), items });
    try {
      if (typeof GM_setValue === "function") GM_setValue(CACHE_KEY, payload);
      else localStorage.setItem(CACHE_KEY, payload);
    } catch {
      // Ignore storage quota errors
    }
  }

  function gmFetchJson(url) {
    return new Promise((resolve, reject) => {
      if (typeof GM_xmlhttpRequest === "function") {
        GM_xmlhttpRequest({
          method: "GET",
          url,
          timeout: 15000,
          onload: (res) => {
            if (res.status >= 200 && res.status < 300) {
              try {
                resolve(JSON.parse(res.responseText));
              } catch (err) {
                reject(err);
              }
            } else {
              reject(new Error(`HTTP ${res.status}`));
            }
          },
          onerror: () => reject(new Error("Network error")),
          ontimeout: () => reject(new Error("Request timeout"))
        });
        return;
      }
      fetch(url)
        .then((r) => {
          if (!r.ok) throw new Error(`HTTP ${r.status}`);
          return r.json();
        })
        .then(resolve)
        .catch(reject);
    });
  }

  async function loadCommands(forceRefresh = false) {
    if (!forceRefresh && memItems) return memItems;
    if (!forceRefresh) {
      const cached = readCache();
      if (cached) {
        memItems = cached;
        return memItems;
      }
    }
    let lastErr = null;
    for (const url of DATA_URLS) {
      try {
        const data = await gmFetchJson(url);
        if (data && Array.isArray(data.items) && data.items.length > 0) {
          memItems = data.items;
          writeCache(memItems);
          return memItems;
        }
      } catch (err) {
        lastErr = err;
      }
    }
    const stale = readCache();
    if (stale) {
      memItems = stale;
      return memItems;
    }
    throw lastErr || new Error("Unable to load Universal AI Commands dataset.");
  }

  function showToast(msg) {
    const t = document.createElement("div");
    t.textContent = msg;
    t.style.cssText =
      "position:fixed;bottom:20px;right:20px;z-index:2147483647;background:#0f172a;color:#e2e8f0;" +
      "border:1px solid #4f46e5;padding:9px 14px;border-radius:10px;font:600 13px/1.3 system-ui,sans-serif;" +
      "box-shadow:0 10px 30px rgba(0,0,0,0.4);pointer-events:none;";
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 2000);
  }

  function findChatInput() {
    const active = document.activeElement;
    if (active && (active.tagName === "TEXTAREA" || active.isContentEditable)) return active;
    const selectors = [
      "#prompt-textarea",
      "div.ProseMirror[contenteditable='true']",
      "div.ql-editor[contenteditable='true']",
      "div[contenteditable='true'][role='textbox']",
      "textarea[placeholder]",
      "textarea",
      "div[contenteditable='true']"
    ];
    for (const sel of selectors) {
      const el = document.querySelector(sel);
      if (el && el.offsetParent !== null) return el;
    }
    return null;
  }

  function copyFallback(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(() => showToast(`Copied: ${text}`)).catch(() => {});
    }
  }

  function insertIntoChat(text, forceCopy = false) {
    if (forceCopy) {
      copyFallback(text);
      return true;
    }
    const target = findChatInput();
    if (!target) {
      copyFallback(text);
      return false;
    }
    target.focus();
    if (target.tagName === "TEXTAREA" || target.tagName === "INPUT") {
      const start = target.selectionStart ?? target.value.length;
      const end = target.selectionEnd ?? target.value.length;
      const prefix = start > 0 && !/\s$/.test(target.value.slice(0, start)) ? " " : "";
      const next = target.value.slice(0, start) + prefix + text + " " + target.value.slice(end);
      const proto = target.tagName === "TEXTAREA" ? window.HTMLTextAreaElement.prototype : window.HTMLInputElement.prototype;
      const setter = Object.getOwnPropertyDescriptor(proto, "value")?.set;
      if (setter) setter.call(target, next);
      else target.value = next;
      const caret = start + prefix.length + text.length + 1;
      try { target.setSelectionRange(caret, caret); } catch { /* noop */ }
      target.dispatchEvent(new Event("input", { bubbles: true }));
      showToast(`Inserted: ${text}`);
      return true;
    }
    if (target.isContentEditable) {
      const ok = document.execCommand("insertText", false, text + " ");
      if (!ok) {
        target.textContent = (target.textContent || "") + (target.textContent ? " " : "") + text + " ";
      }
      target.dispatchEvent(new Event("input", { bubbles: true }));
      showToast(`Inserted: ${text}`);
      return true;
    }
    copyFallback(text);
    return false;
  }

  function scoreItem(it, q) {
    if (!q) return 1;
    const cmd = (it.c || "").toLowerCase();
    const name = (it.n || "").toLowerCase();
    const desc = (it.s || "").toLowerCase();
    const plats = (it.p || []).join(" ").toLowerCase();
    if (cmd === q) return 100;
    if (cmd.startsWith(q)) return 80;
    if (cmd.includes(q)) return 60;
    if (name.includes(q)) return 40;
    if (plats.includes(q)) return 25;
    if (desc.includes(q)) return 15;
    return 0;
  }

  function closeOverlay() {
    if (hostEl) {
      hostEl.remove();
      hostEl = null;
    }
  }

  async function openOverlay() {
    if (hostEl) {
      closeOverlay();
      return;
    }
    hostEl = document.createElement("div");
    hostEl.id = "uac-userscript-overlay";
    hostEl.style.cssText =
      "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,0.58);" +
      "backdrop-filter:blur(2px);display:flex;align-items:flex-start;justify-content:center;padding-top:9vh;";
    const shadow = hostEl.attachShadow({ mode: "open" });
    shadow.innerHTML = `
      <style>
        * { box-sizing: border-box; }
        .box { width: min(620px, 94vw); background: #0f172a; color: #f1f5f9; border: 1px solid #334155;
               border-radius: 14px; padding: 12px; font-family: system-ui, -apple-system, sans-serif;
               box-shadow: 0 24px 60px rgba(0,0,0,0.55); }
        .head { display: flex; gap: 8px; align-items: center; margin-bottom: 8px; }
        input { flex: 1; padding: 10px 12px; border-radius: 9px; border: 1px solid #475569;
                background: #1e293b; color: #fff; font-size: 14px; outline: none; }
        input:focus { border-color: #818cf8; }
        .chips { display: flex; gap: 6px; margin-bottom: 8px; flex-wrap: wrap; align-items: center; }
        .chip { background: #1e293b; color: #cbd5e1; border: 1px solid #334155; border-radius: 999px;
                padding: 4px 10px; font-size: 11.5px; font-weight: 600; cursor: pointer; }
        .chip.active { background: #4f46e5; border-color: #6366f1; color: #fff; }
        .meta { margin-left: auto; font-size: 11px; color: #94a3b8; }
        .list { max-height: 360px; overflow: auto; display: grid; gap: 6px; }
        .row { padding: 8px 10px; border-radius: 9px; background: #1e293b; border: 1px solid #334155;
               cursor: pointer; display: flex; justify-content: space-between; align-items: center; gap: 10px; }
        .row:hover, .row.sel { border-color: #818cf8; background: #263449; }
        code { color: #a5b4fc; font-weight: 700; font-size: 13px; }
        .name { font-size: 13px; font-weight: 600; color: #f8fafc; margin-left: 6px; }
        .desc { font-size: 12px; color: #94a3b8; margin-top: 2px; }
        .tag { font-size: 10.5px; padding: 2px 6px; border-radius: 6px; background: #0f172a;
               color: #93c5fd; border: 1px solid #334155; white-space: nowrap; }
        .foot { margin-top: 8px; padding-top: 8px; border-top: 1px solid #1e293b; display: flex;
                justify-content: space-between; font-size: 11px; color: #94a3b8; flex-wrap: wrap; gap: 8px; }
        .foot a { color: #a5b4fc; text-decoration: none; }
        .foot a:hover { text-decoration: underline; }
      </style>
      <div class="box">
        <div class="head">
          <input id="inp" placeholder="Search 1,060 AI commands (e.g. /35mmfilm, --ar, /model, midjourney)..." autocomplete="off" />
        </div>
        <div class="chips">
          <button class="chip active" data-f="all">All (1,060)</button>
          <button class="chip" data-f="d30">Native Flags (D30)</button>
          <button class="chip" data-f="univ">Universal (01-29)</button>
          <span class="meta" id="status">Loading offline cache...</span>
        </div>
        <div class="list" id="lst"></div>
        <div class="foot">
          <span>Enter: Insert · Shift+Enter: Copy · Up/Down: Navigate · Esc: Close</span>
          <a href="${STUDIO_URL}" target="_blank" rel="noopener noreferrer">Open Full Studio ↗</a>
        </div>
      </div>`;
    hostEl.addEventListener("click", (e) => {
      if (e.target === hostEl) closeOverlay();
    });
    document.body.appendChild(hostEl);

    const inp = shadow.getElementById("inp");
    const lst = shadow.getElementById("lst");
    const status = shadow.getElementById("status");
    const chips = shadow.querySelectorAll(".chip");
    let items = [];
    let currentHits = [];

    const draw = () => {
      const q = inp.value.trim().toLowerCase();
      const filtered = items.filter((it) => {
        if (filterMode === "d30" && it.d !== "30") return false;
        if (filterMode === "univ" && it.d === "30") return false;
        return true;
      });
      currentHits = filtered
        .map((it) => ({ it, sc: scoreItem(it, q) }))
        .filter((x) => x.sc > 0)
        .sort((a, b) => b.sc - a.sc)
        .slice(0, 20)
        .map((x) => x.it);

      if (activeIndex >= currentHits.length) activeIndex = 0;
      status.textContent = `${filtered.length} ready · showing ${currentHits.length}`;
      lst.innerHTML = currentHits.length
        ? currentHits
            .map(
              (it, idx) =>
                `<div class="row${idx === activeIndex ? " sel" : ""}" data-i="${idx}">` +
                `<div><code>${esc(it.c)}</code><span class="name">${esc(it.n)}</span>` +
                `<div class="desc">${esc(it.s)}</div></div>` +
                `<span class="tag">${it.d === "30" ? "NATIVE" : "D" + esc(it.d)}</span></div>`
            )
            .join("")
        : `<div class="desc" style="padding:12px;text-align:center;">No matching commands found.</div>`;
    };

    const pick = (idx, forceCopy) => {
      const chosen = currentHits[idx];
      if (!chosen) return;
      closeOverlay();
      insertIntoChat(chosen.c, forceCopy);
    };

    chips.forEach((btn) => {
      btn.addEventListener("click", () => {
        filterMode = btn.dataset.f;
        chips.forEach((c) => c.classList.toggle("active", c === btn));
        activeIndex = 0;
        draw();
        inp.focus();
      });
    });

    lst.addEventListener("click", (e) => {
      const row = e.target.closest("[data-i]");
      if (!row) return;
      pick(Number(row.dataset.i), e.shiftKey);
    });

    inp.addEventListener("input", () => {
      activeIndex = 0;
      draw();
    });

    inp.addEventListener("keydown", (e) => {
      if (e.key === "Escape") {
        closeOverlay();
      } else if (e.key === "ArrowDown") {
        e.preventDefault();
        if (currentHits.length) {
          activeIndex = (activeIndex + 1) % currentHits.length;
          draw();
        }
      } else if (e.key === "ArrowUp") {
        e.preventDefault();
        if (currentHits.length) {
          activeIndex = (activeIndex - 1 + currentHits.length) % currentHits.length;
          draw();
        }
      } else if (e.key === "Enter") {
        e.preventDefault();
        pick(activeIndex, e.shiftKey);
      }
    });

    inp.focus();

    try {
      items = await loadCommands(false);
      draw();
    } catch (err) {
      status.textContent = "Offline load failed";
      lst.innerHTML = `<div class="desc" style="padding:12px;">${esc(err.message)} - <a href="${STUDIO_URL}" target="_blank" rel="noopener noreferrer" style="color:#a5b4fc;">Open Full Studio</a></div>`;
    }
  }

  window.addEventListener("keydown", (e) => {
    if (e.altKey && !e.ctrlKey && !e.metaKey && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openOverlay();
    }
  });

  if (typeof GM_registerMenuCommand === "function") {
    GM_registerMenuCommand("Open AI Command Palette (Alt+K)", () => openOverlay());
    GM_registerMenuCommand("Refresh Offline Commands Cache", () => {
      loadCommands(true)
        .then((arr) => showToast(`Refreshed ${arr.length} commands!`))
        .catch(() => showToast("Refresh failed - using cached list"));
    });
  }
})();
