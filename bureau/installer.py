#!/usr/bin/env python3
"""Ajoute les hooks du bureau dans .claude/settings.json sans écraser l'existant.

Usage (depuis la racine d'archi-marwan) :
    python bureau/installer.py            # installe
    python bureau/installer.py --retirer  # retire les hooks du bureau
    python bureau/installer.py --dry-run  # montre le résultat sans écrire
"""

import argparse
import json
import shutil
import sys
from pathlib import Path

MARQUEUR = "qg_status.py"
COMMANDE = 'python "$CLAUDE_PROJECT_DIR/.claude/hooks/qg_status.py"'
EVENEMENTS = {
    "UserPromptSubmit": None,
    "PreToolUse": "Task|Agent",
    "PostToolUse": "Task|Agent",
    "Stop": None,
}


def parse_args():
    p = argparse.ArgumentParser(description="Installe les hooks du bureau du QG.")
    p.add_argument("--racine", type=Path, default=Path(__file__).resolve().parents[1],
                   help="Racine du projet (défaut : dossier parent de bureau/)")
    p.add_argument("--retirer", action="store_true", help="Retire les hooks du bureau")
    p.add_argument("--dry-run", action="store_true", help="Affiche sans écrire")
    return p.parse_args()


def charger(path):
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        sys.exit(f"ERREUR : {path} n'est pas un JSON valide ({exc}). Corrige-le avant de relancer.")
    if not isinstance(data, dict):
        sys.exit(f"ERREUR : {path} doit contenir un objet JSON.")
    return data


def est_du_bureau(groupe):
    return any(MARQUEUR in str(h.get("command", "")) for h in groupe.get("hooks", []))


def retirer(settings):
    hooks = settings.get("hooks", {})
    for evt in list(hooks):
        hooks[evt] = [g for g in hooks[evt] if not est_du_bureau(g)]
        if not hooks[evt]:
            del hooks[evt]
    if not hooks:
        settings.pop("hooks", None)
    return settings


def installer(settings):
    settings = retirer(settings)
    hooks = settings.setdefault("hooks", {})
    for evt, matcher in EVENEMENTS.items():
        groupe = {"hooks": [{"type": "command", "command": COMMANDE, "timeout": 10}]}
        if matcher:
            groupe = {"matcher": matcher, **groupe}
        hooks.setdefault(evt, []).append(groupe)
    return settings


def main():
    args = parse_args()
    racine = args.racine.resolve()
    hook = racine / ".claude" / "hooks" / "qg_status.py"
    if not args.retirer and not hook.exists():
        sys.exit(f"ERREUR : hook introuvable : {hook}")

    cible = racine / ".claude" / "settings.json"
    settings = charger(cible)
    resultat = retirer(settings) if args.retirer else installer(settings)
    texte = json.dumps(resultat, ensure_ascii=False, indent=2) + "\n"

    if args.dry_run:
        print(texte)
        return 0

    cible.parent.mkdir(parents=True, exist_ok=True)
    if cible.exists():
        shutil.copy2(cible, cible.with_suffix(".json.bak"))
        print(f"Sauvegarde : {cible.with_suffix('.json.bak')}")
    cible.write_text(texte, encoding="utf-8")
    print(("Hooks retirés de " if args.retirer else "Hooks installés dans ") + str(cible))
    if not args.retirer:
        print("Relance Claude Code pour qu'il charge les hooks.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
