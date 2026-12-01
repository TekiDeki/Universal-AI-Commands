/**
 * Real Headless Browser E2E Verification for Universal AI Commands (v2.0.0)
 * Runs in GitHub Actions with Playwright Chromium against file://index.html (zero server required).
 */
import assert from "node:assert/strict";
import path from "node:path";
import { pathToFileURL, fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(__dirname, "..");

async function run() {
  let playwright;
  try {
    playwright = await import("playwright");
  } catch {
    console.log("SKIPPED E2E: playwright is not installed locally (runs in CI).");
    return;
  }

  const browser = await playwright.chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = [];
  page.on("pageerror", (e) => errors.push(`pageerror: ${e.message}`));
  page.on("console", (msg) => {
    if (msg.type() === "error") errors.push(`console.error: ${msg.text()}`);
  });

  const url = pathToFileURL(path.join(ROOT, "index.html")).href;
  await page.goto(url, { waitUntil: "domcontentloaded" });
  await page.waitForSelector("#badge-total");

  const totalText = await page.textContent("#badge-total");
  assert.ok(Number(totalText) >= 1060, `Expected >= 1060 commands, got ${totalText}`);

  // 1. Test Fuzzy Search ("midjurney" typo)
  await page.fill("#search-input", "midjurney");
  await page.waitForTimeout(150);
  const cardsCount = await page.locator("#cards-grid .card").count();
  assert.ok(cardsCount > 0, "Fuzzy search for 'midjurney' should return cards");
  await page.fill("#search-input", "");

  // 2. Test Language switching (EN -> RO -> SR-Latn -> SR-Cyrl -> EN)
  for (const lang of ["ro", "sr-Latn", "sr-Cyrl", "en"]) {
    await page.click(`.lang-btn[data-lang="${lang}"]`);
  }

  // 3. Test Role Quick-Start Onboarding -> loads Builder with live {{variables}}
  await page.click('[data-qs-role="dev"]');
  await page.waitForSelector("#pb-vars-box");
  const varInputs = await page.locator("#pb-vars-box input").count();
  assert.ok(varInputs >= 1, "Role Quick-Start should populate live {{variable}} inputs in Builder");

  // 4. Test Side-by-Side Target Matrix toggle
  await page.click("#pb-matrix-toggle");
  const matrixCells = await page.locator("#pb-matrix-grid .matrix-cell").count();
  assert.equal(matrixCells, 5, "Multi-Target Side-by-Side Matrix should show all 5 target platforms");

  // 5. Test Prompt History Snapshot save
  await page.click("#pb-save-hist");
  const histRows = await page.locator("#pb-history-list [data-hist-restore]").count();
  assert.ok(histRows >= 1, "Snapshot save should appear in Local Prompt History");

  // 6. Test Keyboard Shortcuts Modal (?)
  await page.click("#btn-keys");
  assert.equal(await page.locator("#keys-modal.open").count(), 1, "Shortcuts modal should open");
  await page.keyboard.press("Escape");

  // 7. Test Prompt Optimizer inside Studio
  await page.click('.navtab[data-view="studio"]');
  await page.click("#st-tab-opt");
  await page.click('[data-opt-sample="dev"]');
  const optOut = await page.inputValue("#opt-out");
  assert.ok(optOut.includes("<task>"), "Prompt Optimizer should produce upgraded compiled output");

  // 8. Test Zero-Cost Install ($0) Modal (Userscript + Bookmarklet)
  await page.click("#btn-install-free");
  assert.equal(await page.locator("#install-modal.open").count(), 1, "Install ($0) modal should open");
  const bmHref = await page.locator("#bm-drag-link").getAttribute("href");
  assert.ok(bmHref && bmHref.startsWith("javascript:"), "Bookmarklet link must contain javascript: payload");
  await page.keyboard.press("Escape");

  await browser.close();
  assert.deepEqual(errors, [], `Browser E2E console/page errors detected: ${errors.join(" | ")}`);
  console.log(`E2E BROWSER TEST PASSED: ${totalText} commands, Fuzzy, 4-lang, Quick-Start, {{vars}}, 5-Target Matrix, History, Shortcuts, Optimizer & 0 errors.`);
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
