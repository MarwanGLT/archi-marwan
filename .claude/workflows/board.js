#!/usr/bin/env node
// Workflow "board" de l'Archi Marwan.
// Réunit le conseil d'agents sur une question, en deux tours, puis fait trancher le CEO.
// Chaque membre est lancé avec `claude -p` ; le contenu de son fichier .claude/agents/<nom>.md
// est placé en tête du prompt envoyé sur l'entrée standard (aucun souci de guillemets, y compris sous Windows).
//
// Usage :
//   node .claude/workflows/board.js "Faut-il lancer l'offre d'audit à 149 euros ?"
//   node .claude/workflows/board.js --membres cmo,moneymaker,verificateur --un-tour "question"
//   node .claude/workflows/board.js --personnalites agence/personnalites "question"
//
// Options :
//   --membres <liste>       Membres séparés par des virgules (défaut : cmo,moneymaker,cto,strategic-foresight,verificateur)
//   --personnalites <dir>   Utilise les fiches .md d'un dossier comme membres (board de personnalités)
//   --un-tour               Saute le deuxième tour de réaction
//   --modele <nom>          Modèle passé à claude (défaut : celui de chaque agent, sinon sonnet)
//   --timeout <secondes>    Délai max par appel (défaut : 300)
//   --sortie <dossier>      Dossier du compte rendu (défaut : debriefs)
//   --dry-run               Affiche les prompts sans appeler claude
//   --verbose               Journalisation détaillée sur stderr
//   --help                  Affiche cette aide

"use strict";

const { spawnSync } = require("node:child_process");
const fs = require("node:fs");
const path = require("node:path");

const PROJECT_DIR = process.env.CLAUDE_PROJECT_DIR || path.resolve(__dirname, "..", "..");
const AGENTS_DIR = path.join(PROJECT_DIR, ".claude", "agents");
const MEMOIRE_DIR = path.join(PROJECT_DIR, "memoire");
const LOG_FILE = path.join(PROJECT_DIR, ".claude", "logs", "board.log");
const MEMBRES_DEFAUT = ["cmo", "moneymaker", "cto", "strategic-foresight", "verificateur"];
const FICHIERS_CONTEXTE = ["PRIORITES.md", "03_ETAT_ACTUEL.md", "05_DECISIONS.md", "QUESTIONS_TRANCHEES.md", "10_REGISTRE_OUVERT.md"];

let VERBOSE = false;

function log(niveau, message) {
  const ligne = `${new Date().toISOString()} [${niveau}] ${message}`;
  try {
    fs.mkdirSync(path.dirname(LOG_FILE), { recursive: true });
    fs.appendFileSync(LOG_FILE, ligne + "\n", "utf8");
  } catch {
    // Journal indisponible : on continue.
  }
  if (VERBOSE || niveau === "ERROR" || niveau === "WARN") process.stderr.write(ligne + "\n");
}

function aide() {
  const source = fs.readFileSync(__filename, "utf8").split("\n");
  const fin = source.findIndex((l) => l.startsWith('"use strict"'));
  process.stdout.write(source.slice(1, fin).map((l) => l.replace(/^\/\/ ?/, "")).join("\n") + "\n");
}

function parseArgs(argv) {
  const opts = {
    membres: MEMBRES_DEFAUT,
    personnalites: null,
    unTour: false,
    modele: null,
    timeout: 300,
    sortie: "debriefs",
    dryRun: false,
    question: null,
  };
  const reste = [];
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    const valeur = () => {
      if (i + 1 >= argv.length) throw new Error(`L'option ${a} attend une valeur.`);
      return argv[++i];
    };
    switch (a) {
      case "--help":
      case "-h":
        aide();
        process.exit(0);
        break;
      case "--membres":
        opts.membres = valeur().split(",").map((s) => s.trim()).filter(Boolean);
        break;
      case "--personnalites":
        opts.personnalites = valeur();
        break;
      case "--un-tour":
        opts.unTour = true;
        break;
      case "--modele":
        opts.modele = valeur();
        break;
      case "--timeout": {
        const t = Number(valeur());
        if (!Number.isFinite(t) || t <= 0) throw new Error("--timeout doit être un nombre de secondes positif.");
        opts.timeout = t;
        break;
      }
      case "--sortie":
        opts.sortie = valeur();
        break;
      case "--dry-run":
        opts.dryRun = true;
        break;
      case "--verbose":
      case "-v":
        VERBOSE = true;
        break;
      default:
        if (a.startsWith("--")) throw new Error(`Option inconnue : ${a} (voir --help)`);
        reste.push(a);
    }
  }
  opts.question = reste.join(" ").trim();
  if (!opts.question) throw new Error('Question manquante. Exemple : node .claude/workflows/board.js "Faut-il lancer Lucide ?"');
  if (opts.membres.length === 0 && !opts.personnalites) throw new Error("Aucun membre dans le board.");
  return opts;
}

function lireFrontmatter(texte) {
  const m = texte.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!m) return { meta: {}, corps: texte.trim() };
  const meta = {};
  for (const ligne of m[1].split("\n")) {
    const i = ligne.indexOf(":");
    if (i > 0) meta[ligne.slice(0, i).trim()] = ligne.slice(i + 1).trim();
  }
  return { meta, corps: m[2].trim() };
}

function chargerMembres(opts) {
  if (opts.personnalites) {
    const dir = path.resolve(PROJECT_DIR, opts.personnalites);
    if (!fs.existsSync(dir)) throw new Error(`Dossier de personnalités introuvable : ${dir}`);
    const fichiers = fs.readdirSync(dir).filter((f) => f.endsWith(".md"));
    if (fichiers.length === 0) throw new Error(`Aucune fiche .md dans ${dir} (crée-les avec le skill personnalite-publique).`);
    return fichiers.map((f) => {
      const nom = path.basename(f, ".md");
      const fiche = fs.readFileSync(path.join(dir, f), "utf8");
      return {
        nom,
        modele: null,
        consigne:
          `Tu simules le point de vue de la personnalité publique "${nom}" en t'appuyant uniquement sur sa fiche ci-dessous. ` +
          "Aucune citation inventée. Présente ton avis comme une simulation fondée sur ses positions publiques.\n\n" +
          fiche,
      };
    });
  }
  return opts.membres.map((nom) => {
    const fichier = path.join(AGENTS_DIR, `${nom}.md`);
    if (!fs.existsSync(fichier)) throw new Error(`Agent introuvable : ${fichier}`);
    const { meta, corps } = lireFrontmatter(fs.readFileSync(fichier, "utf8"));
    return { nom, modele: meta.model || null, consigne: corps };
  });
}

function contexteMemoire() {
  const blocs = [];
  for (const nom of FICHIERS_CONTEXTE) {
    const chemin = path.join(MEMOIRE_DIR, nom);
    if (fs.existsSync(chemin)) blocs.push(fs.readFileSync(chemin, "utf8").trim());
    else log("WARN", `Fichier de mémoire manquant : ${nom}`);
  }
  return blocs.join("\n\n---\n\n");
}

function appelClaude(prompt, systeme, modele, opts, etiquette) {
  if (opts.dryRun) {
    return `[dry-run] ${etiquette} — prompt de ${prompt.length} caractères, consigne de ${systeme.length} caractères.`;
  }
  const args = ["-p", "--output-format", "text"];
  const m = opts.modele || modele;
  if (m) args.push("--model", m);
  log("INFO", `Appel claude pour ${etiquette}${m ? ` (modèle ${m})` : ""}`);
  const debut = Date.now();
  const res = spawnSync("claude", args, {
    cwd: PROJECT_DIR,
    input: `# Ton rôle\n\n${systeme}\n\n${prompt}`,
    encoding: "utf8",
    timeout: opts.timeout * 1000,
    maxBuffer: 20 * 1024 * 1024,
    shell: process.platform === "win32",
  });
  const duree = ((Date.now() - debut) / 1000).toFixed(1);
  if (res.error) {
    if (res.error.code === "ENOENT") throw new Error("Commande `claude` introuvable. Installe Claude Code et vérifie qu'il est dans le PATH.");
    if (res.error.code === "ETIMEDOUT") throw new Error(`${etiquette} : délai dépassé (${opts.timeout} s).`);
    throw new Error(`${etiquette} : ${res.error.message}`);
  }
  if (res.status !== 0) {
    throw new Error(`${etiquette} : claude a échoué (code ${res.status}). ${String(res.stderr || "").trim().slice(0, 500)}`);
  }
  const sortie = String(res.stdout || "").trim();
  if (!sortie) throw new Error(`${etiquette} : réponse vide.`);
  log("INFO", `${etiquette} terminé en ${duree} s`);
  return sortie;
}

function slug(texte) {
  return texte
    .normalize("NFD")
    .replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-|-$/g, "")
    .slice(0, 50) || "question";
}

function dateDuJour() {
  const d = new Date();
  const p = (n) => String(n).padStart(2, "0");
  return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`;
}

function main() {
  let opts;
  try {
    opts = parseArgs(process.argv.slice(2));
  } catch (err) {
    process.stderr.write(`Erreur : ${err.message}\n`);
    process.exit(1);
  }

  const membres = chargerMembres(opts);
  const memoire = contexteMemoire();
  const ceoFichier = path.join(AGENTS_DIR, "ceo.md");
  if (!fs.existsSync(ceoFichier)) throw new Error("Agent ceo introuvable (.claude/agents/ceo.md).");
  const ceo = lireFrontmatter(fs.readFileSync(ceoFichier, "utf8"));

  log("INFO", `Board lancé : "${opts.question}" avec ${membres.map((m) => m.nom).join(", ")}`);
  process.stderr.write(`Board : ${membres.length} membres, ${opts.unTour ? "1 tour" : "2 tours"}.\n`);

  const contexteCommun =
    `# Contexte (deuxième cerveau de Marwan)\n\n${memoire}\n\n# Question soumise au board\n\n${opts.question}\n`;

  // Tour 1 : avis indépendants.
  const tour1 = {};
  for (const m of membres) {
    process.stderr.write(`  Tour 1 — ${m.nom}...\n`);
    const prompt =
      contexteCommun +
      "\n# Ta mission\nDonne ton avis indépendant, sans connaître celui des autres. Format strict :\n" +
      "POSITION : pour / contre / sous condition\nARGUMENTS : 3 maximum\nRISQUE : 1\nCONDITION DE RÉUSSITE : 1\n" +
      "Maximum 200 mots. N'utilise aucun outil, réponds directement.";
    tour1[m.nom] = appelClaude(prompt, m.consigne, m.modele, opts, `tour 1 / ${m.nom}`);
  }

  const synthese1 = Object.entries(tour1).map(([n, t]) => `## ${n}\n${t}`).join("\n\n");

  // Tour 2 : réactions.
  const tour2 = {};
  if (!opts.unTour && membres.length > 1) {
    for (const m of membres) {
      process.stderr.write(`  Tour 2 — ${m.nom}...\n`);
      const prompt =
        contexteCommun +
        `\n# Avis du premier tour\n\n${synthese1}\n\n# Ta mission\n` +
        "Après avoir lu les autres, maintiens ou change ta position en 80 mots maximum. Dis avec qui tu es en désaccord et pourquoi. N'utilise aucun outil.";
      tour2[m.nom] = appelClaude(prompt, m.consigne, m.modele, opts, `tour 2 / ${m.nom}`);
    }
  }
  const synthese2 = Object.entries(tour2).map(([n, t]) => `## ${n}\n${t}`).join("\n\n");

  // Décision du CEO.
  process.stderr.write("  Décision du CEO...\n");
  const promptCeo =
    contexteCommun +
    `\n# Premier tour\n\n${synthese1}\n` +
    (synthese2 ? `\n# Deuxième tour\n\n${synthese2}\n` : "") +
    "\n# Ta mission\nTranche. Format :\nDÉCISION :\nRAISON PRINCIPALE :\nCE QUI FERAIT CHANGER D'AVIS :\n" +
    "3 PROCHAINES ACTIONS (avec responsable et date) :\nLIGNE POUR memoire/05_DECISIONS.md :\nN'utilise aucun outil.";
  const decision = appelClaude(promptCeo, ceo.corps, opts.modele || ceo.meta.model || null, opts, "ceo");

  // Compte rendu.
  const date = dateDuJour();
  const dossier = path.resolve(PROJECT_DIR, opts.sortie);
  fs.mkdirSync(dossier, { recursive: true });
  const fichier = path.join(dossier, `${date}_board_${slug(opts.question)}.md`);
  const contenu = [
    `# Board du ${date}`,
    `**Question :** ${opts.question}`,
    `**Membres :** ${membres.map((m) => m.nom).join(", ")}`,
    "# Tour 1 — avis indépendants",
    synthese1,
    synthese2 ? "# Tour 2 — réactions" : "",
    synthese2,
    "# Décision du CEO",
    decision,
    "",
    "> À faire : reporter la décision dans memoire/05_DECISIONS.md après validation de Marwan.",
  ]
    .filter((s) => s !== "")
    .join("\n\n");
  fs.writeFileSync(fichier, contenu + "\n", "utf8");

  log("INFO", `Compte rendu écrit : ${fichier}`);
  process.stdout.write(`${decision}\n\nCompte rendu complet : ${path.relative(PROJECT_DIR, fichier)}\n`);
}

try {
  main();
} catch (err) {
  log("ERROR", err.stack || String(err));
  process.stderr.write(`Erreur : ${err.message}\n`);
  process.exit(1);
}
