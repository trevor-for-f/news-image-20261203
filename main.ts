// News-image entry (Node 22, standard library only): the infographic shipped
// beside this file is copied to /output/entry.png. The program runs with no
// network, so the image is rendered beforehand (see render.py) and the entry
// just delivers those exact bytes, deterministically, on every run.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { chmodSync, copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
// Fail loudly on a corrupt image instead of shipping bad bytes: a PNG
// starts with its 8-byte signature, and the gate refuses anything else.
const head = readFileSync(src).subarray(0, 8);
const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngMagic.every((v, i) => head[i] === v)) {
  throw new Error('entry.png is not a PNG file');
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
const dest = join(outDir, 'entry.png');
copyFileSync(src, dest);
chmodSync(dest, 0o644);
console.log(`wrote ${dest}`);
