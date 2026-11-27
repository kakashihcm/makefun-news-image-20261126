// Entry for the make.fun bounty "Sum up 26 November's world news
// in one image" (slug: news-image-20261126).
//
// The repository holds the finished image as entry.png, and this
// program is the entrypoint: it copies that image, byte for byte,
// to the output folder the grader reads. It uses only the Node
// standard library, needs no network, and writes exactly the same
// bytes on every run, so two runs always agree.
//
// Run it locally with:  MAKEFUN_OUTPUT_DIR=out node main.ts
// The grader runs it with /output as the output folder.

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Everything is resolved relative to this file, so the program works
// no matter which folder it is launched from.
const repoRoot = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(repoRoot, "entry.png");

// The grader mounts a writable /output; a local run can point the
// output elsewhere with MAKEFUN_OUTPUT_DIR.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const targetPath = join(outputDir, "entry.png");

function main(): void {
  console.log(`reading ${sourcePath}`);
  const bytes = readFileSync(sourcePath);
  mkdirSync(outputDir, { recursive: true });
  writeFileSync(targetPath, bytes);
  console.log(`wrote ${targetPath} (${bytes.length} bytes, deterministic copy)`);
}

main();
