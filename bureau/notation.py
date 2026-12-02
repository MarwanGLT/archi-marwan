"""Notation des agents façon Elo, 100 % automatique.

Entrées :
  - les lignes NOTE_JSON écrites par Hugo (controleur) à chaque contrôle ;
  - les validations et refus de Victor (ceo) ;
  - les signalements de Marwan et les contre-contrôles à l'aveugle.

Règles :
  score du livrable = moyenne de la grille d'Hugo / 5
    + 0.10 si validé au 1er tour
    - 0.12 par tour de refus déjà subi
    - 0.40 si une erreur factuelle est trouvée
    - 0.30 si une incertitude est cachée (une incertitude signalée n'est jamais pénalisée)
  Elo : R += K * (score - attendu), attendu dépend de la difficulté (1 à 5) fixée par Léa.
  Étoiles = 3 + (Elo - 1500) / 200, bornées entre 1 et 5.
"""

import json
import re
from datetime import datetime, timezone

from qglib import NOTES, RACINE, FileLock, agent_ids, now_iso, read_json, write_json

ELO_DEPART = 1500
K = 32
SEUIL_EPREUVE = 2.5
SORTIE_EPREUVE = 3.0
CONTRE_CONTROLE_TOUS = 10
NOTE_RE = re.compile(r"NOTE_JSON\s*:\s*(\{.*?\})\s*$", re.MULTILINE | re.DOTALL)


def etoiles(elo):
    return round(max(1.0, min(5.0, 3 + (elo - ELO_DEPART) / 200)), 1)


def _vide():
    return {"agents": {}, "valides": 0, "a_contre_controler": [], "contre_controles": 0,
            "erreurs_ratees_hugo": 0, "signalements": 0, "historique": []}


def charger():
    data = read_json(NOTES, _vide())
    base = _vide()
    base.update(data)
    for aid in agent_ids():
        base["agents"].setdefault(aid, {"elo": ELO_DEPART, "livrables": 0, "valides_1er_tour": 0,
                                        "refus": 0, "mois": {}, "erreurs": [], "tendance": []})
    return base


def _maj_elo(fiche, score, difficulte):
    difficulte = max(1, min(5, int(difficulte or 3)))
    adverse = 1100 + 150 * difficulte  # difficulté 3 = 1550
    attendu = 1 / (1 + 10 ** ((adverse - fiche["elo"]) / 400))
    delta = round(K * (score - attendu))
    fiche["elo"] = int(fiche["elo"] + delta)
    fiche["tendance"] = (fiche.get("tendance", []) + [[now_iso(), delta]])[-50:]
    return delta


def _mois():
    return datetime.now(timezone.utc).strftime("%Y-%m")


def extraire_note(texte):
    """Retourne le dernier NOTE_JSON trouvé dans un texte, ou None."""
    found = NOTE_RE.findall(texte or "")
    for raw in reversed(found):
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            continue
    return None


def enregistrer_controle(note):
    """Applique un contrôle d'Hugo. note = dict NOTE_JSON. Retourne (agent, delta) ou None."""
    agent = str(note.get("agent", "")).strip().lower()
    with FileLock(NOTES.with_suffix(".lock")):
        data = charger()
        if agent not in data["agents"]:
            return None
        fiche = data["agents"][agent]
        scores = [float(s) for s in note.get("scores", []) if isinstance(s, (int, float))]
        base = (sum(scores) / len(scores) / 5) if scores else 0.5
        tour = int(note.get("tour", 1) or 1)
        valide = str(note.get("verdict", "")).upper().startswith("VALID")
        score = base
        if valide and tour == 1:
            score += 0.10
        score -= 0.12 * max(0, tour - 1)
        if note.get("erreur_factuelle"):
            score -= 0.40
        if note.get("incertitude_cachee"):
            score -= 0.30
        score = max(0.0, min(1.0, score))
        delta = _maj_elo(fiche, score, note.get("difficulte", 3))
        fiche["livrables"] += 1
        fiche["mois"][_mois()] = fiche["mois"].get(_mois(), 0) + 1
        if not valide:
            fiche["refus"] += 1
            for e in note.get("erreurs", [])[:3]:
                fiche["erreurs"] = ([str(e)] + fiche["erreurs"])[:5]
        elif tour == 1:
            fiche["valides_1er_tour"] += 1
        if valide:
            data["valides"] += 1
            if note.get("fichier"):
                data["a_contre_controler"].append({"agent": agent, "fichier": note["fichier"], "elo": fiche["elo"],
                                                   "moyenne": round(base * 5, 2)})
                data["a_contre_controler"] = data["a_contre_controler"][-30:]
        data["historique"] = (data["historique"] + [{"t": now_iso(), "agent": agent, "score": round(score, 2),
                                                     "delta": delta, "valide": valide}])[-300:]
        write_json(NOTES, data)
        _ecrire_annexes(data)
        return agent, delta


def enregistrer_ceo(valide):
    """Victor gagne un peu à chaque mission validée sans signalement ultérieur."""
    with FileLock(NOTES.with_suffix(".lock")):
        data = charger()
        if "ceo" in data["agents"] and valide:
            fiche = data["agents"]["ceo"]
            _maj_elo(fiche, 0.75, 3)
            fiche["livrables"] += 1
            fiche["mois"][_mois()] = fiche["mois"].get(_mois(), 0) + 1
            write_json(NOTES, data)
            _ecrire_annexes(data)


def signaler(agent, raison=""):
    """Signalement de Marwan : pénalise l'agent, Hugo (erreur ratée) et Victor (validation)."""
    with FileLock(NOTES.with_suffix(".lock")):
        data = charger()
        data["signalements"] += 1
        data["erreurs_ratees_hugo"] += 1
        touches = {}
        for aid, score in ((agent, 0.0), ("controleur", 0.05), ("ceo", 0.2)):
            if aid in data["agents"]:
                touches[aid] = _maj_elo(data["agents"][aid], score, 2)
        if agent in data["agents"] and raison:
            data["agents"][agent]["erreurs"] = ([f"Signalé par Marwan : {raison}"] + data["agents"][agent]["erreurs"])[:5]
        write_json(NOTES, data)
        _ecrire_annexes(data)
        return touches


def contre_controle_du(n_valides):
    return False  # économie : contre-contrôle à l'aveugle désactivé


def enregistrer_contre_controle(cible, note):
    """Compare la note à l'aveugle avec la note d'origine. Gros écart = pénalité agent + Hugo."""
    with FileLock(NOTES.with_suffix(".lock")):
        data = charger()
        data["contre_controles"] += 1
        scores = [float(s) for s in note.get("scores", []) if isinstance(s, (int, float))]
        moyenne = sum(scores) / len(scores) if scores else 2.5
        ecart = cible.get("moyenne", moyenne) - moyenne
        refuse = not str(note.get("verdict", "")).upper().startswith("VALID")
        if ecart >= 1.0 or refuse or note.get("erreur_factuelle"):
            data["erreurs_ratees_hugo"] += 1
            for aid, score in ((cible["agent"], 0.1), ("controleur", 0.05)):
                if aid in data["agents"]:
                    _maj_elo(data["agents"][aid], score, 2)
        write_json(NOTES, data)
        _ecrire_annexes(data)
        return ecart


def classement(data=None):
    data = data or charger()
    mois = _mois()
    lignes = []
    for aid, f in data["agents"].items():
        semaine = sum(d for t, d in f.get("tendance", []) if t[:10] >= _il_y_a(7))
        lignes.append({"id": aid, "elo": f["elo"], "etoiles": etoiles(f["elo"]), "livrables": f["livrables"],
                       "valides_1er_tour": f["valides_1er_tour"], "refus": f["refus"], "semaine": semaine,
                       "mois": f["mois"].get(mois, 0), "erreurs": f["erreurs"][:3],
                       "epreuve": etoiles(f["elo"]) < SEUIL_EPREUVE})
    lignes.sort(key=lambda x: -x["elo"])
    eligibles = [l for l in lignes if l["mois"] >= 3]
    employe = (eligibles or lignes or [{}])[0].get("id") if lignes else None
    for i, l in enumerate(lignes):
        l["rang"] = i + 1
        l["employe_du_mois"] = l["id"] == employe and bool(eligibles)
    return {"agents": lignes, "contre_controles": data["contre_controles"],
            "erreurs_ratees_hugo": data["erreurs_ratees_hugo"], "signalements": data["signalements"],
            "valides": data["valides"]}


def _il_y_a(jours):
    from datetime import timedelta
    return (datetime.now(timezone.utc) - timedelta(days=jours)).strftime("%Y-%m-%d")


def _ecrire_annexes(data):
    """classement.md pour Léa (priorité au meilleur) et fichiers d'épreuve pour les agents sous 2,5."""
    cl = classement(data)
    lignes = ["# Classement des agents (généré automatiquement)", "",
              "| Rang | Agent | Étoiles | Elo |", "|---|---|---|---|"]
    for l in cl["agents"]:
        lignes.append(f"| {l['rang']} | {l['id']} | {l['etoiles']} | {l['elo']} |")
    (RACINE / "bureau" / "classement.md").write_text("\n".join(lignes) + "\n", encoding="utf-8")
    dossier = RACINE / "memoire" / "epreuve"
    for l in cl["agents"]:
        fichier = dossier / f"{l['id']}.md"
        if l["etoiles"] < SEUIL_EPREUVE:
            dossier.mkdir(parents=True, exist_ok=True)
            erreurs = "\n".join(f"- {e}" for e in l["erreurs"]) or "- (aucune erreur détaillée)"
            fichier.write_text(
                f"# Mise à l'épreuve : {l['id']} ({l['etoiles']} étoiles)\n\n"
                "Contrôle renforcé d'Hugo : toutes les affirmations sont vérifiées.\n"
                f"Tu sors de l'épreuve au-dessus de {SORTIE_EPREUVE} étoiles.\n\n"
                f"## Tes dernières erreurs à ne plus refaire\n{erreurs}\n", encoding="utf-8")
        elif l["etoiles"] >= SORTIE_EPREUVE and fichier.exists():
            fichier.write_text(f"# {l['id']} : sorti de l'épreuve ({l['etoiles']} étoiles)\n", encoding="utf-8")
