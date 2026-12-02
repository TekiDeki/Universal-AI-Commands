#!/usr/bin/env node
/**
 * Universal AI Commands CLI (zero external dependencies, Node.js 18+)
 * Usage:
 *   node scripts/uac.mjs stats
 *   node scripts/uac.mjs search <query> [--domain 30] [--limit 10] [--json]
 *   node scripts/uac.mjs show </command> [--lang en|ro|sr-Latn|sr-Cyrl]
 *   node scripts/uac.mjs compile --target <midjourney|sd|llm|suno|video> --subject "..." /cmd1 /cmd2
 *   node scripts/uac.mjs lint --target <llm|midjourney|sd|suno|video> --subject "..." /cmd1 /cmd2
 *   node scripts/uac.mjs optimize "<raw prompt text>" [--json]
 *   node scripts/uac.mjs snippet --provider <openai|anthropic|gemini> --lang <curl|python|ts|mcp> --subject "..." /cmd1 /cmd2
 *   node scripts/uac.mjs export-config --format <agents|claude|cursor|copilot|gemini|windsurf|chatgpt|api> [--out FILE] [/cmd1 ...]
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
  if (format === "gemini") {
    const rows = cmds.map((c) => `- \`${c.command}\` (${c.name.en}): ${c.description.en}`).join("\n");
    return `# GEMINI.md - Universal AI Commands Context\n\n## Slash Command Directives\nApply each directive strictly whenever included in a prompt:\n\n${rows}\n\n## Guardrails\n- Never invent facts, files, APIs, or unobserved tool outputs.\n- Preserve Domain 30 native platform syntax verbatim.\n- Generated with Universal AI Commands v${version}.\n`;
  }
  if (format === "windsurf") {
    const rows = cmds.map((c) => `- ${c.command}: ${c.description.en}`).join("\n");
    return `# .windsurfrules - Universal AI Commands\n# Generated with Universal AI Commands v${version}\n\nApply these slash command directives whenever present in Cascade:\n\n${rows}\n`;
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

function lintPromptCli(target, subject, cmds) {
  const subj = String(subject || "").trim();
  const low = new Set(cmds.map((c) => c.command.toLowerCase()));
  const tgt = target || "llm";
  let score = 0;
  const notes = [];

  const subjPts = subj.length >= 35 ? 20 : subj.length >= 12 ? 12 : subj.length > 0 ? 5 : 0;
  score += subjPts;
  if (subjPts < 20) notes.push("Add more concrete subject context");

  const n = cmds.length;
  const dirPts = n >= 2 && n <= 6 ? 20 : n === 1 ? 12 : n > 6 && n <= 9 ? 14 : n > 9 ? 6 : 0;
  score += dirPts;
  if (n === 0) notes.push("Add 2-6 focused commands");

  // Basic contradiction check
  const conflictPairs = [["/brief", "/detailed"], ["/formal", "/casual"], ["/16:9", "/9:16"], ["/photorealistic", "/pixelart"]];
  const hasConflict = conflictPairs.some(([a, b]) => low.has(a) && low.has(b));
  score += hasConflict ? 0 : 20;
  if (hasConflict) notes.push("Resolve contradictory command pairs");

  const llmStruct = ["/table", "/jsonoutput", "/checklist", "/bulletpoints", "/structuredreport", "/executivesummary", "/markdownoutput", "/diff"];
  const visStruct = ["/16:9", "/9:16", "/1:1", "/4:5", "--ar", "/24fps"];
  const sunoStruct = ["[verse]", "[chorus]", "[bridge]", "[outro]", "[instrumental]"];
  const hasStruct = tgt === "suno" ? sunoStruct.some((t) => low.has(t)) : tgt === "llm" ? llmStruct.some((t) => low.has(t)) : visStruct.some((t) => low.has(t));
  score += hasStruct ? 15 : 0;
  if (!hasStruct) notes.push(`Missing output structure/specs (try ${tgt === "suno" ? "[Chorus]" : tgt === "llm" ? "/structuredreport" : "/16:9"})`);

  const llmGuard = ["/noassumptions", "/noinventedfacts", "/citesources", "/verify", "/factcheck", "/stepbystep", "/unittest", "/securityreview"];
  const visGuard = ["/photorealistic", "/35mmfilm", "/highdetail", "/cinematicvideo", "--raw"];
  const hasGuard = tgt === "llm" ? llmGuard.some((t) => low.has(t)) : visGuard.some((t) => low.has(t));
  score += hasGuard ? 15 : 0;
  if (!hasGuard) notes.push(`Add precision guardrail (try ${tgt === "llm" ? "/noassumptions" : "/photorealistic"})`);

  const compiled = compileTarget(tgt, subj, cmds);
  const est = estimateTokens(compiled);
  const fitOk = tgt === "midjourney" ? est.words <= 60 : tgt === "suno" ? est.chars <= 600 : est.chars <= 4000;
  score += fitOk ? 10 : 4;
  const grade = score >= 85 ? "A" : score >= 70 ? "B" : score >= 50 ? "C" : "D";
  return { score, grade, tokens: est.tokens, notes };
}

function optimizeRawPromptCli(rawText, db) {
  const txt = String(rawText || "").trim();
  const low = txt.toLowerCase();
  const target = /--ar|--stylize|--raw|\/imagine|midjourney/.test(low)
    ? "midjourney"
    : /\(masterpiece|negative prompt|cfg|comfyui|stable diffusion|flux/.test(low)
    ? "sd"
    : /\[verse\]|\[chorus\]|\[bridge\]|suno|udio|\bbpm\b/.test(low)
    ? "suno"
    : /runway|kling|sora|camera pan|24fps|dolly/.test(low)
    ? "video"
    : "llm";

  const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));
  const extracted = [];
  const seen = new Set();
  const tokenMatches = txt.match(/(\/[a-z0-9:_-]+|--[a-z]+|\[[A-Za-z]+\])/gi) || [];
  for (const m of tokenMatches) {
    const found = byCmd.get(m.toLowerCase());
    if (found && !seen.has(found.id)) {
      seen.add(found.id);
      extracted.push(found);
    }
  }
  const suggestTokens = [];
  if (target === "midjourney" || target === "sd") {
    suggestTokens.push("/photorealistic", "/35mmfilm", "/16:9", "/highdetail");
  } else if (target === "suno") {
    suggestTokens.push("/cinematicmusic", "[Verse]", "[Chorus]", "[Bridge]", "[Outro]");
  } else if (target === "video") {
    suggestTokens.push("/cinematicvideo", "/24fps", "/16:9", "/smoothmotion");
  } else if (/bug|error|fix|debug|code|script|api|refactor|test|function|sql|python|js|typescript/.test(low)) {
    suggestTokens.push("/noassumptions", "/stepbystep", "/cleanarchitecture", "/unittest", "/diff");
  } else if (/security|auth|owasp|audit|vuln|csp|xss|injection/.test(low)) {
    suggestTokens.push("/securityreview", "/threatmodeling", "/noassumptions", "/checklist");
  } else if (/translat|localiz|romanian|serbian/.test(low)) {
    suggestTokens.push("/translation", "/preserveformat", "/nativefluency", "/proofreading");
  } else {
    suggestTokens.push("/noassumptions", "/stepbystep", "/structuredreport", "/verify");
  }
  const upgrades = suggestTokens.map((t) => byCmd.get(t.toLowerCase())).filter((c) => c && !seen.has(c.id));
  const merged = extracted.concat(upgrades).slice(0, 6);
  const cleanedSubject = txt.replace(/(\/[a-z0-9:_-]+|--[a-z]+(\s+[^\s]+)?|\[[A-Za-z]+\])/gi, " ").replace(/\s+/g, " ").trim() || txt;
  const compiled = compileTarget(target, cleanedSubject, merged);
  const lint = lintPromptCli(target, cleanedSubject, merged);
  return { target, extracted: extracted.map((c) => c.command), upgrades: upgrades.map((c) => c.command), score: lint.score, grade: lint.grade, compiled };
}

function editDistMax1(a, b) {
  const la = a.length, lb = b.length;
  if (Math.abs(la - lb) > 1) return false;
  let i = 0, j = 0, diffs = 0;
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

function fuzzyMatchCli(query, text) {
  const q = String(query || "").trim().toLowerCase();
  const t = String(text || "").toLowerCase();
  if (!q) return true;
  if (t.includes(q)) return true;
  const words = t.split(/[^a-z0-9/_:-]+/).filter(Boolean);
  const qTokens = q.split(/\s+/).filter(Boolean);
  return qTokens.every((qt) => {
    const clean = qt.replace(/^\//, "");
    if (t.includes(qt) || (clean && t.includes(clean))) return true;
    if (clean.length < 4) return false;
    return words.some((w) => {
      const cw = w.replace(/^\//, "");
      return cw.length >= 4 && editDistMax1(clean, cw);
    });
  });
}

function generateSnippetCli(provider, lang, promptText, systemText) {
  const userMsg = String(promptText || "").trim() || "Describe your task here.";
  const sysMsg = String(systemText || "Follow all directives accurately without inventing facts.").trim();

  if (lang === "mcp") {
    return JSON.stringify(
      {
        jsonrpc: "2.0",
        method: "prompts/get",
        params: {
          name: "uac_compiled_prompt",
          arguments: { provider, system: sysMsg, prompt: userMsg },
        },
      },
      null,
      2
    );
  }

  if (lang === "python") {
    if (provider === "anthropic") {
      return `import os\nfrom anthropic import Anthropic\n\nclient = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])\nmsg = client.messages.create(\n    model="claude-sonnet-4-5",\n    max_tokens=2048,\n    system=${JSON.stringify(sysMsg)},\n    messages=[{"role": "user", "content": ${JSON.stringify(userMsg)}}],\n)\nprint(msg.content[0].text)`;
    }
    if (provider === "gemini") {
      return `import os\nfrom google import genai\nfrom google.genai import types\n\nclient = genai.Client(api_key=os.environ["GEMINI_API_KEY"])\nresp = client.models.generate_content(\n    model="gemini-2.5-flash",\n    contents=${JSON.stringify(userMsg)},\n    config=types.GenerateContentConfig(system_instruction=${JSON.stringify(sysMsg)}),\n)\nprint(resp.text)`;
    }
    return `import os\nfrom openai import OpenAI\n\nclient = OpenAI(api_key=os.environ["OPENAI_API_KEY"])\nresp = client.chat.completions.create(\n    model="gpt-4.1",\n    messages=[\n        {"role": "system", "content": ${JSON.stringify(sysMsg)}},\n        {"role": "user", "content": ${JSON.stringify(userMsg)}},\n    ],\n)\nprint(resp.choices[0].message.content)`;
  }

  if (lang === "ts") {
    if (provider === "anthropic") {
      return `const res = await fetch("https://api.anthropic.com/v1/messages", {\n  method: "POST",\n  headers: {\n    "x-api-key": process.env.ANTHROPIC_API_KEY ?? "",\n    "anthropic-version": "2023-06-01",\n    "content-type": "application/json",\n  },\n  body: JSON.stringify({\n    model: "claude-sonnet-4-5",\n    max_tokens: 2048,\n    system: ${JSON.stringify(sysMsg)},\n    messages: [{ role: "user", content: ${JSON.stringify(userMsg)} }],\n  }),\n});\nconsole.log(await res.json());`;
    }
    if (provider === "gemini") {
      return `const res = await fetch(\n  \`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=\${process.env.GEMINI_API_KEY ?? ""}\`,\n  {\n    method: "POST",\n    headers: { "Content-Type": "application/json" },\n    body: JSON.stringify({\n      system_instruction: { parts: [{ text: ${JSON.stringify(sysMsg)} }] },\n      contents: [{ role: "user", parts: [{ text: ${JSON.stringify(userMsg)} }] }],\n    }),\n  }\n);\nconsole.log(await res.json());`;
    }
    return `const res = await fetch("https://api.openai.com/v1/chat/completions", {\n  method: "POST",\n  headers: {\n    Authorization: \`Bearer \${process.env.OPENAI_API_KEY ?? ""}\`,\n    "Content-Type": "application/json",\n  },\n  body: JSON.stringify({\n    model: "gpt-4.1",\n    messages: [\n      { role: "system", content: ${JSON.stringify(sysMsg)} },\n      { role: "user", content: ${JSON.stringify(userMsg)} },\n    ],\n  }),\n});\nconsole.log(await res.json());`;
  }

  // Default: curl
  if (provider === "anthropic") {
    const body = JSON.stringify({ model: "claude-sonnet-4-5", max_tokens: 2048, system: sysMsg, messages: [{ role: "user", content: userMsg }] }, null, 2);
    return `curl https://api.anthropic.com/v1/messages \\\n  -H "x-api-key: $ANTHROPIC_API_KEY" \\\n  -H "anthropic-version: 2023-06-01" \\\n  -H "content-type: application/json" \\\n  -d '${body.replace(/'/g, "'\\''")}'`;
  }
  if (provider === "gemini") {
    const body = JSON.stringify({ system_instruction: { parts: [{ text: sysMsg }] }, contents: [{ role: "user", parts: [{ text: userMsg }] }] }, null, 2);
    return `curl "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=$GEMINI_API_KEY" \\\n  -H "Content-Type: application/json" \\\n  -d '${body.replace(/'/g, "'\\''")}'`;
  }
  const body = JSON.stringify({ model: "gpt-4.1", messages: [{ role: "system", content: sysMsg }, { role: "user", content: userMsg }] }, null, 2);
  return `curl https://api.openai.com/v1/chat/completions \\\n  -H "Authorization: Bearer $OPENAI_API_KEY" \\\n  -H "Content-Type: application/json" \\\n  -d '${body.replace(/'/g, "'\\''")}'`;
}

async function main() {
  const [, , cmd, ...rest] = process.argv;
  if (cmd === "mcp" || cmd === "uac-mcp" || cmd === "--mcp") {
    await import("./uac-mcp.mjs");
    return;
  }

  if (cmd === "--version" || cmd === "-v" || cmd === "version") {
    const db = loadDb();
    console.log(`v${db.version}`);
    return;
  }

  if (!cmd || cmd === "--help" || cmd === "-h") {
    console.log(
      [
        "Universal AI Commands CLI (zero dependencies)",
        "Commands:",
        "  stats                                              Show catalog totals & version",
        "  search <query> [--domain 30] [--limit 10] [--json] Search commands across all domains",
        "  show </command> [--lang en|ro|sr-Latn|sr-Cyrl]     Show full details for one command",
        "  compile --target <midjourney|sd|llm|suno|video> --subject \"...\" /cmd1 /cmd2",
        "  lint --target <midjourney|sd|llm|suno|video> --subject \"...\" /cmd1 /cmd2",
        "  optimize \"<any raw prompt>\" [--json]               Auto-detect platform, audit & upgrade any prompt",
        "  snippet --provider <openai|anthropic|gemini> --lang <curl|python|ts|mcp> --subject \"...\" /cmd1",
        "  export-config --format <agents|claude|cursor|copilot|gemini|windsurf|chatgpt|api> [--out FILE] [/cmd1 ...]",
        "  mcp                                                Start the stdio JSON-RPC 2.0 MCP server",
        "  --version, -v                                      Print catalog & CLI version",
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
        const hay = `${c.command} ${c.name.en} ${c.description.en} ${(c.platforms || []).join(" ")} ${(c.synonyms || []).join(" ")}`;
        return fuzzyMatchCli(q, hay);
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

  if (cmd === "lint") {
    const target = String(flags.target || "llm").toLowerCase();
    const subject = String(flags.subject || "");
    const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));
    const selected = pos.map((t) => byCmd.get(t.toLowerCase())).filter(Boolean);
    const res = lintPromptCli(target, subject, selected);
    console.log(flags.json ? JSON.stringify(res, null, 2) : `Score: ${res.score}/100 (Grade ${res.grade}) | Est: ~${res.tokens} tokens${res.notes.length ? "\nSuggestions:\n- " + res.notes.join("\n- ") : "\nAll checks passed!"}`);
    return;
  }

  if (cmd === "optimize") {
    const raw = pos.join(" ").trim();
    if (!raw) {
      console.error("Provide a prompt string to optimize.");
      process.exit(1);
    }
    const res = optimizeRawPromptCli(raw, db);
    if (flags.json) {
      console.log(JSON.stringify(res, null, 2));
    } else {
      console.log(`Detected target: ${res.target} | Upgraded score: ${res.score}/100 (Grade ${res.grade})`);
      console.log(`Extracted: ${res.extracted.join(", ") || "none"} | Suggested upgrades: ${res.upgrades.join(", ")}`);
      console.log("\n--- Upgraded Prompt ---\n" + res.compiled);
    }
    return;
  }

  if (cmd === "snippet") {
    const provider = String(flags.provider || "openai").toLowerCase();
    const lang = String(flags.lang || "curl").toLowerCase();
    const subject = String(flags.subject || "");
    const byCmd = new Map(db.commands.map((c) => [c.command.toLowerCase(), c]));
    const selected = pos.map((t) => byCmd.get(t.toLowerCase())).filter(Boolean);
    const compiled = compileTarget("llm", subject, selected);
    console.log(generateSnippetCli(provider, lang, compiled));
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
