#!/usr/bin/env node
// Hook PreToolUse : protège le deuxième cerveau et les secrets.
// - Bloque la suppression ou l'écrasement complet des fichiers de memoire/ (on archive, on ne supprime pas)
// - Bloque la lecture et l'écriture des fichiers de secrets (.env, clés, tokens)
// - Bloque les commandes destructrices évidentes
// Code de sortie 2 = action bloquée, le message sur stderr est renvoyé à Claude.
import { basename, resolve, relative, isAbsolute } from "node:path";
import { existsSync } from "node:fs";
import { PROJECT_DIR, MEMOIRE_DIR, readStdinJson, log } from "./lib.mjs";

const HOOK = "garde-fou";

const SECRETS = [/(^|\/)\.env(\.|$)/i, /\.pem$/i, /\.key$/i, /(^|\/)id_(rsa|ed25519)/i, /secrets?\.(json|ya?ml|txt)$/i, /(^|[._-])tokens?([._-]|$)/i];

const BASH_INTERDITS = [
  { re: /\brm\s+(-[a-z]*\s+)*[^|;&]*memoire\//i, raison: "Suppression dans memoire/ interdite : archive le fichier dans archives/ à la place." },
  { re: /\brm\s+-[a-z]*r[a-z]*f?\s+(\/|~|\.)(\s|$)/i, raison: "Suppression récursive de la racine, du home ou du projet interdite." },
  { re: /\bgit\s+push\s+.*(--force|-f)\b/i, raison: "git push --force interdit sur le deuxième cerveau." },
  { re: /\bgit\s+(reset\s+--hard|clean\s+-[a-z]*f)/i, raison: "Commande git destructrice interdite sans accord explicite de Marwan." },
  { re: /\b(cat|less|more|head|tail|type)\b[^|;&]*\.env\b/i, raison: "Lecture d'un fichier .env interdite : les secrets ne passent pas dans la conversation." },
];

function bloquer(raison, detail) {
  log(HOOK, "BLOCK", `${raison} | ${detail}`);
  process.stderr.write(`Bloqué par garde-fou : ${raison}\n`);
  process.exit(2);
}

function estSecret(chemin) {
  return SECRETS.some((re) => re.test(chemin)) && !/\.env\.example$/i.test(chemin);
}

function dansMemoire(chemin) {
  const rel = relative(MEMOIRE_DIR, resolve(PROJECT_DIR, chemin));
  return rel !== "" && !rel.startsWith("..") && !isAbsolute(rel);
}

async function main() {
  const input = await readStdinJson(HOOK);
  const outil = input.tool_name || "";
  const params = input.tool_input || {};

  if (outil === "Bash") {
    const commande = String(params.command || "");
    for (const { re, raison } of BASH_INTERDITS) {
      if (re.test(commande)) bloquer(raison, commande);
    }
    return;
  }

  const chemin = String(params.file_path || params.path || params.notebook_path || "");
  if (!chemin) return;

  if (estSecret(basename(chemin)) || estSecret(chemin)) {
    bloquer(`Accès à un fichier de secrets interdit (${basename(chemin)}).`, `${outil} ${chemin}`);
  }

  // Write sur un fichier existant de memoire/ = écrasement complet : on impose Edit pour garder l'historique ligne à ligne.
  if (outil === "Write" && dansMemoire(chemin) && existsSync(resolve(PROJECT_DIR, chemin))) {
    bloquer(
      "Écrasement complet d'un fichier de memoire/ interdit. Utilise Edit pour modifier des lignes, et archive l'ancien contenu dans archives/ si besoin.",
      chemin,
    );
  }
}

main().catch((err) => {
  log(HOOK, "ERROR", err.stack || String(err));
  process.exit(0); // En cas de bug du hook, on laisse passer plutôt que de bloquer tout le travail.
});
