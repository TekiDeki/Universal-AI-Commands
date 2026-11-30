#!/usr/bin/env node
"use strict";

const assert = require("node:assert/strict");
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
assert.equal(DATA.commands.length, 1012, "Expected 1012 hydrated commands");

const categories = new Set(DATA.commands.map((c) => c.category_id));
assert.equal(categories.size, 136, "Expected 136 unique categories");

const uniqueCommands = new Set(DATA.commands.map((c) => c.command.toLowerCase()));
assert.equal(uniqueCommands.size, 1012, "Expected 1012 unique command strings");

// Verify Domain 30 strict separation
const d30 = DATA.commands.filter((c) => c.domain_id === "30");
assert.equal(d30.length, 54, "Expected 54 Domain 30 commands");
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

console.log(
  `CORE TEST PASSED: ${DATA.commands.length} hydrated commands, ${DATA.domains.length} domains, ${categories.size} categories, ${jsIds.length} DOM IDs verified.`
);
