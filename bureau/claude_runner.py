"""Lance Claude Code en mode headless (claude -p) depuis la racine du QG."""

import json
import logging
import os
import shutil
import subprocess
import threading

from qglib import RACINE

LOG = logging.getLogger("bureau.claude")

OUTILS = ["Task", "Agent", "Read", "Write", "Edit", "Glob", "Grep", "WebSearch", "WebFetch",
          "Bash(yt-dlp:*)", "Bash(python:*)", "Bash(python -m yt_dlp:*)", "Bash(mv:*)", "Bash(mkdir:*)",
          "Bash(curl:*)", "Bash(npx lighthouse:*)", "Bash(ls:*)"]

_procs = {}
_procs_lock = threading.Lock()


def commande_claude():
    """Commande de base. QG_CLAUDE_CMD permet de la remplacer (tests)."""
    override = os.environ.get("QG_CLAUDE_CMD")
    if override:
        return override.split("|")
    exe = shutil.which("claude") or shutil.which("claude.exe") or shutil.which("claude.cmd")
    if not exe:
        raise FileNotFoundError("Commande 'claude' introuvable dans le PATH. Installe Claude Code ou relance le PC.")
    return [exe]


def compter_tokens(resultat):
    total = 0
    usage_modeles = resultat.get("modelUsage") or {}
    if isinstance(usage_modeles, dict) and usage_modeles:
        for u in usage_modeles.values():
            if isinstance(u, dict):
                total += sum(int(u.get(k, 0) or 0) for k in
                             ("inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens"))
        return total
    u = resultat.get("usage") or {}
    return sum(int(u.get(k, 0) or 0) for k in
               ("input_tokens", "output_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))


def lancer(prompt, cle, resume=None, modele=None, timeout=3600):
    """Exécute claude -p. cle identifie le processus (pour pouvoir l'arrêter).

    Retourne {ok, texte, session_id, tokens, cout, erreur}.
    """
    try:
        cmd = commande_claude() + ["-p", prompt, "--output-format", "json", "--permission-mode", "acceptEdits"]
    except FileNotFoundError as exc:
        return {"ok": False, "texte": "", "session_id": None, "tokens": 0, "cout": 0, "erreur": str(exc)}
    if resume:
        cmd += ["--resume", resume]
    modele = modele or os.environ.get("QG_MODELE", "sonnet")
    if modele and modele != "defaut":
        cmd += ["--model", modele]
    cmd += ["--allowedTools"] + OUTILS
    flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0
    LOG.info("claude -p [%s] (%d caractères)", cle, len(prompt))
    try:
        proc = subprocess.Popen(cmd, cwd=str(RACINE), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                stdin=subprocess.DEVNULL, creationflags=flags)
    except OSError as exc:
        return {"ok": False, "texte": "", "session_id": None, "tokens": 0, "cout": 0, "erreur": f"Lancement impossible : {exc}"}
    with _procs_lock:
        _procs[cle] = proc
    try:
        out, err = proc.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        proc.kill()
        out, err = proc.communicate()
        return {"ok": False, "texte": "", "session_id": None, "tokens": 0, "cout": 0, "erreur": "Délai dépassé"}
    finally:
        with _procs_lock:
            _procs.pop(cle, None)
    texte_out = out.decode("utf-8", errors="replace").strip()
    if proc.returncode not in (0, None) and not texte_out:
        msg = err.decode("utf-8", errors="replace").strip()[-500:] or f"code {proc.returncode}"
        return {"ok": False, "texte": "", "session_id": None, "tokens": 0, "cout": 0,
                "erreur": "Arrêté" if proc.returncode in (-9, -15, 1) and "stop" in cle else msg}
    resultat = None
    for ligne in reversed(texte_out.splitlines()):
        ligne = ligne.strip()
        if ligne.startswith("{"):
            try:
                resultat = json.loads(ligne)
                break
            except json.JSONDecodeError:
                continue
    if resultat is None:
        try:
            resultat = json.loads(texte_out)
        except json.JSONDecodeError:
            return {"ok": False, "texte": texte_out[-2000:], "session_id": None, "tokens": 0, "cout": 0,
                    "erreur": "Réponse illisible de Claude Code"}
    return {"ok": not resultat.get("is_error", False), "texte": str(resultat.get("result", "")),
            "session_id": resultat.get("session_id"), "tokens": compter_tokens(resultat),
            "cout": float(resultat.get("total_cost_usd", 0) or 0),
            "erreur": None if not resultat.get("is_error") else str(resultat.get("result", "Erreur"))}


def _tuer(proc):
    """Arrête un processus et tous ses enfants (sous Windows, claude peut lancer des sous-processus)."""
    if proc.poll() is not None:
        return False
    if os.name == "nt":
        subprocess.run(["taskkill", "/PID", str(proc.pid), "/T", "/F"], capture_output=True,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    else:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
    return True


def arreter(cle):
    with _procs_lock:
        proc = _procs.get(cle)
    return bool(proc) and _tuer(proc)


def arreter_tout():
    """Arrête tous les claude lancés par le bureau. Retourne le nombre de processus arrêtés."""
    with _procs_lock:
        procs = list(_procs.values())
    return sum(1 for p in procs if _tuer(p))


def en_cours():
    with _procs_lock:
        return [k for k, p in _procs.items() if p.poll() is None]
