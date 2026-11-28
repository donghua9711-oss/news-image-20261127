// The Day in UTC — news-image-20261127 entry program.
// Copies the committed front page (entry.png) into the output directory
// and verifies it against the competition caps before writing:
// a whole PNG, at most 1 MiB, at most 1024 x 1024 pixels.
import { copyFileSync, readFileSync, mkdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const dst = join(outDir, "entry.png");

const bytes = readFileSync(src);
const isPng =
  bytes.length > 24 &&
  bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e && bytes[3] === 0x47;
if (!isPng) throw new Error("entry.png is not a PNG file");
if (bytes.length > 1_048_576) throw new Error(`entry.png too large: ${bytes.length} bytes`);
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) throw new Error(`entry.png too big: ${width}x${height}`);
// The file must be whole: a PNG ends with the 12-byte IEND chunk.
const tail = bytes.subarray(bytes.length - 12);
const hasIend =
  tail[4] === 0x49 && tail[5] === 0x45 && tail[6] === 0x4e && tail[7] === 0x44;
if (!hasIend) throw new Error("entry.png is truncated (no IEND chunk)");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log(`wrote ${dst}: ${bytes.length} bytes, ${width}x${height}`);
