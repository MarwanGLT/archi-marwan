#!/usr/bin/env python3
"""Hook Claude Code du QG : anime le bureau et alimente la notation.

  UserPromptSubmit           -> nouvelle demande
  PreToolUse  (Task|Agent)   -> un agent commence
  PostToolUse (Task|Agent)   -> un agent a fini ; notes d'Hugo et validations de Victor
  Stop                       -> fin du tour de la session principale

Ne bloque jamais Claude Code : toute erreur va dans bureau/hook.log, sortie 0.
"""

import json
import os
import re
import sys
import traceback
from datetime import datetime, timezone
from pathlib import Path


def racine(payload):
    for cand in (os.environ.get("CLAUDE_PROJECT_DIR"), payload.get("cwd")):
        if cand and (Path(cand) / "bureau").is_dir():
            return Path(cand)
    return Path(__file__).resolve().parents[2]


def texte_reponse(resp):
    if resp is None:
        return ""
    if isinstance(resp, str):
        return resp
    try:
        return json.dumps(resp, ensure_ascii=False)
    except (TypeError, ValueError):
        return str(resp)


TACHES = "taches.json"   # tool_use_id -> agent, pour les agents lancés en arrière-plan
ID_RE = re.compile(r"<tool-use-id>\s*([^<\s]+)\s*</tool-use-id>")
FICHIER_RE = re.compile(r"<output-file>\s*([^<]+?)\s*</output-file>")
STATUT_RE = re.compile(r"<status>\s*([^<]+?)\s*</status>")


def en_arriere_plan(tinput, texte):
    if tinput.get("run_in_background"):
        return True
    t = texte.lower()
    return ("background" in t or "arrière-plan" in t) and len(t) < 1500


def lire_sortie(chemin):
    try:
        p = Path(chemin)
        if p.is_file() and p.stat().st_size < 20_000_000:
            return p.read_text(encoding="utf-8", errors="replace")[-400_000:]
    except OSError:
        pass
    return ""


def verdict(texte):
    up = texte.upper()
    if "VERDICT CEO: REFUS" in up or "VERDICT: REFUS" in up:
        return "refuse"
    if "VERDICT CEO: VALID" in up or "VERDICT: VALID" in up:
        return "valide"
    if "REFUSÉ" in up:
        return "refuse"
    if "VALIDÉ" in up:
        return "valide"
    return None


def main():
    payload, base = {}, Path(__file__).resolve().parents[2]
    try:
        raw = sys.stdin.buffer.read()
        payload = json.loads(raw.decode("utf-8", errors="replace")) if raw.strip() else {}
        base = racine(payload)
        sys.path.insert(0, str(base / "bureau"))
        import notation
        from qglib import log_event, now_iso, short, update_status

        event = payload.get("hook_event_name", "")
        tool = payload.get("tool_name", "")
        tinput = payload.get("tool_input") or {}

        from qglib import BUREAU, read_json, write_json
        taches_path = BUREAU / TACHES

        def fin_agent(agent, texte, tache=""):
            res = verdict(texte) if agent in ("controleur", "ceo") else None
            note_msg = ""
            if agent == "controleur":
                note = notation.extraire_note(texte)
                if note and not note.get("contre_controle"):
                    r = notation.enregistrer_controle(note)
                    if r:
                        note_msg = f" · {r[0]} {r[1]:+d} Elo"
            elif agent == "ceo" and res == "valide":
                notation.enregistrer_ceo(True)

            def maj(d):
                e = d["agents"].setdefault(agent, {})
                e.update({"etat": "termine", "depuis": now_iso(), "resultat": res})
                label = {"valide": "VALIDÉ", "refuse": "REFUSÉ"}.get(res, "terminé")
                log_event(d, agent, f"{label} : {e.get('tache', tache)}{note_msg}")
            update_status(maj)

        raw_prompt = str(payload.get("prompt", ""))
        if event == "UserPromptSubmit" and "<task-notification>" in raw_prompt:
            # Fin d'un agent lancé en arrière-plan : on retrouve qui c'était et on lit son résultat.
            taches = read_json(taches_path, {})
            for bloc in raw_prompt.split("<task-notification>")[1:]:
                m = ID_RE.search(bloc)
                agent = taches.pop(m.group(1), None) if m else None
                if not agent:
                    continue
                f = FICHIER_RE.search(bloc)
                texte = bloc + "\n" + (lire_sortie(f.group(1)) if f else "")
                st = STATUT_RE.search(bloc)
                if st and st.group(1).strip().lower() in ("failed", "killed", "error"):
                    texte += "\n(échec de l'agent)"
                fin_agent(agent, texte)
            write_json(taches_path, taches)
        elif event == "UserPromptSubmit":
            prompt = short(raw_prompt, 160)
            if prompt and not prompt.startswith(("/", "<", "MODE RÉUNION")):
                def maj(d):
                    d["mission"] = {"demande": prompt, "debut": now_iso()}
                    log_event(d, "marwan", f"Nouvelle demande : {prompt}")
                update_status(maj)

        elif event in ("PreToolUse", "PostToolUse") and tool in ("Task", "Agent"):
            agent = str(tinput.get("subagent_type") or "general-purpose").strip().lower()
            tache = short(tinput.get("description") or tinput.get("prompt") or "")
            if event == "PreToolUse":
                if payload.get("tool_use_id"):
                    taches = read_json(taches_path, {})
                    taches[payload["tool_use_id"]] = agent
                    write_json(taches_path, dict(list(taches.items())[-200:]))

                def maj(d):
                    e = d["agents"].setdefault(agent, {})
                    e.update({"etat": "travaille", "tache": tache, "depuis": now_iso(), "resultat": None})
                    log_event(d, agent, f"commence : {tache}")
                update_status(maj)
            else:
                texte = texte_reponse(payload.get("tool_response"))
                if en_arriere_plan(tinput, texte):
                    pass  # l'agent continue en arrière-plan : il reste « au travail » jusqu'à sa notification
                else:
                    taches = read_json(taches_path, {})
                    if taches.pop(payload.get("tool_use_id", ""), None):
                        write_json(taches_path, taches)
                    fin_agent(agent, texte, tache)

        elif event == "Stop":
            def maj(d):
                for e in d["agents"].values():
                    if e.get("etat") == "travaille":
                        e.update({"etat": "termine", "depuis": now_iso()})
                if d.get("mission"):
                    d["mission"]["fin"] = now_iso()
            update_status(maj)
    except Exception:
        try:
            log = base / "bureau" / "hook.log"
            with log.open("a", encoding="utf-8") as fh:
                fh.write(f"[{datetime.now(timezone.utc).isoformat()}] {payload.get('hook_event_name', '?')}\n"
                         f"{traceback.format_exc()}\n")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
