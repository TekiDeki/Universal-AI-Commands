/*
 * Universal AI Commands - Zero-Extension Bookmarklet (CSP-safe, $0)
 * Works in Chrome, Edge, Firefox, Safari, Brave on any AI site without extensions.
 * Includes 42 built-in core/native commands inline + 1-click Full 1,060 Studio popup.
 */
(() => {
  const ID = "uac-bm-overlay";
  const old = document.getElementById(ID);
  if (old) { old.remove(); return; }

  const CORE = [
    ["/analyze", "Deep structured analysis"],
    ["/stepbystep", "Step-by-step reasoning"],
    ["/noassumptions", "Do not invent missing facts"],
    ["/factcheck", "Verify claims and flag uncertainty"],
    ["/citesources", "Cite verifiable references"],
    ["/executivesummary", "Concise executive brief"],
    ["/bulletpoints", "Structured bullet output"],
    ["/jsonoutput", "Strict valid JSON response"],
    ["/markdownoutput", "Clean Markdown formatting"],
    ["/codereview", "Senior code review & risks"],
    ["/refactor", "Refactor for clarity & speed"],
    ["/unittest", "Generate edge-case unit tests"],
    ["/debug", "Root-cause bug diagnosis"],
    ["/securityaudit", "OWASP & security audit"],
    ["/explainlikeim5", "Plain-language explanation"],
    ["/compare", "Side-by-side comparison table"],
    ["/proscons", "Balanced pros and cons"],
    ["/rewrite", "Polish clarity and tone"],
    ["/shorten", "Tighten without losing meaning"],
    ["/translate", "Faithful natural translation"],
    ["/35mmfilm", "35mm analog film photography"],
    ["/cinematiclighting", "Dramatic cinematic lighting"],
    ["/photorealistic", "Ultra-detailed photorealism"],
    ["/minimalist", "Clean minimalist composition"],
    ["/imagine", "Midjourney native generation"],
    ["--ar 16:9", "Midjourney widescreen aspect ratio"],
    ["--v 7", "Midjourney v7 model flag"],
    ["--stylize 250", "Midjourney stylization weight"],
    ["--no text,watermark", "Midjourney negative filter"],
    ["--raw", "Midjourney raw photographic mode"],
    ["/model", "Claude Code switch model"],
    ["/compact", "Claude Code compact context"],
    ["/plan", "Claude Code plan mode"],
    ["/mcp", "Claude Code MCP servers"],
    ["@codebase", "Cursor full codebase context"],
    ["@docs", "Cursor indexed documentation"],
    ["@web", "Cursor live web search"],
    ["/fix", "GitHub Copilot fix selection"],
    ["/tests", "GitHub Copilot generate tests"],
    ["[Verse]", "Suno / Udio verse metatag"],
    ["[Chorus]", "Suno / Udio chorus metatag"],
    ["focus:academic", "Perplexity academic focus"]
  ];

  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

  const insert = (txt, copyOnly) => {
    if (copyOnly) {
      navigator.clipboard?.writeText(txt).catch(() => {});
      return;
    }
    const a = document.activeElement;
    const t =
      a && (a.tagName === "TEXTAREA" || a.isContentEditable)
        ? a
        : document.querySelector("#prompt-textarea, div.ProseMirror[contenteditable='true'], div[contenteditable='true'][role='textbox'], textarea, div[contenteditable='true']");
    if (!t) {
      navigator.clipboard?.writeText(txt).catch(() => {});
      return;
    }
    t.focus();
    if (t.tagName === "TEXTAREA" || t.tagName === "INPUT") {
      const s = t.selectionStart ?? t.value.length;
      const e = t.selectionEnd ?? t.value.length;
      const p = s > 0 && !/\s$/.test(t.value.slice(0, s)) ? " " : "";
      const v = t.value.slice(0, s) + p + txt + " " + t.value.slice(e);
      const set = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value")?.set;
      if (set) set.call(t, v); else t.value = v;
      t.dispatchEvent(new Event("input", { bubbles: true }));
    } else if (t.isContentEditable) {
      document.execCommand("insertText", false, txt + " ");
      t.dispatchEvent(new Event("input", { bubbles: true }));
    }
  };

  const host = document.createElement("div");
  host.id = ID;
  host.style.cssText = "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,0.58);display:flex;align-items:flex-start;justify-content:center;padding-top:9vh;";
  const sr = host.attachShadow({ mode: "open" });
  sr.innerHTML =
    "<style>*{box-sizing:border-box}.b{width:min(560px,94vw);background:#0f172a;color:#f1f5f9;border:1px solid #334155;border-radius:14px;padding:12px;font-family:system-ui,sans-serif;box-shadow:0 20px 50px rgba(0,0,0,.5)}input{width:100%;padding:10px 12px;border-radius:9px;border:1px solid #475569;background:#1e293b;color:#fff;font-size:14px;outline:none}.l{margin-top:8px;max-height:330px;overflow:auto;display:grid;gap:6px}.r{padding:8px 10px;border-radius:8px;background:#1e293b;border:1px solid #334155;cursor:pointer;display:flex;justify-content:space-between;gap:10px;font-size:12.5px}.r:hover{border-color:#818cf8}code{color:#a5b4fc;font-weight:700}.d{color:#94a3b8}.f{margin-top:8px;padding-top:8px;border-top:1px solid #1e293b;display:flex;justify-content:space-between;align-items:center;font-size:11.5px;color:#94a3b8}button{background:#4f46e5;color:#fff;border:0;border-radius:7px;padding:5px 10px;font-size:11.5px;font-weight:600;cursor:pointer}</style>" +
    "<div class='b'><input id='q' placeholder='UAC Quick Palette (42 built-in) - click to insert, Shift+click to copy...' /><div class='l' id='l'></div><div class='f'><span>Zero-extension Bookmarklet ($0)</span><button id='full'>Open All 1,060 Commands ↗</button></div></div>";
  host.addEventListener("click", (e) => { if (e.target === host) host.remove(); });
  document.body.appendChild(host);

  const q = sr.getElementById("q");
  const l = sr.getElementById("l");
  sr.getElementById("full").onclick = () => {
    host.remove();
    window.open("https://tekideki.github.io/Universal-AI-Commands/#palette", "uac_studio", "width=780,height=720,resizable=yes,scrollbars=yes");
  };

  const draw = () => {
    const v = q.value.trim().toLowerCase();
    const hits = CORE.filter(([c, d]) => !v || c.toLowerCase().includes(v) || d.toLowerCase().includes(v)).slice(0, 16);
    l.innerHTML = hits.map(([c, d], i) => `<div class="r" data-i="${i}"><code>${esc(c)}</code><span class="d">${esc(d)}</span></div>`).join("");
    l.onclick = (e) => {
      const r = e.target.closest("[data-i]");
      if (!r) return;
      const cmd = hits[Number(r.dataset.i)][0];
      host.remove();
      insert(cmd, e.shiftKey);
    };
  };
  q.oninput = draw;
  q.onkeydown = (e) => {
    if (e.key === "Escape") host.remove();
    if (e.key === "Enter") {
      const first = l.querySelector("[data-i]");
      if (first) first.click();
    }
  };
  draw();
  q.focus();
})();
