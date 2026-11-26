// news-image-20261126 v1 — entry writer.
// Copies the pre-rendered entry.png held in this repo to /output/entry.png.
// Plain Node.js only (node:fs, node:path) — no other runtime APIs.
const fs = require("node:fs");
const path = require("node:path");

function fail(msg) {
  console.error("FAIL: " + msg);
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || process.env.MAKEFUN_OUTPUT || "/output";
const src = path.join(__dirname, "entry.png");
const dst = path.join(outDir, "entry.png");

if (!fs.existsSync(src)) fail("entry.png not found next to main.ts");
fs.mkdirSync(outDir, { recursive: true });
fs.copyFileSync(src, dst);

// Self-check: read back from the output dir and compare bytes + PNG magic.
const a = fs.readFileSync(src);
const b = fs.readFileSync(dst);
if (!a.equals(b)) fail("entry.png copy mismatch");
if (b.length < 8 || b[0] !== 0x89 || b[1] !== 0x50 || b[2] !== 0x4e || b[3] !== 0x47) {
  fail("output is not a PNG");
}
// IHDR check: PNG width/height are big-endian uint32 at bytes 16..24.
const w = b.readUInt32BE(16);
const h = b.readUInt32BE(20);
if (w > 1024 || h > 1024) fail("image larger than 1024x1024: " + w + "x" + h);
if (b.length > 1048576) fail("image larger than 1 MiB: " + b.length + " bytes");
console.log("OK: PNG " + w + "x" + h);
console.log("OK: wrote " + dst + " (" + b.length + " bytes)");
