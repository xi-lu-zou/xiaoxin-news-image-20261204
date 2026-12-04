import { execFileSync } from "node:child_process";
import { chmodSync, copyFileSync, existsSync, mkdirSync } from "node:fs";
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
  // The renderer already wrote the image here when MAKEFUN_OUTPUT_DIR is
  // set (grader sandbox): reuse it as-is instead of copying the tracked
  // 0444 file over it, which would leave a 0444 file in /output.
  if (!existsSync(dest)) {
    if (!existsSync(built)) {
      throw new Error("make_image.py did not produce entry.png");
    }
    copyFileSync(built, dest);
  }
  chmodSync(dest, 0o644);
  console.log("entry.png written to " + dest);
}

buildImage();
handIn();
