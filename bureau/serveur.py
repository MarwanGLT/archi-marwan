#!/usr/bin/env python3
"""Serveur local du bureau du QG : page, statut en direct, chats, réunions, notation.

Usage (depuis la racine d'archi-marwan) :
    python bureau/serveur.py              # http://localhost:8765
    python bureau/serveur.py --port 9000 --no-open -v
"""

import argparse
import json
import os
import logging
import re
import sys
import threading
import uuid
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import claude_runner  # noqa: E402
import notation  # noqa: E402
from qglib import (BUREAU, CONVS, RACINE, agent_ids, load_config, load_status, log_event,  # noqa: E402
                   now_iso, read_json, short, update_status, write_json)

LOG = logging.getLogger("bureau")
PORT_DEFAUT = 8765
MAX_CORPS = 64 * 1024
CONV_RE = re.compile(r"^[a-z0-9-]{1,40}$")
MODELES = {"sonnet", "haiku", "opus"}
_conv_locks = {}
_reunion = {"thread": None, "stop": False}
_activite = {"t": __import__("time").time()}
_arret = {"t": 0.0}


def derniere_activite():
    return _activite["t"]


# ---------------------------------------------------------------- utilitaires

def compter_missions():
    def dossiers(base):
        return sum(1 for p in base.iterdir() if p.is_dir()) if base.is_dir() else 0
    archives = RACINE / "archives"
    total = sum(dossiers(p) for p in archives.iterdir() if p.is_dir()) if archives.is_dir() else 0
    return {"archivees": total, "en_cours": dossiers(RACINE / "travaux" / "en-cours")}


def conv_path(cid):
    return CONVS / f"{cid}.json"


def charger_conv(cid):
    return read_json(conv_path(cid), {"id": cid, "session_id": None, "messages": [], "en_cours": False})


def extraire_json(texte):
    """Dernier objet JSON équilibré trouvé dans un texte."""
    fin = texte.rfind("}")
    while fin != -1:
        prof = 0
        for i in range(fin, -1, -1):
            c = texte[i]
            if c == "}":
                prof += 1
            elif c == "{":
                prof -= 1
                if prof == 0:
                    try:
                        return json.loads(texte[i:fin + 1])
                    except json.JSONDecodeError:
                        break
        fin = texte.rfind("}", 0, fin)
    return None


def prenom(aid):
    for a in load_config()["agents"]:
        if a["id"] == aid:
            return a["prenom"]
    return aid



# ---------------------------------------------------------------- archives

ARCHIVES = RACINE / "archives"


def lister_archives():
    out = []
    if not ARCHIVES.is_dir():
        return out
    for pole in sorted(p for p in ARCHIVES.iterdir() if p.is_dir()):
        for m in (d for d in pole.iterdir() if d.is_dir()):
            fichiers = sorted(f.name for f in m.glob("*.md"))
            final = m / "livrable-final.md"
            titre, tours = m.name, 0
            if final.exists():
                for ligne in final.read_text(encoding="utf-8", errors="replace").splitlines():
                    if ligne.startswith("# "):
                        titre = ligne[2:].strip()
                        break
            tours = max([int(x) for f in fichiers for x in __import__("re").findall(r"-v(\d+)\.md$", f)] or [0])
            out.append({"id": m.name, "pole": pole.name, "titre": titre, "final": final.exists(),
                        "fichiers": fichiers, "tours": tours, "date": m.name[:8],
                        "maj": final.stat().st_mtime if final.exists() else m.stat().st_mtime})
    out.sort(key=lambda x: x["id"], reverse=True)
    return out


def chemin_archive(rel):
    p = (ARCHIVES / rel).resolve()
    if ARCHIVES.resolve() not in p.parents:
        raise ValueError("chemin hors archives")
    return p

# ---------------------------------------------------------------- chats

PROMPT_AGENT = """Demande directe de Marwan à l'agent `{aid}` ({prenom}), envoyée depuis le bureau du QG.

Circuit court économique, sans Coordinateur :
1. Lance le sous-agent `{aid}` avec la demande ci-dessous. Il répond court.
2. Lance le sous-agent `controleur` UNE seule fois sur sa réponse (pas de boucle). S'il refuse, corrige toi-même les points listés sans relancer l'agent.
3. Ne lance ni `ceo` ni `archiviste`, sauf si Marwan demande un livrable à conserver.
4. Réponds à Marwan au nom de {prenom}, sans préambule : la réponse utile en 10 lignes maximum.

Demande de Marwan :
{message}"""

PROMPT_QG = """Message de Marwan envoyé depuis le chat général du bureau du QG.
Si c'est une demande de travail, applique le pipeline complet de CLAUDE.md. Si c'est une simple question, réponds directement.
Termine par une réponse courte à Marwan (10 lignes maximum) et le chemin du livrable final s'il y en a un.

Message :
{message}"""

PROMPT_CONTRE = """Contre-contrôle à l'aveugle demandé par le bureau du QG.
Lance le sous-agent `controleur` sur le fichier `{fichier}` (livrable de l'agent `{agent}`).
Dis-lui que c'est un contre-contrôle à l'aveugle : il ne doit pas lire les contrôles précédents de ce livrable, et sa ligne NOTE_JSON doit contenir "contre_controle": true.
Réponds uniquement avec la ligne NOTE_JSON qu'il a produite."""


def lancer_chat(cid, message):
    lock = _conv_locks.setdefault(cid, threading.Lock())
    if not lock.acquire(blocking=False):
        return False, "Une demande est déjà en cours dans cette conversation."
    conv = charger_conv(cid)
    debut = now_iso()
    conv["messages"].append({"role": "marwan", "texte": message, "t": debut})
    conv["en_cours"] = True
    write_json(conv_path(cid), conv)

    def tache():
        try:
            if cid == "qg":
                prompt = PROMPT_QG.format(message=message)
            else:
                prompt = PROMPT_AGENT.format(aid=cid, prenom=prenom(cid), message=message)
            update_status(lambda d: log_event(d, "marwan", f"Message à {'tout le QG' if cid == 'qg' else prenom(cid)} : {message}"))
            res = claude_runner.lancer(prompt, f"chat-{cid}", resume=conv.get("session_id"))
            etapes = [e for e in load_status().get("journal", []) if e.get("t", "") >= debut and e.get("agent") != "marwan"]
            etapes.reverse()
            c = charger_conv(cid)
            if res["session_id"]:
                c["session_id"] = res["session_id"]
            arrete = not res["ok"] and __import__("time").time() - _arret["t"] < 30
            c["messages"].append({"role": "ceo" if cid == "qg" else cid,
                                  "texte": res["texte"] if res["ok"] else ("Travail arrêté par Marwan." if arrete else f"Erreur : {res['erreur']}"),
                                  "t": now_iso(), "etapes": [short(f"{prenom(e['agent'])} : {e['msg']}", 120) for e in etapes][-12:],
                                  "tokens": res["tokens"], "erreur": not res["ok"]})
            c["en_cours"] = False
            write_json(conv_path(cid), c)
            verifier_contre_controle()
        except Exception:  # le chat ne doit jamais faire tomber le serveur
            LOG.exception("Erreur dans le chat %s", cid)
            c = charger_conv(cid)
            c["en_cours"] = False
            c["messages"].append({"role": "qg", "texte": "Erreur interne du bureau, voir le terminal.", "t": now_iso(), "erreur": True})
            write_json(conv_path(cid), c)
        finally:
            lock.release()

    threading.Thread(target=tache, daemon=True, name=f"chat-{cid}").start()
    return True, None


def arreter_chat(cid, attente_s=15):
    """Arrête la demande en cours d'une conversation et attend que la place se libère."""
    import time
    _arret["t"] = time.time()
    claude_runner.arreter(f"chat-{cid}")
    lock = _conv_locks.get(cid)
    fin = time.time() + attente_s
    while lock and lock.locked() and time.time() < fin:
        time.sleep(0.2)
    c = charger_conv(cid)
    if c.get("en_cours") and not (lock and lock.locked()):
        c["en_cours"] = False
        write_json(conv_path(cid), c)

    def maj(d):
        for e in d.get("agents", {}).values():
            if e.get("etat") == "travaille":
                e.update({"etat": "repos", "tache": "", "depuis": now_iso()})
        log_event(d, "marwan", f"Demande arrêtée dans le chat {'QG' if cid == 'qg' else prenom(cid)}")
    update_status(maj)
    return not (lock and lock.locked())


def verifier_contre_controle():
    data = notation.charger()
    if not notation.contre_controle_du(data["valides"]) or not data["a_contre_controler"]:
        return
    if data.get("dernier_cc") == data["valides"]:
        return
    data["dernier_cc"] = data["valides"]
    write_json(notation.NOTES, data)
    import random
    cible = random.choice(data["a_contre_controler"])

    def tache():
        res = claude_runner.lancer(PROMPT_CONTRE.format(fichier=cible["fichier"], agent=cible["agent"]), "contre-controle")
        note = notation.extraire_note(res["texte"])
        if note:
            ecart = notation.enregistrer_contre_controle(cible, note)
            update_status(lambda d: log_event(d, "controleur", f"Contre-contrôle à l'aveugle de {cible['agent']} : écart {ecart:+.1f}"))

    threading.Thread(target=tache, daemon=True, name="contre-controle").start()


# ---------------------------------------------------------------- réunions

PROMPT_TOUR = """MODE RÉUNION DU QG. Pour cet appel, n'applique PAS le pipeline de CLAUDE.md.

Projet discuté : {sujet}
Résumé de Victor au tour précédent : {resume}
Points encore ouverts : {points}
Interventions de Marwan pendant la réunion : {interventions}

Tour {tour} sur {max_tours}. Lance EN PARALLÈLE, avec l'outil Task et le paramètre model="{modele}", les sous-agents suivants : {participants}.
Consigne identique pour chacun :
"Réunion du QG sur le projet ci-dessus. Donne ton avis d'expert de ton pôle en 150 mots maximum. {web}
Si tu reprends un point ouvert, dis clairement si tu es d'accord. Termine par deux lignes :
POSITION: D_ACCORD | DESACCORD | AJUSTE
POINT: <le point de désaccord en une phrase, ou aucun>"

Ensuite lance le sous-agent `ceo` (model="sonnet") avec tous les avis. Victor anime : il résume le tour en 10 lignes maximum et liste les désaccords restants.

Réponds UNIQUEMENT avec ce JSON, sans texte autour :
{{"avis":[{{"agent":"<id>","texte":"<avis résumé en 2 phrases>","position":"D_ACCORD|DESACCORD|AJUSTE"}}],
"resume":"<résumé de Victor>","points":[{{"texte":"<point ouvert>","agents":["<id>"]}}],
"concernes":["<ids des agents qui doivent reparler au tour suivant>"],"consensus":true|false}}"""

PROMPT_SYNTHESE = """MODE RÉUNION DU QG, clôture. N'applique pas le pipeline de CLAUDE.md pour cet appel.
Projet : {sujet}
Dernier résumé de Victor : {resume}
Points restés ouverts : {points}
Raison de la clôture : {raison}

1. Crée le dossier travaux/reunions/{rid}/ et écris-y fil.md avec ce résumé.
2. Lance le sous-agent `ceo` (model="sonnet") : il rédige travaux/reunions/{rid}/plan-final.md, plan d'action impeccable qui tranche chaque point ouvert et cite qui a dit quoi.
3. Lance le sous-agent `controleur` sur ce plan (2 tours maximum).
4. Déplace le dossier dans archives/divers/ et lance `archiviste`.
Réponds avec le plan final en 15 lignes maximum et son chemin."""


def etat_reunion(**kw):
    def maj(d):
        r = d.get("reunion") or {}
        r.update(kw)
        d["reunion"] = r
    update_status(maj)


def lancer_reunion(sujet, modele, plafond):
    if _reunion["thread"] and _reunion["thread"].is_alive():
        return False, "Une réunion est déjà en cours."
    ids = agent_ids()
    rid = now_iso()[:16].replace(":", "").replace("-", "") + "-reunion"
    _reunion["stop"] = False

    def init(d):
        d["reunion"] = {"active": True, "id": rid, "sujet": sujet, "tour": 0, "max_tours": 3, "modele": modele,
                        "plafond": plafond, "tokens": 0, "consensus": 0, "total": len(ids), "resume": "",
                        "points": [], "fil": [], "parlent": ids, "phase": "convocation", "debut": now_iso()}
        log_event(d, "ceo", f"Réunion convoquée : {sujet}")
    update_status(init)

    def tache():
        resume, points, participants, tokens = "aucun (premier tour)", [], ids, 0
        raison = "consensus atteint"
        try:
            for tour in range(1, 4):
                if _reunion["stop"]:
                    raison = "réunion arrêtée par Marwan"
                    break
                etat_reunion(tour=tour, parlent=participants, phase="discussion")
                web = "Pas de recherche web." if tour > 1 else \
                    "Seuls finance et juridique peuvent faire une recherche web rapide ; les autres n'en font pas."
                prompt = PROMPT_TOUR.format(sujet=sujet, resume=resume, tour=tour, max_tours=3, modele=modele,
                                            participants=", ".join(participants), web=web,
                                            points="; ".join(p.get("texte", "") for p in points) or "aucun",
                                            interventions=" | ".join((load_status().get("reunion") or {}).get("interventions", [])) or "aucune")
                res = claude_runner.lancer(prompt, "reunion-stop")
                tokens += res["tokens"]
                if not res["ok"]:
                    raison = "réunion arrêtée par Marwan" if _reunion["stop"] else f"erreur : {res['erreur']}"
                    break
                data = extraire_json(res["texte"]) or {}
                avis = [a for a in data.get("avis", []) if isinstance(a, dict)]
                points = [p for p in data.get("points", []) if isinstance(p, dict)]
                resume = data.get("resume") or resume
                concernes = [c for c in data.get("concernes", []) if c in ids]
                accord = len(ids) - len({a for p in points for a in p.get("agents", []) if a in ids})

                def maj(d, avis=avis, tour=tour, accord=accord):
                    r = d["reunion"]
                    r["fil"] = ([{"tour": tour, "agent": a.get("agent"), "texte": short(a.get("texte"), 260),
                                  "position": a.get("position", "")} for a in avis] + r.get("fil", []))[:80]
                    r.update(resume=resume, points=points, consensus=accord, tokens=tokens)
                    log_event(d, "ceo", f"Réunion, tour {tour} : {accord}/{len(ids)} d'accord")
                update_status(maj)
                if data.get("consensus") or not points:
                    raison = "consensus atteint"
                    break
                if tokens >= plafond:
                    raison = f"plafond de {plafond // 1000} k tokens atteint"
                    break
                participants = concernes or sorted({a for p in points for a in p.get("agents", []) if a in ids}) or ids
                if tour == 5:
                    raison = "5 tours atteints sans consensus complet"
            if not _reunion["stop"]:
                etat_reunion(phase="synthese", parlent=["ceo", "controleur", "archiviste"])
                res = claude_runner.lancer(PROMPT_SYNTHESE.format(sujet=sujet, resume=resume, rid=rid, raison=raison,
                                                                  points="; ".join(p.get("texte", "") for p in points) or "aucun"),
                                           "reunion-stop")
                tokens += res["tokens"]
                plan = res["texte"] if res["ok"] else f"Synthèse impossible : {res['erreur']}"
            else:
                plan = "Réunion arrêtée avant la synthèse."
            conv = charger_conv("qg")
            conv["messages"].append({"role": "ceo", "texte": f"Compte rendu de réunion ({raison}).\n\n{plan}",
                                     "t": now_iso(), "tokens": tokens, "etapes": [f"Réunion : {sujet}"]})
            write_json(conv_path("qg"), conv)
        except Exception:
            LOG.exception("Erreur pendant la réunion")
            raison = "erreur interne du bureau"
        finally:
            def fin(d):
                r = d.get("reunion") or {}
                r.update(active=False, phase="terminee", raison=raison, tokens=tokens, fin=now_iso())
                d["reunion"] = r
                log_event(d, "ceo", f"Réunion terminée : {raison}")
            update_status(fin)

    _reunion["thread"] = threading.Thread(target=tache, daemon=True, name="reunion")
    _reunion["thread"].start()
    return True, None


def tout_arreter():
    """Bouton d'arrêt général : réunion, chats, contre-contrôles, et remise des agents au repos."""
    import time
    _arret["t"] = time.time()
    _reunion["stop"] = True
    n = claude_runner.arreter_tout()

    def maj(d):
        for e in d.get("agents", {}).values():
            if e.get("etat") == "travaille":
                e.update({"etat": "repos", "tache": "", "resultat": None, "depuis": now_iso()})
        if d.get("mission") and not d["mission"].get("fin"):
            d["mission"]["fin"] = now_iso()
        log_event(d, "marwan", f"Arrêt général : {n} travail(aux) stoppé(s)")
    update_status(maj)
    for p in CONVS.glob("*.json"):
        c = read_json(p, {})
        if c.get("en_cours") and not _conv_locks.get(p.stem, threading.Lock()).locked():
            c["en_cours"] = False
            write_json(p, c)
    return {"ok": True, "arretes": n}


def arreter_reunion():
    _reunion["stop"] = True
    claude_runner.arreter("reunion-stop")
    return True


# ---------------------------------------------------------------- HTTP

class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json; charset=utf-8"):
        if isinstance(body, (dict, list)):
            body = json.dumps(body, ensure_ascii=False).encode("utf-8")
        elif isinstance(body, str):
            body = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _corps(self):
        n = int(self.headers.get("Content-Length", 0) or 0)
        if n <= 0 or n > MAX_CORPS:
            raise ValueError("corps vide ou trop gros")
        return json.loads(self.rfile.read(n).decode("utf-8"))

    def do_GET(self):
        try:
            route = self.path.split("?", 1)[0]
            if route in ("/", "/index.html"):
                self._send(200, (BUREAU / "index.html").read_bytes(), "text/html; charset=utf-8")
            elif route == "/icone.png" and (BUREAU / "icone.png").exists():
                self._send(200, (BUREAU / "icone.png").read_bytes(), "image/png")
            elif route == "/status.json":
                _activite["t"] = __import__("time").time()
                data = load_status()
                data["missions"] = compter_missions()
                data["classement"] = notation.classement()
                data["chats_en_cours"] = [p.stem for p in CONVS.glob("*.json") if read_json(p, {}).get("en_cours")] if CONVS.is_dir() else []
                data["processus"] = len(claude_runner.en_cours())
                self._send(200, data)
            elif route == "/api/config":
                self._send(200, load_config())
            elif route == "/api/archives":
                self._send(200, lister_archives())
            elif route == "/api/archives/fichier":
                from urllib.parse import parse_qs, urlparse
                rel = parse_qs(urlparse(self.path).query).get("p", [""])[0]
                try:
                    p = chemin_archive(rel)
                except ValueError:
                    return self._send(400, {"erreur": "chemin invalide"})
                if p.suffix != ".md" or not p.is_file():
                    return self._send(404, {"erreur": "introuvable"})
                self._send(200, {"texte": p.read_text(encoding="utf-8", errors="replace")})
            elif route.startswith("/api/chat/"):
                cid = route.rsplit("/", 1)[-1]
                if not CONV_RE.match(cid):
                    return self._send(400, {"erreur": "conversation invalide"})
                self._send(200, charger_conv(cid))
            else:
                self._send(404, {"erreur": "introuvable"})
        except Exception:
            LOG.exception("GET %s", self.path)
            self._send(500, {"erreur": "erreur serveur"})

    def do_POST(self):
        try:
            if self.headers.get("Origin") not in (None, "null") and "localhost" not in self.headers.get("Origin", "") \
                    and "127.0.0.1" not in self.headers.get("Origin", ""):
                return self._send(403, {"erreur": "origine refusée"})
            route = self.path.split("?", 1)[0]
            corps = self._corps()
            if route == "/api/archives/ouvrir":
                try:
                    p = chemin_archive(str(corps.get("p", "")))
                except ValueError:
                    return self._send(400, {"erreur": "chemin invalide"})
                if not p.exists():
                    return self._send(404, {"erreur": "introuvable"})
                if os.name == "nt":
                    os.startfile(str(p if p.is_dir() else p.parent))
                return self._send(200, {"ok": True})
            if route == "/api/chat":
                cid, msg = str(corps.get("conv", "")), str(corps.get("message", "")).strip()
                if not CONV_RE.match(cid) or (cid != "qg" and cid not in agent_ids()):
                    return self._send(400, {"erreur": "conversation inconnue"})
                if not msg or len(msg) > 8000:
                    return self._send(400, {"erreur": "message vide ou trop long"})
                if corps.get("remplacer"):
                    arreter_chat(cid)
                ok, err = lancer_chat(cid, msg)
                self._send(200 if ok else 409, {"ok": ok, "erreur": err, "occupe": not ok})
            elif route == "/api/chat/stop":
                cid = str(corps.get("conv", ""))
                if not CONV_RE.match(cid):
                    return self._send(400, {"erreur": "conversation invalide"})
                self._send(200, {"ok": arreter_chat(cid)})
            elif route == "/api/reunion":
                sujet = str(corps.get("sujet", "")).strip()
                modele = str(corps.get("modele", "sonnet")).lower()
                plafond = int(corps.get("plafond", 200_000))
                if not sujet or len(sujet) > 4000:
                    return self._send(400, {"erreur": "décris le projet"})
                if modele not in MODELES or not 50_000 <= plafond <= 5_000_000:
                    return self._send(400, {"erreur": "réglages invalides"})
                ok, err = lancer_reunion(sujet, modele, plafond)
                self._send(200 if ok else 409, {"ok": ok, "erreur": err})
            elif route == "/api/reunion/intervenir":
                texte = short(corps.get("texte", ""), 600)
                if not texte:
                    return self._send(400, {"erreur": "texte vide"})
                def maj(d):
                    r = d.get("reunion") or {}
                    if not r.get("active"):
                        return False
                    r.setdefault("interventions", []).append(texte)
                    r["fil"] = [{"tour": r.get("tour", 0), "agent": "marwan", "texte": texte, "position": ""}] + r.get("fil", [])
                    log_event(d, "marwan", f"Intervention en réunion : {texte}")
                    return True
                ok = update_status(maj)
                self._send(200 if ok else 409, {"ok": bool(ok), "erreur": None if ok else "aucune réunion en cours"})
            elif route == "/api/stop-tout":
                self._send(200, tout_arreter())
            elif route == "/api/reunion/stop":
                self._send(200, {"ok": arreter_reunion()})
            elif route == "/api/signaler":
                agent, raison = str(corps.get("agent", "")), short(corps.get("raison", ""), 200)
                if agent not in agent_ids():
                    return self._send(400, {"erreur": "agent inconnu"})
                touches = notation.signaler(agent, raison)
                update_status(lambda d: log_event(d, "marwan", f"Problème signalé sur {prenom(agent)} : {raison or 'sans détail'}"))
                self._send(200, {"ok": True, "deltas": touches})
            else:
                self._send(404, {"erreur": "introuvable"})
        except (ValueError, json.JSONDecodeError) as exc:
            self._send(400, {"erreur": f"requête invalide : {exc}"})
        except Exception:
            LOG.exception("POST %s", self.path)
            self._send(500, {"erreur": "erreur serveur"})

    def log_message(self, fmt, *args):
        LOG.debug("%s - %s", self.address_string(), fmt % args)


def creer_serveur(port=PORT_DEFAUT, hote="127.0.0.1"):
    CONVS.mkdir(parents=True, exist_ok=True)
    srv = ThreadingHTTPServer((hote, port), Handler)
    srv.daemon_threads = True
    return srv


def main():
    p = argparse.ArgumentParser(description="Serveur local du bureau du QG")
    p.add_argument("--port", type=int, default=PORT_DEFAUT)
    p.add_argument("--no-open", action="store_true", help="Ne pas ouvrir le navigateur")
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args()
    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(asctime)s %(levelname)s %(message)s", datefmt="%H:%M:%S")
    try:
        srv = creer_serveur(args.port)
    except OSError as exc:
        LOG.error("Port %d occupé (%s). Le bureau tourne peut-être déjà.", args.port, exc)
        return 1
    url = f"http://localhost:{args.port}"
    LOG.info("Bureau du QG : %s  (Ctrl+C pour arrêter)", url)
    if not args.no_open:
        webbrowser.open(url)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        LOG.info("Arrêt du bureau")
    finally:
        srv.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
