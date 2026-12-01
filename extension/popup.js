const api = typeof browser !== "undefined" ? browser : chrome;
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

let currentHits = [];

function render() {
  const q = document.getElementById("q").value;
  currentHits = ITEMS.filter((it) => fuzzyMatch(q, `${it.c} ${it.n} ${it.s} ${(it.p || []).join(" ")}`)).slice(0, 25);
  const el = document.getElementById("list");
  el.replaceChildren();

  if (!currentHits.length) {
    const empty = document.createElement("div");
    empty.style.cssText = "text-align:center;color:#94a3b8;padding:20px;font-size:12px;";
    empty.textContent = "No matching commands";
    el.appendChild(empty);
    return;
  }

  currentHits.forEach((it, idx) => {
    const row = document.createElement("div");
    row.className = "item";

    const info = document.createElement("div");
    info.style.minWidth = "0";
    const head = document.createElement("div");
    const code = document.createElement("code");
    code.textContent = it.c || "";
    const space = document.createTextNode(" ");
    const name = document.createElement("span");
    name.style.cssText = "font-size:11.5px;color:#cbd5e1;";
    name.textContent = it.n || "";
    head.append(code, space, name);

    const desc = document.createElement("div");
    desc.className = "desc";
    desc.textContent = it.s || "";
    info.append(head, desc);

    const btns = document.createElement("div");
    btns.className = "btns";
    const insBtn = document.createElement("button");
    insBtn.className = "primary";
    insBtn.dataset.ins = String(idx);
    insBtn.textContent = "Insert";
    const cpBtn = document.createElement("button");
    cpBtn.dataset.cp = String(idx);
    cpBtn.textContent = "Copy";
    btns.append(insBtn, cpBtn);

    row.append(info, btns);
    el.appendChild(row);
  });
}

document.getElementById("list").addEventListener("click", async (e) => {
  const cp = e.target.closest("[data-cp]");
  const ins = e.target.closest("[data-ins]");
  const item = cp ? currentHits[Number(cp.dataset.cp)] : ins ? currentHits[Number(ins.dataset.ins)] : null;
  if (!item) return;

  if (cp) {
    await navigator.clipboard.writeText(item.c);
    cp.textContent = "Copied";
    setTimeout(() => { cp.textContent = "Copy"; }, 900);
    return;
  }

  if (ins && api && api.tabs) {
    try {
      const tabs = await api.tabs.query({ active: true, currentWindow: true });
      const tab = tabs && tabs[0];
      if (tab && tab.id) {
        api.tabs.sendMessage(tab.id, { type: "UAC_INSERT", text: item.c }, () => {
          if (api.runtime && api.runtime.lastError) {
            navigator.clipboard.writeText(item.c).catch(() => {});
          }
        });
      } else {
        navigator.clipboard.writeText(item.c).catch(() => {});
      }
    } catch {
      navigator.clipboard.writeText(item.c).catch(() => {});
    }
    ins.textContent = "Sent";
    setTimeout(() => { ins.textContent = "Insert"; }, 900);
  }
});

fetch(api.runtime.getURL("commands-mini.json"))
  .then((r) => r.json())
  .then((data) => {
    ITEMS = data.items || [];
    document.getElementById("meta").textContent = `v${data.v} · ${ITEMS.length}`;
    render();
  });

document.getElementById("q").addEventListener("input", render);
