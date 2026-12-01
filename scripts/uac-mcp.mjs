#!/usr/bin/env node
/**
 * Universal AI Commands - Zero-Dependency Native MCP Server (stdio, JSON-RPC 2.0)
 * Connects directly to Claude Desktop, Claude Code, Cursor, Windsurf, Cline & VS Code Copilot.
 * Usage:
 *   node scripts/uac-mcp.mjs
 *   npx universal-ai-commands uac-mcp
 */

import fs from "node:fs";
import path from "node:path";
import readline from "node:readline";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");
const DB_PATH = path.join(ROOT, "DATABASE", "commands.json");

const db = JSON.parse(fs.readFileSync(DB_PATH, "utf8"));
const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));

function editDistMax1(a, b) {
  const la = a.length;
  const lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  let i = 0;
  let j = 0;
  let diffs = 0;
  while (i < la && j < lb) {
    if (a[i] === b[j]) { i++; j++; continue; }
    diffs++;
    if (diffs > 1) return false;
    if (i + 1 < la && j + 1 < lb && a[i] === b[j + 1] && a[i + 1] === b[j]) { i += 2; j += 2; continue; }
    if (la > lb) i++;
    else if (lb > la) j++;
    else { i++; j++; }
  }
  if (i < la || j < lb) diffs++;
  return diffs <= 1;
}

function fuzzyMatch(query, text) {
  const q = String(query || "").trim().toLowerCase();
  const t = String(text || "").toLowerCase();
  if (!q) return true;
  if (t.includes(q)) return true;
  const words = t.split(/[^a-z0-9/_:-]+/).filter(Boolean);
  return q.split(/\s+/).filter(Boolean).every((qt) => {
    const clean = qt.replace(/^\//, "");
    if (t.includes(qt) || (clean && t.includes(clean))) return true;
    if (clean.length < 4) return false;
    return words.some((w) => {
      const cw = w.replace(/^\//, "");
      return cw.length >= 4 && editDistMax1(clean, cw);
    });
  });
}

function compileTarget(target, subject, cmds) {
  const subj = String(subject || "").trim() || "<subject>";
  const low = cmds.map((c) => c.command.toLowerCase());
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
    const uniq = [...new Set(flags)];
    return `/imagine prompt: ${[subj, ...desc].join(", ")}${uniq.length ? " " + uniq.join(" ") : ""}`;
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
  const constraints = cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n");
  return `<task>\n${subj}\n</task>\n\n<constraints>\n${constraints || "- Follow instructions precisely."}\n</constraints>\n\n<output_format>\nProvide a clean, well-structured, verified answer.\n</output_format>`;
}

function lintPromptMcp(target, subject, cmds) {
  const s = String(subject || "").trim();
  const toks = cmds.map((c) => c.command.toLowerCase());
  const notes = [];
  let score = 0;
  if (s.length >= 20) score += 20; else notes.push("Expand subject to at least 20 characters.");
  if (cmds.length >= 2 && cmds.length <= 7) score += 20; else notes.push("Use 2 to 7 focused commands.");
  const hasConflict = (toks.includes("/brief") && toks.includes("/detailed")) || (toks.includes("/formal") && toks.includes("/casual"));
  if (!hasConflict) score += 15; else notes.push("Remove contradictory tone/length commands.");
  const hasFormat = toks.some((t) => ["/table", "/jsonoutput", "/checklist", "/bulletpoints", "/diff", "/structuredreport", "/16:9", "/9:16", "--ar", "[verse]"].includes(t));
  if (hasFormat) score += 15; else notes.push("Add an output format or geometry directive.");
  const hasGuard = toks.some((t) => ["/noassumptions", "/noinventedfacts", "/verify", "/citesources", "/photorealistic", "/highdetail", "/35mmfilm"].includes(t));
  if (hasGuard) score += 15; else notes.push("Add a guardrail command such as /noassumptions or /verify.");
  const compiled = compileTarget(target, s, cmds);
  const words = compiled.trim() ? compiled.trim().split(/\s+/).length : 0;
  const tokens = Math.max(Math.ceil(words * 1.33), Math.ceil(compiled.length / 4));
  if (tokens <= 600) score += 15; else notes.push("Compiled prompt is long; consider trimming.");
  const grade = score >= 85 ? "A" : score >= 70 ? "B" : score >= 50 ? "C" : "D";
  return { score, grade, tokens, notes };
}

function optimizePromptMcp(rawText) {
  const txt = String(rawText || "").trim();
  const low = txt.toLowerCase();
  const target = /--ar|--stylize|--raw|\/imagine|midjourney/.test(low) ? "midjourney"
    : /\(masterpiece|negative prompt|comfyui|stable diffusion|flux/.test(low) ? "sd"
    : /\[verse\]|\[chorus\]|suno|udio|\bbpm\b/.test(low) ? "suno"
    : /runway|kling|sora|veo|24fps|dolly/.test(low) ? "video" : "llm";
  const matches = txt.match(/(\/[a-z0-9:_-]+|--[a-z-]+|\[[A-Za-z]+\])/gi) || [];
  const seen = new Set();
  const extracted = [];
  for (const m of matches) {
    const c = byCmd.get(m.toLowerCase());
    if (c && !seen.has(c.id)) { seen.add(c.id); extracted.push(c); }
  }
  const cleanSubj = txt.replace(/(\/[a-z0-9:_-]+|--[a-z-]+(\s+[^\s]+)?|\[[A-Za-z]+\])/gi, " ").replace(/\s+/g, " ").trim() || txt;
  const suggest = target === "midjourney" || target === "sd"
    ? ["/photorealistic", "/35mmfilm", "/16:9", "/highdetail"]
    : target === "suno" ? ["/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]"]
    : target === "video" ? ["/cinematicvideo", "/24fps", "/16:9"]
    : /bug|fix|code|api|refactor|test|sql|python|js|ts/.test(low) ? ["/noassumptions", "/stepbystep", "/cleanarchitecture", "/unittest", "/diff"]
    : /security|auth|owasp|audit|xss|vuln/.test(low) ? ["/securityreview", "/threatmodeling", "/noassumptions", "/checklist"]
    : ["/noassumptions", "/stepbystep", "/structuredreport", "/verify"];
  const upgrades = suggest.map((t) => byCmd.get(t.toLowerCase())).filter((c) => c && !seen.has(c.id));
  const merged = [...extracted, ...upgrades].slice(0, 6);
  const lint = lintPromptMcp(target, cleanSubj, merged);
  return {
    target,
    extracted: extracted.map((c) => c.command),
    upgrades: upgrades.map((c) => c.command),
    score: lint.score,
    grade: lint.grade,
    compiled: compileTarget(target, cleanSubj, merged),
  };
}

function buildConfigMcp(format, cmds) {
  if (format === "claude") return `# CLAUDE.md - Universal AI Commands\n\n| Command | Name | Directive |\n|---|---|---|\n${cmds.map((c) => `| \`${c.command}\` | ${c.name.en} | ${c.description.en} |`).join("\n")}\n`;
  if (format === "gemini") return `# GEMINI.md - Universal AI Commands\n\n${cmds.map((c) => `- \`${c.command}\` (${c.name.en}): ${c.description.en}`).join("\n")}\n`;
  if (format === "windsurf") return `# .windsurfrules - Universal AI Commands\n\n${cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n")}\n`;
  if (format === "cursor") return `# .cursorrules - Universal AI Commands\n\n${cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n")}\n`;
  if (format === "copilot") return `# GitHub Copilot Repository Instructions\n\n${cmds.map((c) => `- \`${c.command}\`: ${c.description.en}`).join("\n")}\n`;
  if (format === "chatgpt") return `Interpret these slash commands whenever present:\n\n${cmds.map((c) => `${c.command} = ${c.description.en}`).join("\n")}\n`;
  if (format === "api") return JSON.stringify({ role: "system", content: cmds.map((c) => `${c.command}: ${c.description.en}`).join("\n"), version: db.version }, null, 2);
  return `# AGENTS.md - Universal AI Commands\n\n${cmds.map((c) => `- \`${c.command}\` (${c.name.en}): ${c.description.en}`).join("\n")}\n`;
}

const TOOLS = [
  {
    name: "search_commands",
    description: "Fuzzy search across 1,060 Universal AI Commands (30 domains, including 102 verified native flags in Domain 30).",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Search term (typo-tolerant, e.g. 'midjurney', 'security', '--ar')" },
        domain: { type: "string", description: "Optional two-digit domain ID (01 to 30)" },
        limit: { type: "number", description: "Max results (default 10, max 50)" },
      },
      required: ["query"],
    },
  },
  {
    name: "compile_prompt",
    description: "Compile a subject and Universal AI Commands into native syntax for llm, midjourney, sd, suno, or video.",
    inputSchema: {
      type: "object",
      properties: {
        target: { type: "string", enum: ["llm", "midjourney", "sd", "suno", "video"] },
        subject: { type: "string" },
        commands: { type: "array", items: { type: "string" } },
      },
      required: ["subject"],
    },
  },
  {
    name: "lint_prompt",
    description: "Score a prompt (0-100, Grade A-D) with actionable improvement suggestions.",
    inputSchema: {
      type: "object",
      properties: {
        target: { type: "string", enum: ["llm", "midjourney", "sd", "suno", "video"] },
        subject: { type: "string" },
        commands: { type: "array", items: { type: "string" } },
      },
      required: ["subject"],
    },
  },
  {
    name: "optimize_prompt",
    description: "Reverse-engineer any raw prompt, auto-detect its platform, suggest catalog upgrades, and return the compiled upgraded prompt.",
    inputSchema: {
      type: "object",
      properties: {
        raw_prompt: { type: "string" },
      },
      required: ["raw_prompt"],
    },
  },
  {
    name: "export_ai_config",
    description: "Export Universal AI Commands to AGENTS.md, CLAUDE.md, GEMINI.md, .windsurfrules, .cursorrules, copilot, chatgpt, or api JSON.",
    inputSchema: {
      type: "object",
      properties: {
        format: { type: "string", enum: ["agents", "claude", "gemini", "windsurf", "cursor", "copilot", "chatgpt", "api"] },
        commands: { type: "array", items: { type: "string" } },
      },
      required: ["format"],
    },
  },
];

const PROMPTS = [
  {
    name: "security_audit",
    description: "OWASP-grade security audit prompt using /securityreview, /threatmodeling, /noassumptions, /checklist",
    arguments: [{ name: "target_code", description: "Module, endpoint, or diff to audit", required: true }],
  },
  {
    name: "clean_refactor",
    description: "Minimal, tested refactoring prompt using /cleanarchitecture, /refactor, /unittest, /diff, /noassumptions",
    arguments: [{ name: "task", description: "What to refactor", required: true }],
  },
  {
    name: "cinematic_midjourney",
    description: "Native Midjourney v7 cinematic prompt with /photorealistic, /35mmfilm, /16:9, --ow",
    arguments: [{ name: "scene", description: "Visual scene description", required: true }],
  },
  {
    name: "suno_track",
    description: "Structured Suno/Udio song prompt with [Verse], [Chorus], [Bridge], /cinematicmusic",
    arguments: [{ name: "theme", description: "Song mood, tempo, and theme", required: true }],
  },
];

function send(msg) {
  process.stdout.write(JSON.stringify(msg) + "\n");
}

function handleRequest(req) {
  const { id, method, params = {} } = req;
  if (method === "notifications/initialized") return;

  if (method === "initialize") {
    return send({
      jsonrpc: "2.0",
      id,
      result: {
        protocolVersion: "2024-11-05",
        capabilities: { tools: {}, prompts: {}, resources: {} },
        serverInfo: { name: "universal-ai-commands", version: db.version },
      },
    });
  }

  if (method === "ping") {
    return send({ jsonrpc: "2.0", id, result: {} });
  }

  if (method === "tools/list") {
    return send({ jsonrpc: "2.0", id, result: { tools: TOOLS } });
  }

  if (method === "tools/call") {
    const name = params.name;
    const args = params.arguments || {};
    let output;
    if (name === "search_commands") {
      const dom = args.domain ? String(args.domain).padStart(2, "0") : null;
      const limit = Math.min(Math.max(Number(args.limit || 10), 1), 50);
      const hits = db.commands
        .filter((c) => !dom || c.domain_id === dom)
        .filter((c) => fuzzyMatch(args.query || "", `${c.command} ${c.name.en} ${c.description.en} ${(c.platforms || []).join(" ")}`))
        .slice(0, limit)
        .map((c) => ({ command: c.command, id: c.id, domain_id: c.domain_id, name: c.name.en, description: c.description.en, platforms: c.platforms }));
      output = JSON.stringify({ count: hits.length, results: hits }, null, 2);
    } else if (name === "compile_prompt") {
      const selected = (args.commands || []).map((t) => byCmd.get(String(t).toLowerCase())).filter(Boolean);
      output = compileTarget(args.target || "llm", args.subject || "", selected);
    } else if (name === "lint_prompt") {
      const selected = (args.commands || []).map((t) => byCmd.get(String(t).toLowerCase())).filter(Boolean);
      output = JSON.stringify(lintPromptMcp(args.target || "llm", args.subject || "", selected), null, 2);
    } else if (name === "optimize_prompt") {
      output = JSON.stringify(optimizePromptMcp(args.raw_prompt || ""), null, 2);
    } else if (name === "export_ai_config") {
      let selected = (args.commands || []).map((t) => byCmd.get(String(t).toLowerCase())).filter(Boolean);
      if (!selected.length) {
        selected = ["/cleanarchitecture", "/noassumptions", "/unittest", "/diff", "/securityreview", "/stepbystep", "/verify"]
          .map((t) => byCmd.get(t)).filter(Boolean);
      }
      output = buildConfigMcp(args.format || "agents", selected);
    } else {
      return send({ jsonrpc: "2.0", id, error: { code: -32601, message: `Unknown tool: ${name}` } });
    }
    return send({ jsonrpc: "2.0", id, result: { content: [{ type: "text", text: output }] } });
  }

  if (method === "prompts/list") {
    return send({ jsonrpc: "2.0", id, result: { prompts: PROMPTS } });
  }

  if (method === "prompts/get") {
    const pName = params.name;
    const args = params.arguments || {};
    let text = "";
    if (pName === "security_audit") {
      const cmds = ["/securityreview", "/threatmodeling", "/noassumptions", "/checklist"].map((t) => byCmd.get(t)).filter(Boolean);
      text = compileTarget("llm", `Security audit of: ${args.target_code || "<target>"}`, cmds);
    } else if (pName === "clean_refactor") {
      const cmds = ["/cleanarchitecture", "/refactor", "/unittest", "/diff", "/noassumptions"].map((t) => byCmd.get(t)).filter(Boolean);
      text = compileTarget("llm", `Refactor task: ${args.task || "<task>"}`, cmds);
    } else if (pName === "cinematic_midjourney") {
      const cmds = ["/photorealistic", "/35mmfilm", "/16:9", "/highdetail"].map((t) => byCmd.get(t)).filter(Boolean);
      text = compileTarget("midjourney", args.scene || "<scene>", cmds);
    } else if (pName === "suno_track") {
      const cmds = ["/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]"].map((t) => byCmd.get(t)).filter(Boolean);
      text = compileTarget("suno", args.theme || "<theme>", cmds);
    } else {
      return send({ jsonrpc: "2.0", id, error: { code: -32602, message: `Unknown prompt: ${pName}` } });
    }
    return send({
      jsonrpc: "2.0",
      id,
      result: {
        description: pName,
        messages: [{ role: "user", content: { type: "text", text } }],
      },
    });
  }

  if (method === "resources/list") {
    return send({
      jsonrpc: "2.0",
      id,
      result: {
        resources: [
          {
            uri: "uac://catalog/stats",
            name: "Universal AI Commands Catalog Stats",
            mimeType: "application/json",
            description: "Summary of domains, categories, total commands, and verified native flags.",
          },
        ],
      },
    });
  }

  if (method === "resources/read") {
    if (params.uri === "uac://catalog/stats") {
      const d30 = db.commands.filter((c) => c.domain_id === "30").length;
      const stats = { version: db.version, total_commands: db.commands.length, domain_30_verified: d30, domains: 30 };
      return send({
        jsonrpc: "2.0",
        id,
        result: { contents: [{ uri: params.uri, mimeType: "application/json", text: JSON.stringify(stats, null, 2) }] },
      });
    }
    return send({ jsonrpc: "2.0", id, error: { code: -32602, message: `Unknown resource: ${params.uri}` } });
  }

  if (id !== undefined) {
    send({ jsonrpc: "2.0", id, error: { code: -32601, message: `Method not found: ${method}` } });
  }
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  const trimmed = line.trim();
  if (!trimmed) return;
  try {
    handleRequest(JSON.parse(trimmed));
  } catch (err) {
    send({ jsonrpc: "2.0", id: null, error: { code: -32700, message: String(err.message || err) } });
  }
});
