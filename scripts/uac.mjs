#!/usr/bin/env node
/**
 * Universal AI Commands CLI (zero external dependencies, Node.js 18+)
 * Usage:
 *   node scripts/uac.mjs stats
 *   node scripts/uac.mjs search <query> [--domain 30] [--limit 10] [--json]
 *   node scripts/uac.mjs show </command> [--lang en|ro|sr-Latn|sr-Cyrl]
 *   node scripts/uac.mjs compile --target <midjourney|sd|llm|suno|video> --subject "..." /cmd1 /cmd2
 *   node scripts/uac.mjs export-config --format <agents|claude|cursor|copilot|chatgpt|api> [--out FILE] [/cmd1 ...]
 */

import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const DB_PATH = path.join(ROOT, "DATABASE", "commands.json");

function loadDb() {
  return JSON.parse(fs.readFileSync(DB_PATH, "utf8"));
}

function parseArgs(argv) {
  const flags = {};
  const pos = [];
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--") && !["--ar", "--raw", "--iw", "--oref", "--sref", "--cref", "--no", "--chaos", "--stylize", "--weird", "--tile", "--seed"].includes(a)) {
      const k = a.slice(2);
      const next = argv[i + 1];
      if (next && !next.startsWith("--")) {
        flags[k] = next;
        i++;
      } else {
        flags[k] = true;
      }
    } else {
      pos.push(a);
    }
  }
  return { flags, pos };
}

function estimateTokens(text) {
  const s = String(text || "");
  const chars = s.length;
  const trimmed = s.trim();
  const words = trimmed ? trimmed.split(/\s+/).length : 0;
  return { chars, words, tokens: trimmed ? Math.max(Math.ceil(words * 1.33), Math.ceil(chars / 4)) : 0 };
}

function compileTarget(target, subject, cmds) {
  const subj = (subject || "").trim() || "<subject>";
  const tokens = cmds.map((c) => c.command);
  const low = tokens.map((t) => t.toLowerCase());

  if (target === "midjourney") {
    const flags = [];
    const desc = [];
    for (const c of cmds) {
      const t = c.command.toLowerCase();
      if (t === "/16:9") flags.push("--ar 16:9");
      else if (t === "/9:16") flags.push("--ar 9:16");
      else if (t === "/1:1") flags.push("--ar 1:1");
      else if (t === "/4:5") flags.push("--ar 4:5");
      else if (t === "/photorealistic") { desc.push("photorealistic"); flags.push("--style raw"); }
      else if (t === "/highdetail") { desc.push("ultra detailed"); flags.push("--stylize 250"); }
      else if (c.command.startsWith("--")) flags.push(c.command);
      else desc.push(c.name.en.toLowerCase());
    }
    const uniqFlags = [...new Set(flags)];
    return `/imagine prompt: ${[subj, ...desc].join(", ")}${uniqFlags.length ? " " + uniqFlags.join(" ") : ""}`;
  }

  if (target === "sd") {
    const pos = [subj, ...cmds.map((c) => `(${c.name.en.toLowerCase()}:1.15)`)].join(", ");
    const res = low.includes("/16:9") ? "1344x768" : low.includes("/9:16") ? "768x1344" : "1024x1024";
    return `Positive Prompt:\n${pos}\n\nNegative Prompt:\nlowres, blurry, watermark, deformed, extra limbs\n\nSettings: Steps: 28 | CFG: 6.5 | Resolution: ${res}`;
  }

  if (target === "suno") {
    const tags = cmds.filter((c) => c.command.startsWith("[") && c.command.endsWith("]")).map((c) => c.command);
    const style = cmds.filter((c) => !c.command.startsWith("[")).map((c) => c.name.en.toLowerCase()).join(", ");
    return `Style of Music:\n${style || "cinematic atmospheric"}\n\nStructure & Lyrics:\n${tags.length ? tags.join("\n") : "[Verse]\n[Chorus]"}\n${subj}`;
  }

  if (target === "video") {
    const specs = cmds.map((c) => c.command.replace(/^\//, "")).join(", ");
    return `[Scene]\n${subj}\n\n[Camera & Specs]\n${specs || "24fps, smooth dolly motion"}`;
  }

  // Default: LLM XML
  const constraints = cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n");
  return `<task>\n${subj}\n</task>\n\n<constraints>\n${constraints || "- Follow instructions precisely."}\n</constraints>\n\n<output_format>\nProvide a clean, well-structured, verified answer.\n</output_format>`;
}

function buildConfig(format, cmds, version) {
  if (format === "agents") {
    const rows = cmds.map((c) => `- \`${c.command}\` (${c.name.en}): ${c.description.en}`).join("\n");
    return `# AGENTS.md - Universal AI Commands Protocol\n\n## Slash Command Directives\n${rows}\n\n## Operating Contract\n- Never invent facts, files, or APIs.\n- Generated with Universal AI Commands v${version}.\n`;
  }
  if (format === "claude") {
    const rows = cmds.map((c) => `| \`${c.command}\` | ${c.name.en} | ${c.description.en} |`).join("\n");
    return `# CLAUDE.md - Universal AI Commands Aliases\n\n| Command | Name | Directive |\n|---|---|---|\n${rows}\n`;
  }
  if (format === "copilot") {
    const rows = cmds.map((c) => `- \`${c.command}\`: ${c.description.en}`).join("\n");
    return `# GitHub Copilot Repository Instructions\n\n## Supported Prompt Directives\n${rows}\n`;
  }
  if (format === "cursor") {
    const rows = cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n");
    return `# .cursorrules - Universal AI Commands\n\n${rows}\n`;
  }
  if (format === "chatgpt") {
    return `Interpret these slash commands whenever present:\n\n${cmds.map((c) => `${c.command} = ${c.description.en}`).join("\n")}\n`;
  }
  return JSON.stringify(
    {
      role: "system",
      content: "Apply these user slash commands:\n" + cmds.map((c) => `${c.command}: ${c.description.en}`).join("\n"),
      metadata: { generator: "Universal AI Commands CLI", version, count: cmds.length },
    },
    null,
    2
  );
}

function main() {
  const [, , cmd, ...rest] = process.argv;
  if (!cmd || cmd === "--help" || cmd === "-h") {
    console.log(
      [
        "Universal AI Commands CLI (zero dependencies)",
        "Commands:",
        "  stats                                              Show catalog totals & version",
        "  search <query> [--domain 30] [--limit 10] [--json] Search commands across all domains",
        "  show </command> [--lang en|ro|sr-Latn|sr-Cyrl]     Show full details for one command",
        "  compile --target <midjourney|sd|llm|suno|video> --subject \"...\" /cmd1 /cmd2",
        "  export-config --format <agents|claude|cursor|copilot|chatgpt|api> [--out FILE] [/cmd1 ...]",
      ].join("\n")
    );
    return;
  }

  const db = loadDb();
  const { flags, pos } = parseArgs(rest);

  if (cmd === "stats") {
    const d30 = db.commands.filter((c) => c.domain_id === "30").length;
    const out = { version: db.version, total_commands: db.commands.length, domain_30_verified: d30 };
    console.log(flags.json ? JSON.stringify(out, null, 2) : `Universal AI Commands v${out.version} | ${out.total_commands} commands (${out.domain_30_verified} verified native Domain 30)`);
    return;
  }

  if (cmd === "search") {
    const q = pos.join(" ").trim().toLowerCase();
    const dom = flags.domain ? String(flags.domain).padStart(2, "0") : null;
    const limit = Number(flags.limit || 15);
    const hits = db.commands
      .filter((c) => (!dom || c.domain_id === dom))
      .filter((c) => {
        if (!q) return true;
        return (
          c.command.toLowerCase().includes(q) ||
          c.name.en.toLowerCase().includes(q) ||
          c.description.en.toLowerCase().includes(q) ||
          (c.platforms || []).some((p) => p.toLowerCase().includes(q))
        );
      })
      .slice(0, limit);
    if (flags.json) {
      console.log(JSON.stringify(hits, null, 2));
    } else {
      for (const h of hits) {
        console.log(`${h.command.padEnd(28)} [${h.domain_id}] ${h.name.en} - ${h.description.en}`);
      }
      console.log(`\n${hits.length} result(s) shown.`);
    }
    return;
  }

  if (cmd === "show") {
    const tok = (pos[0] || "").toLowerCase();
    const lang = flags.lang || "en";
    const found = db.commands.find((c) => c.command.toLowerCase() === tok || c.id.toLowerCase() === tok);
    if (!found) {
      console.error(`Command not found: ${pos[0] || ""}`);
      process.exit(1);
    }
    console.log(`${found.command} (${found.id})`);
    console.log(`Domain: ${found.domain_id} - ${found.domain[lang] || found.domain.en}`);
    console.log(`Name: ${found.name[lang] || found.name.en}`);
    console.log(`Description: ${found.description[lang] || found.description.en}`);
    console.log(`Example: ${found.example}`);
    console.log(`Platforms: ${(found.platforms || []).join(", ")}`);
    return;
  }

  if (cmd === "compile") {
    const target = String(flags.target || "llm").toLowerCase();
    const subject = String(flags.subject || "");
    const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));
    const selected = pos.map((t) => byCmd.get(t.toLowerCase())).filter(Boolean);
    const text = compileTarget(target, subject, selected);
    const est = estimateTokens(text);
    console.log(text);
    console.log(`\n# Target: ${target} | Matched commands: ${selected.length} | Est: ~${est.tokens} tokens (${est.chars} chars, ${est.words} words)`);
    return;
  }

  if (cmd === "export-config") {
    const fmt = String(flags.format || "agents").toLowerCase();
    const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));
    let selected = pos.map((t) => byCmd.get(t.toLowerCase())).filter(Boolean);
    if (!selected.length) {
      selected = ["/cleanarchitecture", "/noassumptions", "/unittest", "/diff", "/securityreview", "/stepbystep", "/verify"]
        .map((t) => byCmd.get(t))
        .filter(Boolean);
    }
    const content = buildConfig(fmt, selected, db.version);
    if (flags.out) {
      fs.writeFileSync(flags.out, content, "utf8");
      console.log(`Wrote ${flags.out} (${content.length} chars, ${selected.length} directives)`);
    } else {
      console.log(content);
    }
    return;
  }

  console.error(`Unknown command: ${cmd}. Run with --help for usage.`);
  process.exit(1);
}

main();
