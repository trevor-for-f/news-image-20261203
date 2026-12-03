// news-image-20261203: copy the pre-rendered infographic to the output dir.
// Node standard library only. Deterministic: byte-for-byte copy, no network,
// no timestamps, no randomness.
import { chmodSync, copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");

// Guard: refuse to copy anything that is not a real PNG.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const header = readFileSync(source).subarray(0, 8);
if (!header.equals(PNG_MAGIC)) {
  throw new Error(`not a PNG file: ${source}`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
chmodSync(target, 0o644);
console.log(`wrote ${target}`);
