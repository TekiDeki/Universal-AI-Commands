(() => {
  const api = typeof browser !== "undefined" ? browser : chrome;
  let cache = null;
  let hostEl = null;

  async function loadCommands() {
    if (cache) return cache;
    const res = await fetch(api.runtime.getURL("commands-mini.json"));
    const data = await res.json();
    cache = data.items || [];
    return cache;
  }

  function insertIntoChat(text) {
    const active = document.activeElement;
    const target =
      (active && (active.tagName === "TEXTAREA" || active.isContentEditable))
        ? active
        : document.querySelector("#prompt-textarea, div.ProseMirror[contenteditable='true'], div.ql-editor[contenteditable='true'], div[contenteditable='true'][role='textbox'], textarea, div[contenteditable='true']");
    if (!target) {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).catch(() => {});
      }
      return false;
    }
    target.focus();
    if (target.tagName === "TEXTAREA" || target.tagName === "INPUT") {
      const start = target.selectionStart ?? target.value.length;
      const end = target.selectionEnd ?? target.value.length;
      const prefix = start > 0 && !/\s$/.test(target.value.slice(0, start)) ? " " : "";
      const next = target.value.slice(0, start) + prefix + text + " " + target.value.slice(end);
      const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, "value")?.set;
      if (setter) setter.call(target, next); else target.value = next;
      target.dispatchEvent(new Event("input", { bubbles: true }));
      return true;
    }
    if (target.isContentEditable) {
      const ok = document.execCommand("insertText", false, text + " ");
      if (!ok) {
        target.textContent = (target.textContent || "") + (target.textContent ? " " : "") + text + " ";
      }
      target.dispatchEvent(new Event("input", { bubbles: true }));
      return true;
    }
    return false;
  }

  function closeOverlay() {
    if (hostEl) { hostEl.remove(); hostEl = null; }
  }

  async function openOverlay() {
    if (hostEl) { closeOverlay(); return; }
    const items = await loadCommands();
    hostEl = document.createElement("div");
    hostEl.id = "uac-ext-overlay";
    hostEl.style.cssText = "position:fixed;inset:0;z-index:2147483647;background:rgba(15,23,42,0.55);display:flex;align-items:flex-start;justify-content:center;padding-top:10vh;";
    const shadow = hostEl.attachShadow({ mode: "open" });

    const style = document.createElement("style");
    style.textContent =
      ".box{width:min(560px,92vw);background:#0f172a;color:#f1f5f9;border:1px solid #334155;border-radius:12px;padding:12px;font-family:system-ui,sans-serif;box-shadow:0 20px 50px rgba(0,0,0,0.45);}" +
      "input{width:100%;box-sizing:border-box;padding:10px 12px;border-radius:8px;border:1px solid #475569;background:#1e293b;color:#fff;font-size:14px;outline:none;}" +
      ".list{margin-top:8px;max-height:340px;overflow:auto;display:grid;gap:6px;}" +
      ".row{padding:8px 10px;border-radius:8px;background:#1e293b;border:1px solid #334155;cursor:pointer;display:flex;justify-content:space-between;gap:8px;}" +
      ".row:hover{border-color:#818cf8;}" +
      "code{color:#a5b4fc;font-weight:700;}" +
      ".name{margin-left:6px;font-size:13px;color:#f8fafc;}" +
      ".desc{font-size:12px;color:#94a3b8;margin-top:2px;}";

    const box = document.createElement("div");
    box.className = "box";
    const inp = document.createElement("input");
    inp.id = "inp";
    inp.placeholder = "Universal AI Commands (Alt+K) - search & click to insert...";
    inp.autocomplete = "off";
    const lst = document.createElement("div");
    lst.className = "list";
    lst.id = "lst";
    box.append(inp, lst);
    shadow.append(style, box);

    hostEl.addEventListener("click", (e) => { if (e.target === hostEl) closeOverlay(); });
    document.body.appendChild(hostEl);

    let currentHits = [];
    const draw = () => {
      const q = inp.value.trim().toLowerCase();
      currentHits = items.filter((it) => !q || `${it.c} ${it.n} ${it.s} ${(it.p || []).join(" ")}`.toLowerCase().includes(q)).slice(0, 15);
      lst.replaceChildren();
      currentHits.forEach((it, idx) => {
        const row = document.createElement("div");
        row.className = "row";
        row.dataset.i = String(idx);
        const wrap = document.createElement("div");
        const top = document.createElement("div");
        const codeEl = document.createElement("code");
        codeEl.textContent = it.c || "";
        const nameEl = document.createElement("span");
        nameEl.className = "name";
        nameEl.textContent = it.n || "";
        top.append(codeEl, nameEl);
        const descEl = document.createElement("div");
        descEl.className = "desc";
        descEl.textContent = it.s || "";
        wrap.append(top, descEl);
        row.appendChild(wrap);
        lst.appendChild(row);
      });
    };

    lst.addEventListener("click", (e) => {
      const r = e.target.closest("[data-i]");
      if (!r) return;
      const chosen = currentHits[Number(r.dataset.i)];
      if (!chosen) return;
      closeOverlay();
      insertIntoChat(chosen.c);
    });

    inp.addEventListener("input", draw);
    inp.addEventListener("keydown", (e) => {
      if (e.key === "Escape") closeOverlay();
      if (e.key === "Enter" && currentHits.length) {
        e.preventDefault();
        const chosen = currentHits[0];
        closeOverlay();
        insertIntoChat(chosen.c);
      }
    });
    draw();
    inp.focus();
  }

  window.addEventListener("keydown", (e) => {
    if (e.altKey && !e.ctrlKey && !e.metaKey && e.key.toLowerCase() === "k") {
      e.preventDefault();
      openOverlay();
    }
  });

  if (api && api.runtime && api.runtime.onMessage) {
    api.runtime.onMessage.addListener((msg) => {
      if (msg && msg.type === "UAC_INSERT" && msg.text) insertIntoChat(msg.text);
    });
  }
})();
