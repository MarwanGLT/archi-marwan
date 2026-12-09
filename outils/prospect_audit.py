#!/usr/bin/env python3
"""
prospect_audit.py - Pre-audit de sites web + brouillons de prospection.

Entree : CSV (colonnes url, nom, ville, email ; seule url est obligatoire)
         ou TXT (une URL par ligne, # pour commenter).
Sortie : rapports Markdown, brouillons de messages, synthese CSV, donnees JSON.
Les messages restent des brouillons : rien n'est envoye.
"""

import argparse
import csv
import json
import logging
import os
import re
import socket
import ssl
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urljoin, urlparse

import requests
import urllib3
from bs4 import BeautifulSoup

try:
    import anthropic
except ImportError:
    anthropic = None

LOG = logging.getLogger("prospect_audit")
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0 Safari/537.36 ProspectAudit/1.0"
)
OPT_OUT = "Si vous ne souhaitez plus recevoir de messages de ma part, repondez simplement STOP."
SEVERITY_WEIGHT = {"haute": 15, "moyenne": 7, "basse": 3}
SEVERITY_ORDER = {"haute": 0, "moyenne": 1, "basse": 2}
COPYRIGHT_RE = re.compile(r"(?:©|&copy;|\(c\)|copyright)\s*(?:\d{4}\s*[-–]\s*)?(20\d{2})", re.I)
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


# ---------------------------------------------------------------- utilitaires

def setup_logging(out_dir: Path, verbose: bool, debug: bool) -> None:
    level = logging.DEBUG if debug else (logging.INFO if verbose else logging.WARNING)
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(message)s", "%H:%M:%S")
    LOG.setLevel(logging.DEBUG)
    console = logging.StreamHandler(sys.stderr)
    console.setLevel(level)
    console.setFormatter(fmt)
    file_handler = logging.FileHandler(out_dir / "audit.log", encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(fmt)
    LOG.addHandler(console)
    LOG.addHandler(file_handler)


def normalize_url(raw: str) -> str:
    raw = raw.strip()
    if not raw:
        raise ValueError("URL vide")
    if not re.match(r"^https?://", raw, re.I):
        raw = "https://" + raw
    parsed = urlparse(raw)
    if not parsed.netloc or "." not in parsed.netloc:
        raise ValueError(f"URL invalide : {raw}")
    return raw


def slugify(text: str) -> str:
    text = re.sub(r"^www\.", "", text.lower())
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")[:60] or "site"


def read_targets(path: Path) -> list:
    if not path.exists():
        raise FileNotFoundError(f"Fichier introuvable : {path}")
    targets = []
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as f:
            sample = f.read(4096)
            f.seek(0)
            try:
                dialect = csv.Sniffer().sniff(sample, delimiters=",;\t")
            except csv.Error:
                dialect = csv.excel
            reader = csv.DictReader(f, dialect=dialect)
            if not reader.fieldnames:
                raise ValueError("CSV sans en-tete")
            fields = {name.strip().lower(): name for name in reader.fieldnames}
            if "url" not in fields:
                raise ValueError("Le CSV doit avoir une colonne 'url'")
            for row in reader:
                def get(key):
                    col = fields.get(key)
                    return (row.get(col) or "").strip() if col else ""
                if get("url"):
                    targets.append({"url": get("url"), "nom": get("nom"),
                                    "ville": get("ville"), "email": get("email")})
    else:
        for line in path.read_text(encoding="utf-8-sig").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                targets.append({"url": line, "nom": "", "ville": "", "email": ""})
    return targets


# ---------------------------------------------------------------- verifications

def ssl_days_left(host: str, timeout: float):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=timeout) as sock:
        with ctx.wrap_socket(sock, server_hostname=host) as tls:
            cert = tls.getpeercert()
    expires = ssl.cert_time_to_seconds(cert["notAfter"])
    return int((expires - time.time()) // 86400)


def fetch_home(session: requests.Session, url: str, timeout: float) -> dict:
    """Recupere la page d'accueil en HTTPS, puis en HTTP si besoin."""
    result = {"response": None, "ssl_invalid": False, "error": None}
    host = urlparse(url).netloc
    https_url = f"https://{host}{urlparse(url).path or '/'}"
    try:
        result["response"] = session.get(https_url, timeout=timeout, allow_redirects=True)
        return result
    except requests.exceptions.SSLError as exc:
        LOG.debug("SSL invalide sur %s : %s", host, exc)
        result["ssl_invalid"] = True
        try:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
            result["response"] = session.get(https_url, timeout=timeout, verify=False)
            return result
        except requests.RequestException as exc2:
            LOG.debug("HTTPS sans verification echoue : %s", exc2)
            result["ssl_invalid"] = False  # pas de HTTPS du tout, pas un certificat invalide
    except requests.RequestException as exc:
        LOG.debug("HTTPS echoue sur %s : %s", host, exc)
    try:
        result["response"] = session.get(f"http://{host}/", timeout=timeout, allow_redirects=True)
    except requests.RequestException as exc:
        result["error"] = f"{type(exc).__name__}: {exc}"
    return result


def http_redirects_to_https(session: requests.Session, host: str, timeout: float):
    try:
        resp = session.get(f"http://{host}/", timeout=timeout, allow_redirects=True)
        return urlparse(resp.url).scheme == "https"
    except requests.RequestException:
        return None


def url_ok(session: requests.Session, url: str, timeout: float) -> bool:
    try:
        resp = session.head(url, timeout=timeout, allow_redirects=True)
        if resp.status_code >= 400:
            resp = session.get(url, timeout=timeout, allow_redirects=True, stream=True)
            resp.close()
        return resp.status_code < 400
    except requests.RequestException:
        return False


def audit_site(session: requests.Session, target: dict, args) -> dict:
    url = normalize_url(target["url"])
    host = urlparse(url).netloc
    data = {"url": url, "host": host, "reachable": False,
            "checked_at": datetime.now().isoformat(timespec="seconds")}

    fetched = fetch_home(session, url, args.timeout)
    resp = fetched["response"]
    data["ssl_invalid"] = fetched["ssl_invalid"]
    if resp is None:
        data["error"] = fetched["error"] or "Aucune reponse"
        return data
    if resp.status_code >= 400:
        data["error"] = f"HTTP {resp.status_code}"
        data["status"] = resp.status_code
        return data

    data["reachable"] = True
    data["status"] = resp.status_code
    data["final_url"] = resp.url
    data["https"] = urlparse(resp.url).scheme == "https" and not fetched["ssl_invalid"]
    data["response_time_s"] = round(resp.elapsed.total_seconds(), 2)
    data["page_size_kb"] = round(len(resp.content) / 1024, 1)
    data["http_to_https"] = http_redirects_to_https(session, host, args.timeout)

    if data["https"]:
        try:
            data["ssl_days_left"] = ssl_days_left(urlparse(resp.url).hostname, args.timeout)
        except (OSError, ssl.SSLError, KeyError, ValueError) as exc:
            LOG.debug("Lecture certificat impossible pour %s : %s", host, exc)
            data["ssl_days_left"] = None

    soup = BeautifulSoup(resp.text, "html.parser")
    title = soup.title.get_text(strip=True) if soup.title else ""
    meta_desc = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
    desc = (meta_desc.get("content") or "").strip() if meta_desc else ""
    images = soup.find_all("img")
    text = soup.get_text(" ", strip=True)
    links = soup.find_all("a", href=True)
    hrefs = [(a.get("href") or "").strip() for a in links]
    link_texts = " ".join((a.get_text(" ", strip=True) + " " + (a.get("href") or "")).lower() for a in links)

    data.update({
        "title": title,
        "title_len": len(title),
        "meta_description": desc,
        "meta_description_len": len(desc),
        "h1_count": len(soup.find_all("h1")),
        "viewport": soup.find("meta", attrs={"name": re.compile("^viewport$", re.I)}) is not None,
        "lang": (soup.html.get("lang") if soup.html else None) or "",
        "images_total": len(images),
        "images_no_alt": sum(1 for img in images if not (img.get("alt") or "").strip()),
        "open_graph": soup.find("meta", attrs={"property": re.compile("^og:", re.I)}) is not None,
        "mentions_legales": bool(re.search(r"mentions[\s-]*l[ée]gales|legal|impressum", link_texts)),
        "politique_confidentialite": bool(re.search(
            r"confidentialit|privacy|rgpd|donn[ée]es personnelles|cookies", link_texts)),
        "has_phone": any(h.lower().startswith("tel:") for h in hrefs)
                     or bool(re.search(r"(?:\+33|0)[1-9](?:[\s.-]?\d{2}){4}", text)),
        "has_email": any(h.lower().startswith("mailto:") for h in hrefs) or bool(EMAIL_RE.search(text)),
    })

    generator = soup.find("meta", attrs={"name": re.compile("^generator$", re.I)})
    data["generator"] = (generator.get("content") or "").strip() if generator else ""

    years = [int(y) for y in COPYRIGHT_RE.findall(resp.text)]
    data["copyright_year"] = max(years) if years else None

    for name in ("robots.txt", "sitemap.xml"):
        data[name.replace(".", "_")] = url_ok(session, urljoin(resp.url, "/" + name), args.timeout)

    internal = []
    base_host = urlparse(resp.url).netloc
    for href in hrefs:
        if href.startswith(("#", "mailto:", "tel:", "javascript:")):
            continue
        absolute = urljoin(resp.url, href).split("#")[0]
        if urlparse(absolute).netloc == base_host and absolute not in internal and absolute != resp.url:
            internal.append(absolute)
        if len(internal) >= args.max_links:
            break
    broken = [link for link in internal if not url_ok(session, link, args.timeout)]
    data["links_checked"] = len(internal)
    data["broken_links"] = broken
    return data


def build_issues(data: dict) -> list:
    issues = []

    def add(severity, title, detail):
        issues.append({"severite": severity, "titre": title, "detail": detail})

    if not data.get("reachable"):
        add("haute", "Site inaccessible",
            f"Le site ne repond pas correctement ({data.get('error', 'erreur inconnue')}).")
        return issues

    if data.get("ssl_invalid"):
        add("haute", "Certificat de securite invalide",
            "Les navigateurs affichent un avertissement de securite aux visiteurs.")
    elif not data.get("https"):
        add("haute", "Site non securise (pas de HTTPS)",
            "Chrome affiche 'Non securise' et Google penalise le referencement.")
    if data.get("https") and data.get("http_to_https") is False:
        add("moyenne", "Pas de redirection vers HTTPS",
            "La version http:// reste accessible sans redirection vers la version securisee.")
    days = data.get("ssl_days_left")
    if days is not None and days < 7:  # Let's Encrypt renouvelle a 30 jours : sous 7 jours, le renouvellement a echoue
        add("haute", "Certificat sur le point d'expirer", f"Le certificat expire dans {days} jour(s).")
    wp = re.search(r"wordpress\s+(\d+)\.(\d+)", (data.get("generator") or "").lower())
    if wp and int(wp.group(1)) < 6:
        add("haute", "WordPress obsolete",
            f"Le site tourne sous WordPress {wp.group(1)}.{wp.group(2)}, une version qui ne recoit plus de correctifs de securite.")
    if not data.get("viewport"):
        add("haute", "Site non adapte au mobile",
            "Aucune balise viewport : l'affichage sur telephone est probablement degrade.")
    if not data.get("mentions_legales"):
        add("haute", "Mentions legales introuvables",
            "Aucun lien vers des mentions legales, obligatoires pour un site professionnel en France.")
    if not data.get("politique_confidentialite"):
        add("moyenne", "Pas de politique de confidentialite",
            "Aucun lien vers une politique de confidentialite ou de cookies (RGPD).")
    if data.get("response_time_s", 0) > 3:
        add("moyenne", "Temps de reponse lent", f"Le serveur met {data['response_time_s']} s a repondre.")
    if data.get("page_size_kb", 0) > 3000:
        add("moyenne", "Page d'accueil tres lourde",
            f"{data['page_size_kb']} Ko de HTML, chargement lent sur mobile.")
    if data.get("title_len", 0) == 0:
        add("moyenne", "Pas de titre de page", "La balise title est absente : mauvais affichage dans Google.")
    elif data["title_len"] < 10 or data["title_len"] > 65:
        add("basse", "Titre de page mal dimensionne",
            f"Titre de {data['title_len']} caracteres (ideal : 30 a 60).")
    if data.get("meta_description_len", 0) == 0:
        add("moyenne", "Pas de meta description", "Google choisit lui-meme le texte affiche sous le lien.")
    elif data["meta_description_len"] > 160:
        add("basse", "Meta description trop longue",
            f"{data['meta_description_len']} caracteres, elle sera coupee dans Google.")
    if data.get("h1_count", 0) == 0:
        add("moyenne", "Pas de titre principal (H1)", "La page n'a pas de titre principal pour Google.")
    elif data["h1_count"] > 1:
        add("basse", "Plusieurs titres H1", f"{data['h1_count']} titres H1 sur la page d'accueil.")
    if not data.get("has_phone") and not data.get("has_email"):
        add("moyenne", "Coordonnees difficiles a trouver",
            "Ni telephone ni email visibles sur la page d'accueil.")
    broken = data.get("broken_links") or []
    if broken:
        add("moyenne", "Liens casses",
            f"{len(broken)} lien(s) interne(s) en erreur sur {data.get('links_checked', 0)} testes.")
    total_img = data.get("images_total", 0)
    if total_img and data.get("images_no_alt", 0) / total_img > 0.3:
        add("basse", "Images sans texte alternatif",
            f"{data['images_no_alt']} image(s) sur {total_img} sans attribut alt.")
    year = data.get("copyright_year")
    if year and year < datetime.now().year - 1:
        add("basse", "Copyright pas a jour", f"Le pied de page affiche {year} : le site parait abandonne.")
    if not data.get("robots_txt"):
        add("basse", "Pas de robots.txt", "Fichier absent, utile pour guider les moteurs de recherche.")
    if not data.get("sitemap_xml"):
        add("basse", "Pas de sitemap.xml", "Google indexe moins bien les pages du site.")
    if not data.get("lang"):
        add("basse", "Langue non declaree", "L'attribut lang de la page est absent.")
    if not data.get("open_graph"):
        add("basse", "Pas d'apercu pour les reseaux sociaux",
            "Pas de balises Open Graph : le partage sur Facebook ou WhatsApp s'affiche mal.")

    issues.sort(key=lambda i: SEVERITY_ORDER[i["severite"]])
    return issues


def compute_score(issues: list) -> int:
    return max(0, 100 - sum(SEVERITY_WEIGHT[i["severite"]] for i in issues))


# ---------------------------------------------------------------- redaction IA

SYSTEM_PROMPT = """Tu es un consultant web qui aide un independant francais a prospecter des commerces locaux.
Tu recois les resultats d'un pre-audit technique automatique. Tu n'inventes aucun probleme, aucun chiffre, aucune statistique : tu utilises uniquement les constats fournis.
Tu reponds UNIQUEMENT avec un objet JSON valide, sans texte autour, au format :
{"resume": "2 phrases sur l'etat du site",
 "problemes": [{"titre": "...", "explication": "phrase simple pour un commercant", "impact": "consequence concrete pour son activite"}],
 "objet": "objet d'email de 8 mots maximum",
 "message": "corps du message"}
Regles pour "problemes" : exactement les 3 constats les plus importants (ou moins s'il y en a moins).
Regles pour "message" : vouvoiement, 120 mots maximum, ton direct et respectueux, pas de jargon, pas de pression commerciale, cite les 3 problemes en langage simple, propose un audit complet avec plan de correction, termine par une question ouverte. N'ajoute ni signature ni formule de desinscription."""


def extract_json(text: str) -> dict:
    match = re.search(r"\{.*\}", text, re.S)
    if not match:
        raise ValueError("Aucun JSON dans la reponse")
    return json.loads(match.group(0))


def ai_write(client, args, target: dict, data: dict, issues: list, usage: dict) -> dict:
    payload = {
        "entreprise": target.get("nom") or "inconnue",
        "ville": target.get("ville") or "inconnue",
        "site": data["host"],
        "score_sur_100": compute_score(issues),
        "constats": issues,
        "infos": {k: data.get(k) for k in
                  ("title", "meta_description", "response_time_s", "generator", "copyright_year")},
    }
    last_error = None
    for attempt in range(1, args.retries + 1):
        try:
            resp = client.messages.create(
                model=args.model,
                max_tokens=args.max_tokens,
                system=SYSTEM_PROMPT,
                messages=[{"role": "user", "content": json.dumps(payload, ensure_ascii=False)}],
            )
            if getattr(resp, "usage", None):
                usage["input"] += resp.usage.input_tokens
                usage["output"] += resp.usage.output_tokens
            text = "".join(getattr(b, "text", "") for b in resp.content)
            result = extract_json(text)
            if not isinstance(result.get("message"), str) or not result["message"].strip():
                raise ValueError("Champ 'message' vide")
            return result
        except (ValueError, json.JSONDecodeError) as exc:
            last_error = exc
            LOG.warning("Reponse IA illisible pour %s (essai %d) : %s", data["host"], attempt, exc)
        except anthropic.APIError as exc:
            last_error = exc
            wait = 2 ** attempt
            LOG.warning("Erreur API pour %s (essai %d) : %s - nouvel essai dans %ds",
                        data["host"], attempt, exc, wait)
            time.sleep(wait)
    raise RuntimeError(f"Echec de la redaction IA : {last_error}")


def template_write(target: dict, data: dict, issues: list) -> dict:
    top = issues[:3]
    nom = target.get("nom")
    lines = "\n".join(f"- {i['titre']} : {i['detail']}" for i in top) or "- Aucun probleme majeur detecte."
    message = (
        f"Bonjour{(' ' + nom) if nom else ''},\n\n"
        f"J'ai regarde le site {data['host']} et j'ai releve quelques points qui peuvent vous faire perdre des clients :\n"
        f"{lines}\n\n"
        "Je propose un audit complet avec un plan de correction concret. Souhaitez-vous que je vous envoie le detail ?"
    )
    return {
        "resume": f"Pre-audit automatique : {len(issues)} point(s) releve(s).",
        "problemes": [{"titre": i["titre"], "explication": i["detail"], "impact": ""} for i in top],
        "objet": f"Quelques points sur le site {data['host']}",
        "message": message,
    }


# ---------------------------------------------------------------- sorties

def write_report(path: Path, target: dict, data: dict, issues: list, writing: dict) -> None:
    score = compute_score(issues)
    out = [f"# Pre-audit - {target.get('nom') or data['host']}", ""]
    out.append(f"- Site : {data.get('final_url', data['url'])}")
    if target.get("ville"):
        out.append(f"- Ville : {target['ville']}")
    out.append(f"- Date : {data['checked_at']}")
    out.append(f"- Score : {score}/100")
    out += ["", "## Resume", writing.get("resume", ""), "", "## Problemes prioritaires"]
    for p in writing.get("problemes", []):
        out.append(f"- **{p.get('titre', '')}** : {p.get('explication', '')}"
                   + (f" Impact : {p['impact']}" if p.get("impact") else ""))
    out += ["", "## Tous les constats", "", "| Severite | Constat | Detail |", "|---|---|---|"]
    for i in issues:
        out.append(f"| {i['severite']} | {i['titre']} | {i['detail']} |")
    if data.get("broken_links"):
        out += ["", "## Liens casses"] + [f"- {u}" for u in data["broken_links"]]
    out += ["", "## Donnees techniques", "", "```json",
            json.dumps({k: v for k, v in data.items() if k != "broken_links"}, ensure_ascii=False, indent=2),
            "```", ""]
    path.write_text("\n".join(out), encoding="utf-8")


def write_draft(path: Path, target: dict, writing: dict, signature: str) -> None:
    body = writing["message"].strip()
    content = (
        f"A : {target.get('email') or '(email a trouver)'}\n"
        f"Objet : {writing.get('objet', '').strip()}\n\n"
        f"{body}\n\n{signature.strip()}\n\n{OPT_OUT}\n"
    )
    path.write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- programme

def parse_args(argv=None):
    p = argparse.ArgumentParser(description="Pre-audit de sites web et brouillons de prospection.")
    p.add_argument("input", type=Path, help="Fichier CSV (colonne url obligatoire) ou TXT (une URL par ligne)")
    p.add_argument("-o", "--output", type=Path, default=Path("prospection"),
                   help="Dossier de sortie (defaut : prospection)")
    p.add_argument("--model", default=os.environ.get("PROSPECT_MODEL", "claude-haiku-5-5"),
                   help="Modele Claude (defaut : claude-haiku-5-5)")
    p.add_argument("--no-ai", action="store_true", help="Sans appel API : messages generes par modele fixe")
    p.add_argument("--signature", default=os.environ.get("PROSPECT_SIGNATURE", ""),
                   help="Signature ajoutee aux messages (ou variable PROSPECT_SIGNATURE)")
    p.add_argument("--timeout", type=float, default=15.0, help="Timeout HTTP en secondes (defaut : 15)")
    p.add_argument("--delay", type=float, default=2.0, help="Pause entre deux sites en secondes (defaut : 2)")
    p.add_argument("--max-links", type=int, default=15, help="Liens internes testes par site (defaut : 15)")
    p.add_argument("--max-tokens", type=int, default=1200, help="Tokens max par reponse IA (defaut : 1200)")
    p.add_argument("--retries", type=int, default=3, help="Essais en cas d'erreur API (defaut : 3)")
    p.add_argument("--limit", type=int, default=0, help="Traiter seulement les N premiers sites")
    p.add_argument("-v", "--verbose", action="store_true", help="Affiche la progression")
    p.add_argument("--debug", action="store_true", help="Logs detailles")
    return p.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    out_dir = args.output
    (out_dir / "rapports").mkdir(parents=True, exist_ok=True)
    (out_dir / "brouillons").mkdir(parents=True, exist_ok=True)
    setup_logging(out_dir, args.verbose, args.debug)

    if not args.signature.strip():
        LOG.error("Signature manquante : utilise --signature \"Nom - activite - telephone\" "
                  "ou la variable PROSPECT_SIGNATURE.")
        return 2

    client = None
    if not args.no_ai:
        if anthropic is None:
            LOG.error("Module anthropic absent : pip install anthropic (ou utilise --no-ai).")
            return 2
        if not os.environ.get("ANTHROPIC_API_KEY"):
            LOG.error("Variable ANTHROPIC_API_KEY absente (ou utilise --no-ai).")
            return 2
        client = anthropic.Anthropic()

    try:
        targets = read_targets(args.input)
    except (OSError, ValueError) as exc:
        LOG.error("Lecture de l'entree impossible : %s", exc)
        return 2
    if args.limit > 0:
        targets = targets[: args.limit]
    if not targets:
        LOG.error("Aucune URL a traiter.")
        return 2

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT, "Accept-Language": "fr-FR,fr;q=0.9"})
    usage = {"input": 0, "output": 0}
    all_data = []
    stats = {"ok": 0, "inaccessible": 0, "erreur": 0}
    summary_path = out_dir / "synthese.csv"
    columns = ["nom", "url", "ville", "email", "score", "nb_haute", "nb_moyenne", "nb_basse",
               "probleme_principal", "statut", "brouillon"]

    with summary_path.open("w", encoding="utf-8-sig", newline="") as summary_file:
        writer = csv.DictWriter(summary_file, fieldnames=columns, delimiter=";")
        writer.writeheader()
        try:
            for index, target in enumerate(targets, 1):
                label = target.get("nom") or target["url"]
                LOG.info("[%d/%d] %s", index, len(targets), label)
                row = {"nom": target.get("nom", ""), "url": target["url"],
                       "ville": target.get("ville", ""), "email": target.get("email", "")}
                try:
                    data = audit_site(session, target, args)
                    issues = build_issues(data)
                    slug = slugify(data["host"])
                    if client:
                        try:
                            writing = ai_write(client, args, target, data, issues, usage)
                        except RuntimeError as exc:
                            LOG.warning("%s - repli sur le modele fixe", exc)
                            writing = template_write(target, data, issues)
                    else:
                        writing = template_write(target, data, issues)
                    write_report(out_dir / "rapports" / f"{slug}.md", target, data, issues, writing)
                    draft_name = ""
                    if data.get("reachable") and any(i["severite"] in ("haute", "moyenne") for i in issues):
                        draft_name = f"{slug}.txt"
                        write_draft(out_dir / "brouillons" / draft_name, target, writing, args.signature)
                    counts = {s: sum(1 for i in issues if i["severite"] == s) for s in SEVERITY_WEIGHT}
                    row.update({
                        "score": compute_score(issues),
                        "nb_haute": counts["haute"], "nb_moyenne": counts["moyenne"], "nb_basse": counts["basse"],
                        "probleme_principal": issues[0]["titre"] if issues else "",
                        "statut": ("ok" if draft_name else "site correct, pas de brouillon")
                                  if data.get("reachable") else "inaccessible",
                        "brouillon": draft_name,
                    })
                    stats["ok" if data.get("reachable") else "inaccessible"] += 1
                    all_data.append({"cible": target, "donnees": data, "constats": issues, "redaction": writing})
                except ValueError as exc:
                    LOG.error("%s : %s", label, exc)
                    row.update({"statut": f"erreur : {exc}"})
                    stats["erreur"] += 1
                except Exception as exc:  # un site ne doit jamais arreter tout le lot
                    LOG.exception("Erreur inattendue sur %s", label)
                    row.update({"statut": f"erreur : {type(exc).__name__}"})
                    stats["erreur"] += 1
                writer.writerow(row)
                summary_file.flush()
                if index < len(targets):
                    time.sleep(args.delay)
        except KeyboardInterrupt:
            LOG.warning("Interrompu : les resultats deja traites sont conserves.")

    (out_dir / "donnees.json").write_text(json.dumps(all_data, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"\nTermine : {stats['ok']} audite(s), {stats['inaccessible']} inaccessible(s), {stats['erreur']} erreur(s).")
    if client:
        print(f"Tokens API : {usage['input']} en entree, {usage['output']} en sortie (modele {args.model}).")
    print(f"Synthese  : {summary_path.resolve()}")
    print(f"Brouillons: {(out_dir / 'brouillons').resolve()}")
    return 0 if stats["ok"] or stats["inaccessible"] else 1


if __name__ == "__main__":
    sys.exit(main())
