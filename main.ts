import { execFileSync } from "node:child_process";
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const repoDir = dirname(fileURLToPath(import.meta.url));
const script = join(repoDir, "make_image.py");
const built = join(repoDir, "entry.png");

function outputDir(): string {
  const fromEnv = process.env.MAKEFUN_OUTPUT_DIR;
  if (fromEnv && fromEnv.length > 0) {
    return fromEnv;
  }
  return "/output";
}

function buildImage(): void {
  execFileSync("python3", [script], { cwd: repoDir, stdio: "inherit" });
  const out = outputDir();
  if (!existsSync(join(out, "entry.png")) && !existsSync(built)) {
    throw new Error("make_image.py did not produce entry.png");
  }
}


function handIn(): void {
  const out = outputDir();
  mkdirSync(out, { recursive: true });
  const dest = join(out, "entry.png");
  const src = existsSync(built) ? built : dest;
  if (!existsSync(src)) {
    throw new Error("make_image.py did not produce entry.png");
  }
  if (src !== dest) {
    copyFileSync(src, dest);
  }
  console.log("entry.png written to " + dest);
}

buildImage();
handIn();
