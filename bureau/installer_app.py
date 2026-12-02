#!/usr/bin/env python3
"""Installe l'application « QG Marwan » sur Windows.

  1. Ajoute les hooks du bureau dans .claude/settings.json (sans écraser l'existant).
  2. Crée le raccourci « QG Marwan » sur le Bureau et dans le menu Démarrer, avec son icône.
  3. Vérifie que Claude Code est accessible.

Usage, depuis la racine d'archi-marwan :
    python bureau\\installer_app.py
    python bureau\\installer_app.py --sans-menu      # pas de raccourci dans le menu Démarrer
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
NOM = "QG Marwan"


def ps_quote(s):
    return "'" + str(s).replace("'", "''") + "'"


def creer_raccourci(dossier, pythonw):
    lnk = Path(dossier) / f"{NOM}.lnk"
    script = (
        "$s=(New-Object -ComObject WScript.Shell).CreateShortcut(" + ps_quote(lnk) + ");"
        "$s.TargetPath=" + ps_quote(pythonw) + ";"
        "$s.Arguments=" + ps_quote(f'"{ICI / "app.py"}"') + ";"
        "$s.WorkingDirectory=" + ps_quote(RACINE) + ";"
        "$s.IconLocation=" + ps_quote(f"{ICI / 'icone.ico'},0") + ";"
        "$s.Description=" + ps_quote("Bureau du QG : agents Claude en direct") + ";"
        "$s.Save()"
    )
    res = subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-Command", script],
                         capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(res.stderr.strip() or "création du raccourci impossible")
    return lnk


def dossier_bureau():
    res = subprocess.run(["powershell", "-NoProfile", "-Command", "[Environment]::GetFolderPath('Desktop')"],
                         capture_output=True, text=True)
    chemin = res.stdout.strip()
    return Path(chemin) if chemin and Path(chemin).is_dir() else Path.home() / "Desktop"


def main():
    p = argparse.ArgumentParser(description="Installe l'application QG Marwan")
    p.add_argument("--sans-menu", action="store_true", help="Ne pas créer de raccourci dans le menu Démarrer")
    args = p.parse_args()

    if os.name != "nt":
        sys.exit("Cet installeur est prévu pour Windows. Ailleurs, lance : python bureau/app.py")

    print("1/3  Hooks du bureau…")
    res = subprocess.run([sys.executable, str(ICI / "installer.py")], cwd=str(RACINE))
    if res.returncode != 0:
        sys.exit("ÉCHEC : installation des hooks. Lis le message ci-dessus.")

    print("2/3  Raccourcis…")
    pythonw = Path(sys.executable).with_name("pythonw.exe")
    if not pythonw.is_file():
        pythonw = Path(shutil.which("pythonw") or sys.executable)
    if not (ICI / "icone.ico").is_file():
        sys.exit(f"ÉCHEC : icône introuvable ({ICI / 'icone.ico'})")
    try:
        print("     Bureau :", creer_raccourci(dossier_bureau(), pythonw))
        if not args.sans_menu:
            menu = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs"
            print("     Menu Démarrer :", creer_raccourci(menu, pythonw))
    except RuntimeError as exc:
        sys.exit(f"ÉCHEC : {exc}")

    print("3/3  Vérification de Claude Code…")
    if shutil.which("claude"):
        print("     OK :", shutil.which("claude"))
    else:
        print("     ATTENTION : 'claude' introuvable dans le PATH. Le bureau s'affichera, mais les chats et réunions ne marcheront pas.")

    print(f"\nTerminé. Double-clique sur « {NOM} » sur ton Bureau.")
    print("Tu peux aussi l'épingler à la barre des tâches : clic droit sur le raccourci > Épingler à la barre des tâches.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
