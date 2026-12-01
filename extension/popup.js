let ITEMS = [];

function editDistMax1(a, b) {
  const la = a.length, lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  let i = 0, j = 0, d = 0;
  while (i < la && j < lb) {
    if (a[i] === b[j]) { i++; j++; continue; }
    if (++d > 1) return false;
    if (i + 1 < la && j + 1 < lb && a[i] === b[j + 1] && a[i + 1] === b[j]) { i += 2; j += 2; continue; }
    if (la > lb) i++; else if (lb > la) j++; else { i++; j++; }
  }
  if (i < la || j < lb) d++;
  return d <= 1;
}

function fuzzyMatch(q, hay) {
  const s = q.trim().toLowerCase();
  const h = hay.toLowerCase();
  if (!s || h.includes(s)) return true;
  const words = h.split(/[^a-z0-9/_:-]+/).filter(Boolean);
  return s.split(/\s+/).filter(Boolean).every((t) => {
    const c = t.replace(/^\//, "");
    if (h.includes(t) || (c && h.includes(c))) return true;
    return c.length >= 4 && words.some((w) => { const cw = w.replace(/^\//, ""); return cw.length >= 4 && editDistMax1(c, cw); });
  });
}

function esc(str) {
  return String(str || "").replace(/[&<>"']/g, (m) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "\"": "&quot;", "'": "&#39;" }[m]));
}

function render() {
  const q = document.getElementById("q").value;
  const hits = ITEMS.filter((it) => fuzzyMatch(q, `${it.c} ${it.n} ${it.s} ${(it.p || []).join(" ")}`)).slice(0, 25);
  const el = document.getElementById("list");
  if (!hits.length) {
    el.innerHTML = `<div style="text-align:center;color:#94a3b8;padding:20px;font-size:12px;">No matching commands</div>`;
    return;
  }
  el.innerHTML = hits.map((it, idx) => `
    <div class="item">
      <div style="min-width:0;">
        <div><code>${esc(it.c)}</code> <span style="font-size:11.5px;color:#cbd5e1;">${esc(it.n)}</span></div>
        <div class="desc">${esc(it.s)}</div>
      </div>
      <div class="btns">
        <button class="primary" data-ins="${idx}">Insert</button>
        <button data-cp="${idx}">Copy</button>
      </div>
    </div>`).join("");

  el.onclick = async (e) => {
    const cp = e.target.closest("[data-cp]");
    const ins = e.target.closest("[data-ins]");
    const item = cp ? hits[Number(cp.dataset.cp)] : ins ? hits[Number(ins.dataset.ins)] : null;
    if (!item) return;
    if (cp) {
      await navigator.clipboard.writeText(item.c);
      cp.textContent = "Copied";
      setTimeout(() => { cp.textContent = "Copy"; }, 900);
      return;
    }
    if (ins && typeof chrome !== "undefined" && chrome.tabs) {
      const [tab] = await chrome.tabs.query({ active: true, currentWindow: true });
      if (tab && tab.id) {
        chrome.tabs.sendMessage(tab.id, { type: "UAC_INSERT", text: item.c }, () => {
          if (chrome.runtime.lastError) {
            navigator.clipboard.writeText(item.c);
          }
        });
      }
      ins.textContent = "Sent";
      setTimeout(() => { ins.textContent = "Insert"; }, 900);
    }
  };
}

fetch(chrome.runtime.getURL("commands-mini.json"))
  .then((r) => r.json())
  .then((data) => {
    ITEMS = data.items || [];
    document.getElementById("meta").textContent = `v${data.v} · ${ITEMS.length}`;
    render();
  });

document.getElementById("q").addEventListener("input", render);
