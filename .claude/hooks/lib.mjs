// Outils partagés par les hooks de l'Archi Marwan.
import { readFileSync, appendFileSync, mkdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));

export const PROJECT_DIR = process.env.CLAUDE_PROJECT_DIR || join(HERE, "..", "..");
export const MEMOIRE_DIR = join(PROJECT_DIR, "memoire");
const LOG_DIR = join(PROJECT_DIR, ".claude", "logs");

export const DEBUG = process.env.ARCHI_DEBUG === "1";

export function log(hook, level, message) {
  try {
    if (!existsSync(LOG_DIR)) mkdirSync(LOG_DIR, { recursive: true });
    const line = `${new Date().toISOString()} [${level}] [${hook}] ${message}\n`;
    appendFileSync(join(LOG_DIR, "hooks.log"), line, "utf8");
    if (DEBUG) process.stderr.write(line);
  } catch {
    // Un hook ne doit jamais planter à cause de sa journalisation.
  }
}

export async function readStdinJson(hook) {
  if (process.stdin.isTTY) return {};
  const chunks = [];
  for await (const chunk of process.stdin) chunks.push(chunk);
  const raw = Buffer.concat(chunks).toString("utf8").trim();
  if (!raw) return {};
  try {
    return JSON.parse(raw);
  } catch (err) {
    log(hook, "WARN", `Entrée JSON illisible : ${err.message}`);
    return {};
  }
}

export function readText(path, maxChars = 4000) {
  try {
    const text = readFileSync(path, "utf8");
    return text.length > maxChars ? `${text.slice(0, maxChars)}\n[...tronqué]` : text;
  } catch {
    return null;
  }
}

export function today() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())}`;
}

export function nowTime() {
  const d = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${pad(d.getHours())}:${pad(d.getMinutes())}`;
}
