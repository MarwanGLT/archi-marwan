#!/usr/bin/env node
// Hook Stop : ajoute une ligne au fil commun (memoire/FIL.md) à chaque fin de réponse
// d'une session, avec la dernière demande de Marwan. Une seule ligne par session et par demande.
import { appendFileSync, existsSync, readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { MEMOIRE_DIR, PROJECT_DIR, readStdinJson, log, today, nowTime } from "./lib.mjs";

const HOOK = "fil-commun";
const FIL = join(MEMOIRE_DIR, "FIL.md");
const ETAT = join(PROJECT_DIR, ".claude", "logs", "fil-etat.json");
const MAX_RESUME = 160;

function derniereDemande(transcriptPath) {
  if (!transcriptPath || !existsSync(transcriptPath)) return null;
  const lignes = readFileSync(transcriptPath, "utf8").trim().split("\n").reverse();
  for (const ligne of lignes) {
    let entree;
    try {
      entree = JSON.parse(ligne);
    } catch {
      continue;
    }
    if (entree.type !== "user" || !entree.message) continue;
    const contenu = entree.message.content;
    let texte = null;
    if (typeof contenu === "string") texte = contenu;
    else if (Array.isArray(contenu)) {
      const bloc = contenu.find((b) => b && b.type === "text" && typeof b.text === "string");
      if (bloc) texte = bloc.text;
    }
    if (texte && !texte.startsWith("<")) return texte.replace(/\s+/g, " ").trim();
  }
  return null;
}

function chargerEtat() {
  try {
    return JSON.parse(readFileSync(ETAT, "utf8"));
  } catch {
    return {};
  }
}

async function main() {
  const input = await readStdinJson(HOOK);
  if (input.stop_hook_active) return; // Évite les boucles.

  const session = (input.session_id || "inconnue").slice(0, 8);
  const demande = derniereDemande(input.transcript_path);
  if (!demande) {
    log(HOOK, "INFO", `Aucune demande trouvée pour la session ${session}`);
    return;
  }

  const resume = demande.length > MAX_RESUME ? `${demande.slice(0, MAX_RESUME)}…` : demande;
  const etat = chargerEtat();
  if (etat[session] === resume) return; // Déjà consigné.

  if (!existsSync(FIL)) writeFileSync(FIL, "# FIL — Le fil commun des conversations\n\n", "utf8");
  appendFileSync(FIL, `- ${today()} ${nowTime()} — session ${session} — ${resume}\n`, "utf8");

  etat[session] = resume;
  mkdirSync(join(PROJECT_DIR, ".claude", "logs"), { recursive: true });
  writeFileSync(ETAT, JSON.stringify(etat, null, 2), "utf8");
  log(HOOK, "INFO", `Ligne ajoutée au FIL pour la session ${session}`);
}

main().catch((err) => {
  log(HOOK, "ERROR", err.stack || String(err));
  process.exit(0);
});
