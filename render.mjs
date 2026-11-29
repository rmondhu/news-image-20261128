// Screenshot render.html into entry.png at exactly 1024x1024.
// Fresh for news-image-20261128. Reuses the Playwright install in the
// shared make.fun tools directory; fonts are embedded in render.html,
// so nothing is fetched from the network while rendering.
import { createRequire } from "node:module";
import path from "node:path";
import { fileURLToPath } from "node:url";

const require = createRequire("/home/hatch/workspace/makefun/tools/package.json");
const { chromium } = require("playwright");

const dir = path.dirname(fileURLToPath(import.meta.url));
const htmlPath = path.join(dir, "render.html");
const outPath = process.argv[2] || path.join(dir, "entry.png");

const browser = await chromium.launch({ args: ["--force-device-scale-factor=1"] });
const page = await browser.newPage({
  viewport: { width: 1024, height: 1024 },
  deviceScaleFactor: 1,
});
await page.goto("file://" + htmlPath, { waitUntil: "load" });
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(150);
await page.screenshot({ path: outPath });
await browser.close();
console.log("wrote " + outPath);
