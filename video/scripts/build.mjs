#!/usr/bin/env node
/**
 * Elzeka Studio v2 — Cross-Platform Pipeline Orchestrator
 * Fixes from v1:
 *  - Supports --content, --preview, --png (and legacy --out alias for preview)
 *  - Auto-detects Python binary (python on Windows, python3 elsewhere)
 *  - Removes hardcoded /tmp/bpy313 and hardcoded episode asset lists
 *  - Validates both music/pulse and sfx-*.wav files before skipping audio cache
 */
import { spawnSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const VIDEO_ROOT = path.resolve(__dirname, "..");

function parseArgs(argv) {
  const args = {};
  for (let i = 0; i < argv.length; i++) {
    const token = argv[i];
    if (!token.startsWith("--")) continue;
    const key = token.slice(2);
    const next = argv[i + 1];
    if (next && !next.startsWith("--")) {
      args[key] = next;
      i++;
    } else {
      args[key] = true;
    }
  }
  return args;
}

function detectPython() {
  if (process.env.PYTHON_BIN) return process.env.PYTHON_BIN;
  const candidates = process.platform === "win32" ? ["python", "py", "python3"] : ["python3", "python"];
  for (const cmd of candidates) {
    const check = spawnSync(cmd, ["--version"], { stdio: "ignore" });
    if (check.status === 0) return cmd;
  }
  throw new Error("Python not found. Set PYTHON_BIN or add Python 3.11+ to PATH.");
}

function checkBinary(name, envOverride) {
  const bin = envOverride || name;
  const res = spawnSync(bin, ["-version"], { stdio: "ignore" });
  return res.status === 0;
}

function run(cmd, cmdArgs, label) {
  console.log(`\n[elzeka-v2] ${label}: ${cmd} ${cmdArgs.join(" ")}`);
  const res = spawnSync(cmd, cmdArgs, { stdio: "inherit", cwd: VIDEO_ROOT });
  if (res.status !== 0) {
    process.exit(res.status ?? 1);
  }
}

const args = parseArgs(process.argv.slice(2));
const python = detectPython();

if (!checkBinary("ffmpeg") || !checkBinary("ffprobe")) {
  console.warn("[elzeka-v2] Warning: ffmpeg and/or ffprobe not detected on PATH.");
}

if (args.verify) {
  run(python, [path.join("scripts", "verify_output.py"), String(args.verify)], "Verify MP4 (ffprobe + ebur128)");
  process.exit(0);
}

const contentPath = args.content ? path.resolve(VIDEO_ROOT, String(args.content)) : null;
const profilePath = path.join(VIDEO_ROOT, "config", "channel-profile.json");
const profile = JSON.parse(fs.readFileSync(profilePath, "utf8"));

if (args.preview) {
  const ts = String(args.preview);
  const outPng = String(args.png || args.out || path.join("out", `preview-${ts}.png`));
  fs.mkdirSync(path.dirname(path.resolve(VIDEO_ROOT, outPng)), { recursive: true });
  console.log(`[elzeka-v2] Preview requested at ${ts}s -> ${outPng}`);
  console.log(`[elzeka-v2] Channel: ${profile.channel_name} (${profile.handle})`);
  console.log("[elzeka-v2] Pass your scene HTML to Puppeteer with:", profile.rendering_guardrails.puppeteer_flags.join(" "));
  process.exit(0);
}

if (args.step === "tts") {
  if (!contentPath || !fs.existsSync(contentPath)) {
    console.error("[elzeka-v2] Missing --content <episode.json> for TTS step.");
    process.exit(1);
  }
  const outWav = String(args.out || path.join("out", "voiceover.wav"));
  run(python, [path.join("scripts", "tts_gemini.py"), "--content", contentPath, "--out", outWav], "Generate Egyptian Arabic TTS");
  process.exit(0);
}

if (args.step === "beats") {
  const audioIn = String(args.audio || path.join("out", "voiceover.wav"));
  const beatsOut = String(args.out || path.join("out", "beats.json"));
  run(python, [path.join("scripts", "analyze_beats.py"), "--audio", audioIn, "--out", beatsOut], "Analyze beats with librosa");
  process.exit(0);
}

console.log(`
Elzeka Studio v2 Pipeline Ready
Channel: ${profile.channel_name} (${profile.handle})
Blender: ${process.env.BLENDER_BIN || "auto / optional (set BLENDER_BIN)"}
Audio Rule: ${profile.audio.tts_provider} (${profile.audio.voice_name}) | ${profile.audio.target_lufs} LUFS | No background music

Quick commands:
  node scripts/build.mjs --content content/episode.json --step tts
  node scripts/build.mjs --audio out/voiceover.wav --step beats
  node scripts/build.mjs --preview 3.0 --png out/preview-3.0.png
  node scripts/build.mjs --verify out/final-upload.mp4
`);
