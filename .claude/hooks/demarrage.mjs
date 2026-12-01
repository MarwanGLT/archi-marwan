#!/usr/bin/env node
// Hook SessionStart : injecte les priorités, l'état actuel et les questions tranchées
// dans le contexte de chaque nouvelle session, pour que Claude démarre déjà briefé.
import { join } from "node:path";
import { MEMOIRE_DIR, readStdinJson, readText, log, today } from "./lib.mjs";

const HOOK = "demarrage";

async function main() {
  const input = await readStdinJson(HOOK);
  const source = input.source || "startup";

  const fichiers = [
    ["PRIORITES.md", 2500],
    ["03_ETAT_ACTUEL.md", 5000],
    ["QUESTIONS_TRANCHEES.md", 2000],
  ];

  const blocs = [];
  for (const [nom, max] of fichiers) {
    const contenu = readText(join(MEMOIRE_DIR, nom), max);
    if (contenu === null) {
      log(HOOK, "WARN", `Fichier manquant : memoire/${nom}`);
      blocs.push(`## ${nom}\n(fichier manquant)`);
    } else {
      blocs.push(contenu.trim());
    }
  }

  const contexte = [
    `# Briefing automatique Archi Marwan — ${today()} (session : ${source})`,
    "Lis aussi les fichiers memoire/ liés à la tâche avant d'agir (voir CLAUDE.md).",
    ...blocs,
  ].join("\n\n");

  process.stdout.write(
    JSON.stringify({
      hookSpecificOutput: { hookEventName: "SessionStart", additionalContext: contexte },
    }),
  );
  log(HOOK, "INFO", `Briefing injecté (${contexte.length} caractères, source=${source})`);
}

main().catch((err) => {
  log(HOOK, "ERROR", err.stack || String(err));
  process.exit(0); // Ne jamais bloquer le démarrage d'une session.
});
