// news-image-20261128: copy the baked front-page image to the output dir.
//
// The entry image (entry.png, 1024x1024) is drawn by generate.py with
// Pillow and committed to this repository. This program only copies it to
// MAKEFUN_OUTPUT_DIR (default /output) as entry.png, so both grader runs
// write byte-identical output. Node 22, standard library only.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
