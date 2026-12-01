#!/usr/bin/env node
"use strict";

const assert = require("node:assert/strict");
const { execFileSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const ROOT = path.resolve(__dirname, "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");

// 1. Extract data JSON script and main inline application script
const dataMatch = html.match(/<script\s+id="catalog-data"\s+type="application\/json">([\s\S]*?)<\/script>/i);
assert.ok(dataMatch, "Missing <script id='catalog-data' type='application/json'> block");
const RAW = JSON.parse(dataMatch[1]);

const scriptMatches = [...html.matchAll(/<script(?:\s+[^>]*)?>([\s\S]*?)<\/script>/gi)];
const appScripts = scriptMatches.filter(
  (m) => !/application\/ld\+json/i.test(m[0]) && !/id="catalog-data"/i.test(m[0])
);
assert.equal(appScripts.length, 1, "Expected exactly 1 inline application <script> block");
const js = appScripts[0][1];

// 2. Syntax check via vm.Script
new vm.Script(js, { filename: "index.html#script" });

// 3. Verify every static $("...") DOM ID exists in HTML
const htmlIds = new Set([...html.matchAll(/\bid="([^"]+)"/g)].map((m) => m[1]));
const jsIds = [...new Set([...js.matchAll(/\$\("([^"]+)"\)/g)].map((m) => m[1]))];
const missingIds = jsIds.filter((id) => !htmlIds.has(id));
assert.deepEqual(missingIds, [], `Missing DOM IDs referenced by script: ${missingIds.join(", ")}`);

// 4. Verify English default language
assert.match(js, /store\.get\("uac_lang",\s*"en"\)/, "Default state.lang must be 'en'");

// 5. Run hydration logic inside isolated VM context
const startIdx = js.indexOf("const unpackLoc =");
const endIdx = js.indexOf("// Safe localStorage wrapper");
assert.ok(startIdx !== -1 && endIdx > startIdx, "Could not locate client-side hydration block");
const hydrateCode = js.slice(startIdx, endIdx);

const sandbox = { RAW };
vm.runInNewContext(`${hydrateCode}\nthis.OUT = DATA;`, sandbox);

const DATA = sandbox.OUT;
assert.equal(DATA.domains.length, 30, "Expected 30 domains");
assert.equal(DATA.platforms.length, 16, "Expected 16 platforms");
assert.equal(DATA.commands.length, 1034, "Expected 1034 hydrated commands");

const categories = new Set(DATA.commands.map((c) => c.category_id));
assert.equal(categories.size, 139, "Expected 139 unique categories");

const uniqueCommands = new Set(DATA.commands.map((c) => c.command.toLowerCase()));
assert.equal(uniqueCommands.size, 1034, "Expected 1034 unique command strings");

// Verify Domain 30 strict separation
const d30 = DATA.commands.filter((c) => c.domain_id === "30");
assert.equal(d30.length, 76, "Expected 76 Domain 30 commands");
for (const c of d30) {
  assert.equal(c.verified, true);
}

// Verify all 4 languages exist on command text fields
for (const c of DATA.commands) {
  for (const field of ["description", "purpose", "domain", "category"]) {
    for (const lang of ["en", "ro", "sr-Latn", "sr-Cyrl"]) {
      assert.ok(
        c[field] && typeof c[field][lang] === "string" && c[field][lang].length > 0,
        `Missing ${field}.${lang} on ${c.id}`
      );
    }
  }
  assert.ok(typeof c.example === "string" && c.example.length > 0, `Missing example on ${c.id}`);
}

// 6. Unit-test v1.2 Workbench Engine (Conflicts, Synergies, Multi-Platform Compiler, AI Config, Share Hash)
const wbStart = js.indexOf("// === v1.2 WORKBENCH ENGINE");
const wbEnd = js.indexOf("function renderBuilder()");
assert.ok(wbStart !== -1 && wbEnd > wbStart, "Could not locate v1.2 Workbench Engine block");
const wbCode = js.slice(wbStart, wbEnd);
const wbSandbox = {
  DATA,
  allCommands: () => DATA.commands,
  TextEncoder,
  TextDecoder,
  btoa: (s) => Buffer.from(s, "binary").toString("base64"),
  atob: (s) => Buffer.from(s, "base64").toString("binary"),
};
vm.runInNewContext(
  `${wbCode}\nthis.WB = { detectConflicts, suggestSynergies, compilePrompt, buildAiConfig, encodeBuildHash, decodeBuildHash, BUILTIN_WORKFLOWS, interpolateTemplate, encodeWorkflowHash, decodeWorkflowHash, BUILTIN_PROFILES, estimateTokensAndLimits, computeWordDiff, buildTeamPack, validateAndMergePack, encodePackHash, decodePackHash, BUILTIN_WORKSPACES, lintPrompt, analyzeAndOptimizePrompt, generateApiCurl, generateApiSnippet, fuzzyTokenMatch };`,
  wbSandbox
);
const WB = wbSandbox.WB;
const byCmd = (tok) => DATA.commands.find((c) => c.command.toLowerCase() === tok.toLowerCase());

// Conflict detector checks
const cfLen = WB.detectConflicts([byCmd("/brief"), byCmd("/detailed")]);
assert.equal(cfLen.length, 1, "Expected Length conflict for /brief + /detailed");
assert.equal(cfLen[0].axis, "Length");

const cfAr = WB.detectConflicts([byCmd("/16:9"), byCmd("/9:16")]);
assert.equal(cfAr.length, 1, "Expected Aspect Ratio conflict for /16:9 + /9:16");

const cfMix = WB.detectConflicts([byCmd("/photorealistic"), byCmd("/unittest")]);
assert.ok(cfMix.some((x) => x.axis === "Modality Mix"), "Expected Modality Mix conflict");

// Synergy engine checks (never suggests conflicting commands)
const photoSel = [byCmd("/photorealistic"), byCmd("/16:9")];
const syns = WB.suggestSynergies(photoSel, DATA.commands);
assert.ok(syns.length >= 3, "Expected >=3 synergy suggestions for /photorealistic + /16:9");
for (const s of syns) {
  assert.equal(WB.detectConflicts(photoSel.concat(s)).length, 0, `Synergy ${s.command} must not introduce a conflict`);
}

// Multi-platform compiler checks (all 5 targets)
const mj = WB.compilePrompt("midjourney", "rainy Tokyo alley", [byCmd("/photorealistic"), byCmd("/16:9"), byCmd("/highdetail")]);
assert.match(mj.text, /^\/imagine prompt:/);
assert.match(mj.text, /--ar 16:9/);
assert.match(mj.text, /--style raw/);
assert.match(mj.text, /--stylize 250/);

const sd = WB.compilePrompt("sd", "rainy Tokyo alley", [byCmd("/photorealistic"), byCmd("/16:9")]);
assert.match(sd.text, /Positive Prompt:/);
assert.match(sd.text, /Negative Prompt:/);
assert.match(sd.text, /1344x768/);

const llm = WB.compilePrompt("llm", "Audit auth middleware", [byCmd("/securityreview"), byCmd("/noassumptions"), byCmd("/checklist")]);
assert.match(llm.text, /<task>/);
assert.match(llm.text, /<constraints>/);
assert.match(llm.text, /<output_format>/);

const suno = WB.compilePrompt("suno", "midnight train", [byCmd("[Instrumental]")]);
assert.match(suno.text, /Style of Music:/);
assert.match(suno.text, /\[Instrumental\]/);

const vid = WB.compilePrompt("video", "drone over coastline", [byCmd("/24fps"), byCmd("/10seconds")]);
assert.match(vid.text, /\[Camera & Specs\]/);
assert.match(vid.text, /24fps/);
assert.match(vid.text, /10seconds/);

// Executable AI Config exporter checks (all 4 formats)
const cfgClaude = WB.buildAiConfig("claude", [byCmd("/unittest"), byCmd("/noassumptions")]);
assert.equal(cfgClaude.filename, "CLAUDE.md");
assert.match(cfgClaude.content, /`\/unittest`/);

const cfgCursor = WB.buildAiConfig("cursor", [byCmd("/cleanarchitecture")]);
assert.equal(cfgCursor.filename, ".cursorrules");
assert.match(cfgCursor.content, /\/cleanarchitecture/);

const cfgGpt = WB.buildAiConfig("chatgpt", [byCmd("/brief")]);
assert.equal(cfgGpt.limit, 1500);

const cfgApi = WB.buildAiConfig("api", [byCmd("/verify")]);
assert.equal(JSON.parse(cfgApi.content).role, "system");

// Shareable build hash roundtrip check
const hash = WB.encodeBuildHash([byCmd("/photorealistic").id, byCmd("/16:9").id], "neon coffee shop", "midjourney");
const decoded = WB.decodeBuildHash(hash);
assert.equal(
  JSON.stringify(decoded),
  JSON.stringify({ i: [byCmd("/photorealistic").id, byCmd("/16:9").id], s: "neon coffee shop", t: "midjourney" })
);

// 7. Unit-test v1.3 Workflow Chains & Domain 30 Expansion
assert.equal(WB.BUILTIN_WORKFLOWS.length, 14, "Expected 14 curated built-in workflows");
for (const wf of WB.BUILTIN_WORKFLOWS) {
  assert.ok(wf.steps.length >= 3, `Workflow ${wf.id} must have >=3 steps`);
  for (const st of wf.steps) {
    for (const tok of st.cmds) {
      assert.ok(
        uniqueCommands.has(tok.toLowerCase()),
        `Workflow ${wf.id} step "${st.title}" references unknown command "${tok}"`
      );
    }
  }
}
assert.equal(
  WB.interpolateTemplate("Fix {{symptom}} in {{stack}}", { stack: "Rust", symptom: "race condition" }),
  "Fix race condition in Rust"
);
const wfHash = WB.encodeWorkflowHash("wf-bugfix", { stack: "Go", symptom: "nil pointer" });
assert.equal(
  JSON.stringify(WB.decodeWorkflowHash(wfHash)),
  JSON.stringify({ w: "wf-bugfix", v: { stack: "Go", symptom: "nil pointer" } })
);
for (const nativeTok of ["/model", "/mcp", "/plan", "/architect", ".cursorrules", "response_format:json_schema", "reasoning_effort", "thinking.budget_tokens", "cache_control:ephemeral", "system_instruction", "google_search", "--oref", "guidance"]) {
  const entry = byCmd(nativeTok);
  assert.ok(entry && entry.domain_id === "30" && entry.verified === true, `Expected verified Domain 30 entry: ${nativeTok}`);
}

// 8. Unit-test v1.4 Studio Engine (12 System Profiles, AGENTS.md/Copilot, Token Estimator, Word Diff A/B, Team Packs)
assert.equal(WB.BUILTIN_PROFILES.length, 12, "Expected 12 curated system profiles");
for (const prof of WB.BUILTIN_PROFILES) {
  assert.ok(prof.cmds.length >= 4, `Profile ${prof.id} must define >=4 commands`);
  for (const tok of prof.cmds) {
    assert.ok(uniqueCommands.has(tok.toLowerCase()), `Profile ${prof.id} references unknown command "${tok}"`);
  }
}
const staffProf = WB.BUILTIN_PROFILES[0];
const cfgAgents = WB.buildAiConfig("agents", [byCmd("/cleanarchitecture"), byCmd("/unittest")], staffProf);
assert.equal(cfgAgents.filename, "AGENTS.md");
assert.match(cfgAgents.content, /Senior Staff Software Engineer/);
assert.match(cfgAgents.content, /`\/cleanarchitecture`/);

const cfgCopilot = WB.buildAiConfig("copilot", [byCmd("/securityreview")], staffProf);
assert.equal(cfgCopilot.filename, "copilot-instructions.md");
assert.match(cfgCopilot.content, /GitHub Copilot Repository Instructions/);

const est = WB.estimateTokensAndLimits("photorealistic 35mm film street photography in rain --ar 16:9");
assert.ok(est.tokens > 0 && est.words === 9 && est.limits.chatgpt.status === "ok" && est.limits.suno.status === "ok");

const diffRes = WB.computeWordDiff("Build fast web app", "Build fast offline PWA app");
assert.equal(diffRes.removed, 1);
assert.equal(diffRes.added, 2);

const samplePack = WB.buildTeamPack(
  [{ id: "CUST-1", command: "/customtestcmd" }],
  [{ id: "wf-team-1", title: "Team Flow", steps: [{ title: "S1", cmds: ["/verify"], tpl: "Check {{x}}" }] }],
  [byCmd("/unittest").id],
  [{ id: "snap-1", label: "S1", text: "Hello" }]
);
const packHash = WB.encodePackHash(samplePack);
const packDec = WB.decodePackHash(packHash);
assert.equal(packDec.schema, "uac-pack-v1");
assert.equal(packDec.customCommands.length, 1);

const merge1 = WB.validateAndMergePack(samplePack, { customWorkflows: [], favorites: [], snapshots: [] });
assert.equal(merge1.ok, true);
assert.equal(merge1.addedCommands.length, 1);
assert.equal(merge1.addedWorkflows.length, 1);
assert.equal(merge1.addedFavorites.length, 1);
assert.equal(merge1.addedSnapshots.length, 1);
// Re-merging identical workflow/fav/snap skips duplicates
const merge2 = WB.validateAndMergePack(samplePack, {
  customWorkflows: merge1.addedWorkflows,
  favorites: merge1.addedFavorites,
  snapshots: merge1.addedSnapshots,
});
assert.equal(merge2.addedWorkflows.length, 0);
assert.equal(merge2.addedFavorites.length, 0);
assert.equal(merge2.addedSnapshots.length, 0);

// 9. Unit-test v1.5 Prompt Quality Linter, Project Workspaces & Zero-Dep CLI
assert.equal(WB.BUILTIN_WORKSPACES.length, 3, "Expected 3 built-in workspaces");
for (const ws of WB.BUILTIN_WORKSPACES) {
  for (const tok of ws.cmds || []) {
    assert.ok(uniqueCommands.has(tok.toLowerCase()), `Workspace ${ws.id} references unknown command "${tok}"`);
  }
}

const weakLint = WB.lintPrompt("", [], "llm");
assert.ok(weakLint.score < 50 && weakLint.grade === "D", "Empty prompt should score low (Grade D)");
assert.ok(weakLint.checks.some((c) => c.fixCmd === "/noassumptions"), "Weak LLM prompt should suggest /noassumptions fix");

const strongLint = WB.lintPrompt(
  "Audit the Node.js OAuth middleware for race conditions, CSRF gaps, and token leakage.",
  [byCmd("/securityreview"), byCmd("/noassumptions"), byCmd("/checklist")],
  "llm"
);
assert.ok(strongLint.score === 100 && strongLint.grade === "A", `Expected 100/A for strong LLM prompt, got ${strongLint.score}/${strongLint.grade}`);

const packWithWs = WB.buildTeamPack([], [], [], [], [{ id: "ws-team-1", name: "QA Team", target: "llm", subject: "Verify release", builderIds: [] }]);
const mergeWs = WB.validateAndMergePack(packWithWs, { customWorkflows: [], favorites: [], snapshots: [], workspaces: [] });
assert.equal(mergeWs.ok, true);
assert.equal(mergeWs.addedWorkspaces.length, 1);

// Smoke-test zero-dep CLI (scripts/uac.mjs)
const cliStats = execFileSync(process.execPath, [path.join(ROOT, "scripts", "uac.mjs"), "stats"], { encoding: "utf8" });
assert.match(cliStats, /1034 commands/);
const cliCompile = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "compile", "--target", "midjourney", "--subject", "rainy street", "/photorealistic", "/16:9"],
  { encoding: "utf8" }
);
assert.match(cliCompile, /--ar 16:9/);
const cliAgents = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "export-config", "--format", "agents", "/unittest"],
  { encoding: "utf8" }
);
assert.match(cliAgents, /# AGENTS\.md/);

// 10. Unit-test v1.6 Prompt Optimizer, API cURL Exporter, package.json & CLI lint/optimize
const optDev = WB.analyzeAndOptimizePrompt("Fix my Node.js auth middleware bug where concurrent refresh tokens fail with 401");
assert.equal(optDev.target, "llm");
assert.ok(optDev.afterScore > optDev.beforeScore, "Optimizer should improve score on raw prompt");
assert.ok(optDev.merged.length >= 4);

const optMj = WB.analyzeAndOptimizePrompt("Cyberpunk noodle stall in Osaka rain --ar 16:9");
assert.equal(optMj.target, "midjourney");
assert.ok(optMj.extracted.some((c) => c.command === "--ar"));
assert.match(optMj.compiled, /^\/imagine prompt:/);

const curlOpenai = WB.generateApiCurl("openai", "Hello world", "Be concise.");
assert.match(curlOpenai, /api\.openai\.com\/v1\/chat\/completions/);
const curlAnthropic = WB.generateApiCurl("anthropic", "Hello world", "Be concise.");
assert.match(curlAnthropic, /api\.anthropic\.com\/v1\/messages/);
const curlGemini = WB.generateApiCurl("gemini", "Hello world", "Be concise.");
assert.match(curlGemini, /generativelanguage\.googleapis\.com/);

const pkg = JSON.parse(fs.readFileSync(path.join(ROOT, "package.json"), "utf8"));
assert.equal(pkg.version, "1.7.0");
assert.equal(pkg.bin.uac, "./scripts/uac.mjs");

const cliLint = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "lint", "--target", "llm", "--subject", "Audit OAuth refresh flow for concurrency race conditions", "/securityreview", "/noassumptions", "/checklist"],
  { encoding: "utf8" }
);
assert.match(cliLint, /Score: 100\/100 \(Grade A\)/);

const cliOpt = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "optimize", "Fix my python CSV parser bug on UTF-8 BOM files"],
  { encoding: "utf8" }
);
assert.match(cliOpt, /Detected target: llm/);
assert.match(cliOpt, /Upgraded Prompt/);

// 11. Unit-test v1.7 SDK/MCP Code Exporter, Fuzzy Search, GEMINI.md/.windsurfrules & CLI snippet/fuzzy
const pyOpenai = WB.generateApiSnippet("openai", "python", "Check code", "Be strict.");
assert.match(pyOpenai, /from openai import OpenAI/);
const pyClaude = WB.generateApiSnippet("anthropic", "python", "Check code", "Be strict.");
assert.match(pyClaude, /from anthropic import Anthropic/);
const pyGemini = WB.generateApiSnippet("gemini", "python", "Check code", "Be strict.");
assert.match(pyGemini, /from google import genai/);
const tsOpenai = WB.generateApiSnippet("openai", "ts", "Check code", "Be strict.");
assert.match(tsOpenai, /process\.env\.OPENAI_API_KEY/);
const tsGemini = WB.generateApiSnippet("gemini", "ts", "Check code", "Be strict.");
assert.match(tsGemini, /process\.env\.GEMINI_API_KEY/);
const mcpJson = JSON.parse(WB.generateApiSnippet("openai", "mcp", "Check code", "Be strict."));
assert.equal(mcpJson.jsonrpc, "2.0");
assert.equal(mcpJson.method, "prompts/get");

assert.equal(WB.fuzzyTokenMatch("midjurney", "Midjourney v6 native flag --ar"), true, "Fuzzy search should match 1-char deletion");
assert.equal(WB.fuzzyTokenMatch("securtiy", "/securityreview OWASP security audit"), true, "Fuzzy search should match 1-char transposition");
assert.equal(WB.fuzzyTokenMatch("zzzzzzzz", "/securityreview OWASP security audit"), false);

const gemCfg = WB.buildAiConfig("gemini", [byCmd("/noassumptions"), byCmd("/unittest")]);
assert.equal(gemCfg.filename, "GEMINI.md");
assert.match(gemCfg.content, /# GEMINI\.md/);
const wsCfg = WB.buildAiConfig("windsurf", [byCmd("/noassumptions")]);
assert.equal(wsCfg.filename, ".windsurfrules");
assert.match(wsCfg.content, /# \.windsurfrules/);

const cliSnip = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "snippet", "--provider", "anthropic", "--lang", "python", "--subject", "Review PR", "/securityreview"],
  { encoding: "utf8" }
);
assert.match(cliSnip, /from anthropic import Anthropic/);

const cliGem = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "export-config", "--format", "gemini", "/unittest"],
  { encoding: "utf8" }
);
assert.match(cliGem, /# GEMINI\.md/);

const cliFuzzy = execFileSync(
  process.execPath,
  [path.join(ROOT, "scripts", "uac.mjs"), "search", "midjurney", "--domain", "30", "--limit", "5"],
  { encoding: "utf8" }
);
assert.match(cliFuzzy, /--ar|Midjourney/i);

console.log(
  `CORE TEST PASSED: ${DATA.commands.length} hydrated commands, ${DATA.domains.length} domains, ${categories.size} categories, ${jsIds.length} DOM IDs, ${WB.BUILTIN_WORKFLOWS.length} workflows, ${WB.BUILTIN_PROFILES.length} profiles, v1.7 SDK/MCP + Fuzzy + History + 8 AI Configs + CLI verified.`
);
