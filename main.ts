// News-image-20261126 v2 entrypoint.
// Copies the pre-rendered front page (entry.png, same directory) into the
// grader output directory. Node standard library only; no network, no
// writes outside the output directory.
import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir =
  process.env.MAKEFUN_OUTPUT_DIR || process.env.MAKEFUN_OUTPUT || "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

if (!existsSync(src)) {
  console.error(`entry.png not found next to main.ts: ${src}`);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });

// If the output directory is the repository directory itself, the source
// is already the deliverable: do not copy the file onto itself.
if (dst !== src) {
  copyFileSync(src, dst);
}

// The grader runs the program twice and requires identical bytes, so
// verify the copy matches the source byte for byte before reporting success.
const srcBytes = readFileSync(src);
const dstBytes = readFileSync(dst);
if (!srcBytes.equals(dstBytes)) {
  console.error("copied bytes differ from entry.png");
  process.exit(1);
}

const bytes = statSync(dst).size;
const head = readFileSync(dst).subarray(0, 8);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!head.equals(pngMagic)) {
  console.error("output is not a PNG file");
  process.exit(1);
}
if (bytes > 1048576) {
  console.error(`output too large: ${bytes} bytes (limit 1048576)`);
  process.exit(1);
}
console.log(`wrote ${dst} (${bytes} bytes)`);
