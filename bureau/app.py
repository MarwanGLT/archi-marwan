#!/usr/bin/env python3
"""Application « QG Marwan » : lance le serveur du bureau et l'ouvre dans sa propre fenêtre.

Lancé par le raccourci du bureau Windows avec pythonw (aucune console).
La fenêtre utilise le mode application d'Edge, Chrome ou Brave. Quand elle est fermée
et que plus aucune page ne consulte le bureau, le serveur s'arrête.
"""

import logging
import os
import socket
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path

ICI = Path(__file__).resolve().parent
sys.path.insert(0, str(ICI))

import serveur  # noqa: E402

PORT = serveur.PORT_DEFAUT
URL = f"http://localhost:{PORT}"
PROFIL = ICI / ".profil-app"
INACTIVITE_MAX_S = 600  # 10 min : Brave ralentit les fenêtres réduites

logging.basicConfig(filename=str(ICI / "app.log"), level=logging.INFO,
                    format="%(asctime)s %(levelname)s %(name)s %(message)s", datefmt="%Y-%m-%d %H:%M:%S")
LOG = logging.getLogger("app")


def port_occupe(port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(0.5)
        return s.connect_ex(("127.0.0.1", port)) == 0


def trouver_navigateur():
    pf = [os.environ.get(k) for k in ("ProgramFiles", "ProgramFiles(x86)", "LOCALAPPDATA")]
    candidats = []
    for base in filter(None, pf):
        candidats += [Path(base) / "Microsoft/Edge/Application/msedge.exe",
                      Path(base) / "Google/Chrome/Application/chrome.exe",
                      Path(base) / "BraveSoftware/Brave-Browser/Application/brave.exe"]
    for c in candidats:
        if c.is_file():
            return str(c)
    for nom in ("msedge", "google-chrome", "chromium", "brave", "chrome"):
        from shutil import which
        if which(nom):
            return which(nom)
    return None


def ouvrir_fenetre():
    nav = trouver_navigateur()
    if not nav:
        LOG.warning("Aucun navigateur compatible trouvé, ouverture dans le navigateur par défaut")
        webbrowser.open(URL)
        return None
    cmd = [nav, f"--app={URL}", f"--user-data-dir={PROFIL}", "--window-size=1600,960",
           "--no-first-run", "--no-default-browser-check", "--disable-features=Translate"]
    LOG.info("Fenêtre : %s", nav)
    flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    return subprocess.Popen(cmd, creationflags=flags)


def main():
    if port_occupe(PORT):
        LOG.info("Bureau déjà lancé, ouverture d'une fenêtre")
        ouvrir_fenetre()
        return 0
    try:
        srv = serveur.creer_serveur(PORT)
    except OSError as exc:
        LOG.error("Impossible de démarrer le serveur : %s", exc)
        return 1
    threading.Thread(target=srv.serve_forever, daemon=True, name="serveur").start()
    LOG.info("Serveur démarré sur %s", URL)
    proc = ouvrir_fenetre()
    if proc is not None:
        proc.wait()
    # La fenêtre peut se détacher (profil déjà ouvert) : on attend que plus personne ne consulte le bureau.
    import claude_runner
    while (time.time() - serveur.derniere_activite() < INACTIVITE_MAX_S) or claude_runner.en_cours():
        time.sleep(2)
    LOG.info("Plus de fenêtre ouverte, arrêt du serveur")
    srv.shutdown()
    srv.server_close()
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        LOG.exception("Erreur fatale")
        sys.exit(1)
